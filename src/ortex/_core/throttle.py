"""A sliding-window request limiter shared by every thread using one client.

The API throttles a key to ``N`` requests in any window of one unit, so the limiter keeps the
admission times of the last ``N`` requests and admits the next one no earlier than the oldest
of them plus the window. The check and the reservation happen under one lock, so the limiter
cannot admit more than ``N`` requests per window however many threads call it at once. A burst
of ``N`` is allowed after a quiet period, which is also what the server allows.

Other processes may share the key, and the client cannot know how many, so the limiter adapts
the share of the rate it uses. ``RateLimit-Remaining`` gives the server's count for the key; less
this limiter's own admissions, that is everyone else's traffic. Once per window the share moves
so the key's total use heads for ``TARGET_USE``, by a step in proportion to this client's part of
that use, which settles whatever the number of clients. With no one else on the key the share
grows back to the full rate. A 429 halves it at once. Without rate headers, the share grows by
``RECOVERY_STEP`` every ``RECOVERY_INTERVAL`` seconds without a 429.
"""

from __future__ import annotations

import logging
import math
import threading
import time
from collections import deque
from collections.abc import Callable

logger = logging.getLogger("ortex")

LONG_WAIT = 5.0
"""A wait for the rate limit at least this long, in seconds, is logged, so a long pause is not silent."""

BACKOFF_FACTOR = 0.5
"""The share of the rate kept after a 429."""

MIN_SHARE = 1 / 32
"""The smallest share of the rate the limiter falls to, however many 429s it sees."""

TARGET_USE = 0.9
"""The fraction of the key's rate that clients sharing it aim to use between them. The headroom
absorbs the requests they send at the same moment without knowing of each other."""

RECOVERY_STEP = 0.1
"""How much of the full rate one step back up gives, when no one else is on the key."""

RECOVERY_INTERVAL = 10.0
"""Seconds without a 429 or a rate header before the share grows by ``RECOVERY_STEP``."""

MAX_TRACKED = 1000
"""The most admission times the limiter keeps. A larger count per window is held as the same
rate over a proportionally shorter window, so memory and the cost of ``observe`` stay bounded
whatever rate is asked for."""


class RateLimiter:
    """At most ``requests`` admissions in any ``window`` seconds, across threads.

    Args:
        requests: Admissions allowed per window; at least 1. Above ``MAX_TRACKED`` the window is
            divided so that no more than that many are tracked, which never admits more than
            was asked for.
        window: The window in seconds. ``0`` disables waiting.
        clock: A monotonic clock, for tests.
        sleep: How to wait, for tests. Defaults to ``time.sleep`` at construction time.
    """

    def __init__(
        self,
        requests: int,
        window: float,
        *,
        clock: Callable[[], float] | None = None,
        sleep: Callable[[float], None] | None = None,
    ) -> None:
        self._validate(requests, window)
        self._limit = (requests, float(window))
        self._full = self._scaled(requests, window)
        self._requests, self._window = self._full
        self._clock = clock or time.monotonic
        self._sleep = sleep or time.sleep
        self._lock = threading.Lock()
        self._log: deque[float] = deque()
        self._share = 1.0
        self._cut_at = self._tuned_at = -math.inf
        self._quiet_since = self._clock()

    @classmethod
    def from_rate(
        cls,
        per_second: float,
        *,
        clock: Callable[[], float] | None = None,
        sleep: Callable[[float], None] | None = None,
    ) -> RateLimiter:
        """A limiter for a rate given as requests per second.

        Whole rates keep their burst (``5`` is 5 per second); fractional rates are spread
        (``0.5`` is 1 per 2 seconds). ``math.inf`` disables waiting.
        """
        if math.isnan(per_second) or per_second <= 0:
            raise ValueError(f"requests_per_second must be positive, not {per_second!r}")
        if math.isinf(per_second):
            return cls(1, 0.0, clock=clock, sleep=sleep)
        requests = max(1, round(per_second))
        return cls(requests, requests / per_second, clock=clock, sleep=sleep)

    @property
    def requests(self) -> int:
        """Admissions allowed per window, as tracked."""
        return self._requests

    @property
    def window(self) -> float:
        """The window in seconds, as tracked."""
        return self._window

    @property
    def share(self) -> float:
        """The fraction of the configured rate in use: 1 until a 429, then lower until it recovers."""
        return self._share

    @property
    def rate(self) -> float:
        """Admissions per second as currently enforced; ``math.inf`` when waiting is disabled."""
        return self._requests / self._window if self._window else math.inf

    def back_off(self) -> bool:
        """Halve the share of the rate after a 429. Returns whether it changed.

        Threads that were sent together see their 429s together, so the share is cut at most once
        per window: one burst of refusals is one signal, not several.
        """
        with self._lock:
            now = self._clock()
            if now - self._cut_at < self._window or self._share <= MIN_SHARE:
                return False
            self._share = max(MIN_SHARE, self._share * BACKOFF_FACTOR)
            self._cut_at = self._quiet_since = now
            self._apply_share()
            return True

    def acquire(self) -> float:
        """Block until a request may be sent and return its admission time on the clock."""
        with self._lock:
            now = self._clock()
            self._recover(now)
            self._expire(now)
            admit = now if len(self._log) < self._requests else max(now, self._log.popleft() + self._window)
            self._log.append(admit)
        if admit > now:
            if admit - now >= LONG_WAIT:
                logger.info("rate limit reached; waiting %.0fs before the next request", admit - now)
            self._sleep(admit - now)
        return admit

    def observe(self, remaining: int, reset_in: float, *, force: bool = False) -> None:
        """Tighten to the server's view: ``remaining`` more admissions until the window resets.

        Called with the ``RateLimit-Remaining`` and ``RateLimit-Reset`` headers, and with
        ``(0, retry_after, force=True)`` on a 429. Only ever makes the limiter stricter, and
        admissions already scheduled later than the reset are kept.

        When the server has counted no more requests than this limiter admitted itself, its own
        record is already exact and nothing changes: the header's reset is a whole number of
        seconds, and waiting for it would hold a lone client well under its rate. When the
        server has counted more, something else is using the key, and at most ``remaining``
        requests are admitted before ``reset_in`` seconds have passed. ``force`` applies that
        whatever the record says, because a 429 is the server refusing outright.
        """
        with self._lock:
            now = self._clock()
            if not force:
                self._tune(remaining, now)
            self._expire(now)
            reset_at = now + max(0.0, reset_in)
            stamp = reset_at - self._window
            must_wait = min(self._requests, max(0, self._requests - remaining))
            if not force and must_wait <= len(self._log):
                return
            waiting = sum(1 for admitted in self._log if admitted + self._window >= reset_at)
            shortfall = must_wait - waiting
            if shortfall <= 0:
                return
            entries = sorted(self._log)
            early = [admitted for admitted in entries if admitted + self._window < reset_at]
            kept = [admitted for admitted in entries if admitted + self._window >= reset_at]
            converted = min(shortfall, len(early))
            self._log = deque(sorted(early[converted:] + kept + [stamp] * shortfall))

    def reconfigure(self, requests: int, window: float) -> None:
        """Change the rate, keeping the recent admissions so the new window starts honestly."""
        self._validate(requests, window)
        with self._lock:
            self._limit = (requests, float(window))
            self._full = self._scaled(requests, window)
            self._apply_share()

    def _tune(self, remaining: int, now: float) -> None:
        """Move the share toward this client's part of ``TARGET_USE``, once per window. Under the lock.

        ``used`` is the server's count for the key in its window and ``own`` this limiter's
        admissions in the same span, the edge included, so a tie never counts against a lone
        client. With ``used`` no more than ``own`` the key is this client's alone, and the share
        steps back toward the full rate. Otherwise each client changes its share by ``own / used``
        of the gap between the key's use and the target, so between them they close half of it per
        window or more, without overshooting, however many there are. A rate above
        ``MAX_TRACKED`` per window is tracked over a shorter window than the server's count
        covers, so it is left as it is.
        """
        requests, window = self._limit
        if requests > MAX_TRACKED or not window or now - self._tuned_at < window:
            return
        own = sum(1 for admitted in self._log if now - window <= admitted <= now)
        used = requests - remaining
        if own <= 0 or used <= 0:
            return
        self._tuned_at = self._quiet_since = now
        if used <= own:
            share = self._share + RECOVERY_STEP
        else:
            share = self._share + own / used * (TARGET_USE - used / requests)
        share = min(1.0, max(MIN_SHARE, share))
        if share != self._share:
            self._share = share
            self._apply_share()

    def _recover(self, now: float) -> None:
        """Give back one step after ``RECOVERY_INTERVAL`` without a 429 or a rate header. Under the lock."""
        if self._share < 1.0 and now - self._quiet_since >= RECOVERY_INTERVAL:
            self._share = min(1.0, self._share + RECOVERY_STEP)
            self._quiet_since = now
            self._apply_share()

    def _apply_share(self) -> None:
        """Set the enforced limit to the share of the full one, at the same rate exactly. Under the lock.

        ``5`` per second at a half share is ``2`` per ``0.8`` seconds; ``1`` per second at a half
        share is ``1`` per ``2`` seconds.
        """
        requests, window = self._full
        allowed = requests * self._share
        self._requests = max(1, math.floor(allowed))
        self._window = window * self._requests / allowed
        while len(self._log) > self._requests:
            self._log.popleft()

    def _expire(self, now: float) -> None:
        while self._log and self._log[0] + self._window <= now:
            self._log.popleft()

    @staticmethod
    def _scaled(requests: int, window: float) -> tuple[int, float]:
        """The same limit as at most ``MAX_TRACKED`` admissions over a window divided to match."""
        parts = -(-requests // MAX_TRACKED)
        return requests // parts, float(window) / parts

    @staticmethod
    def _validate(requests: int, window: float) -> None:
        if requests < 1:
            raise ValueError(f"requests must be at least 1, not {requests!r}")
        if math.isnan(window) or math.isinf(window) or window < 0:
            raise ValueError(f"window must be a finite number of seconds, not {window!r}")
