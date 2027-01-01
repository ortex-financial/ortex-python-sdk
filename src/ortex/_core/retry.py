"""When a failed request is sent again, and how long to wait first.

A request is sent again only when doing so cannot change the outcome. A read, and a ``PUT``,
gets the same answer however often it is sent, so it is repeated after any transient failure. A
write is repeated only when the server cannot have acted on the first attempt: the connection
was never made, or the API answered 429.

``Retry-After`` decides *when*; the envelope's ``retryable`` decides *whether*. Three bounds keep
a synchronous call from sleeping indefinitely: ``max_retries`` counts every retry, a
``Retry-After`` above ``max_retry_wait`` is not slept on, and a denylisted or credit-exhausted
key is never retried because time is not what lifts either condition.
"""

from __future__ import annotations

import random
from dataclasses import dataclass

from ortex._core.errors import CreditsExhaustedError, KeyDenylistedError, OrtexError, TransportError

REPLAYABLE_METHODS = frozenset({"GET", "HEAD", "PUT"})
"""Methods whose repeat gets the same answer as the first attempt, so they are retried even when
that attempt may have reached the server. ``DELETE`` is not one: repeated after a delete that
worked, it answers 404."""

NEVER_RETRIED = (CreditsExhaustedError, KeyDenylistedError)
"""Errors that time does not lift: every 402, and a denylisted key. Keyed on the class, like the
credits breaker, so a 402 with an unexpected code is treated the same way everywhere."""


@dataclass(frozen=True, slots=True)
class RetryPolicy:
    """The retry bounds of one client.

    Attributes:
        max_retries: Retries after the first attempt, including those timed by ``Retry-After``.
        max_retry_wait: The longest single wait in seconds. A ``Retry-After`` above it is not
            slept on; the error is raised with ``retry_after`` attached.
        backoff_base: First backoff in seconds; each further retry doubles it, with jitter.
    """

    max_retries: int = 3
    max_retry_wait: float = 60.0
    backoff_base: float = 1.0

    def wait_before_retry(self, error: OrtexError, attempt: int, method: str, *, unsent: bool = False) -> float | None:
        """Seconds to wait before retry number ``attempt`` (from 1), or ``None`` to raise now.

        Args:
            error: What the attempt ended in.
            attempt: The number of the retry being considered, from 1.
            method: The HTTP method of the request.
            unsent: Whether the attempt failed before the request left, as a refused or timed-out
                connection does. Only then is a write repeated after a transport failure.
        """
        if attempt > self.max_retries or isinstance(error, NEVER_RETRIED):
            return None
        replayable = method.upper() in REPLAYABLE_METHODS
        if isinstance(error, TransportError):
            return self.backoff(attempt) if replayable or unsent else None
        if not replayable and error.status != 429:
            return None
        if not self.is_retryable(error):
            return None
        if error.retry_after is not None:
            return error.retry_after if error.retry_after <= self.max_retry_wait else None
        return self.backoff(attempt)

    @staticmethod
    def is_retryable(error: OrtexError) -> bool:
        """A 429, a response the envelope marks retryable, or a 5xx that carried no envelope."""
        if error.status == 429 or error.retryable:
            return True
        return error.status is not None and error.status >= 500 and error.code is None

    def backoff(self, attempt: int) -> float:
        """Exponential backoff with jitter, capped at ``max_retry_wait``."""
        cap = min(self.max_retry_wait, self.backoff_base * 2.0 ** (attempt - 1))
        return cap * random.uniform(0.5, 1.0)
