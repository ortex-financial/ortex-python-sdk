from __future__ import annotations

import heapq
import math
import threading
import time
from collections import deque

import pytest

from ortex._core import throttle
from ortex._core.throttle import RateLimiter

_REAL_SLEEP = time.sleep
_REAL_CLOCK = time.monotonic


class FakeClock:
    def __init__(self) -> None:
        self.now = 0.0
        self.slept: list[float] = []

    def __call__(self) -> float:
        return self.now

    def sleep(self, seconds: float) -> None:
        self.slept.append(seconds)
        self.now += seconds


def limiter(requests: int, window: float, clock: FakeClock) -> RateLimiter:
    return RateLimiter(requests, window, clock=clock, sleep=clock.sleep)


def test_a_burst_is_admitted_then_the_window_is_enforced() -> None:
    clock = FakeClock()
    rl = limiter(5, 1.0, clock)

    admits = [rl.acquire() for _ in range(12)]

    assert admits == [0.0] * 5 + [1.0] * 5 + [2.0] * 2
    assert clock.slept == [1.0, 1.0]


def test_spaced_arrivals_never_wait() -> None:
    clock = FakeClock()
    rl = limiter(2, 1.0, clock)

    for step in range(6):
        clock.now = step * 0.5
        assert rl.acquire() == clock.now
    assert clock.slept == []


def test_never_more_than_n_admissions_in_any_window() -> None:
    clock = FakeClock()
    rl = limiter(7, 3.0, clock)

    admits = []
    for i in range(100):
        clock.now = max(clock.now, i * 0.1)
        admits.append(rl.acquire())

    assert admits == sorted(admits)
    for earlier, later in zip(admits, admits[7:], strict=False):
        assert later - earlier >= 3.0 - 1e-9


def test_observe_tightens_to_the_server_view() -> None:
    clock = FakeClock()
    rl = limiter(5, 1.0, clock)

    rl.observe(remaining=0, reset_in=0.4)

    assert rl.acquire() == pytest.approx(0.4)
    assert rl.acquire() == pytest.approx(0.4)


def test_observe_never_loosens() -> None:
    clock = FakeClock()
    rl = limiter(2, 1.0, clock)
    rl.acquire()
    rl.acquire()

    rl.observe(remaining=2, reset_in=0.0)
    rl.observe(remaining=5, reset_in=0.0)

    assert rl.acquire() == 1.0


def test_observe_admits_remaining_now_and_the_rest_after_the_reset() -> None:
    clock = FakeClock()
    rl = limiter(3, 1.0, clock)
    rl.acquire()
    clock.now = 0.5

    rl.observe(remaining=1, reset_in=0.8)

    assert rl.acquire() == 0.5
    assert rl.acquire() == pytest.approx(1.3)
    assert rl.acquire() == pytest.approx(1.3)


def test_observe_keeps_admissions_already_scheduled_after_the_reset() -> None:
    clock = FakeClock()
    rl = limiter(2, 1.0, clock)
    rl.acquire()
    rl.acquire()
    rl.acquire()

    rl.observe(remaining=0, reset_in=0.5)

    assert clock.now == 1.0
    assert rl.acquire() == pytest.approx(1.5)
    assert rl.acquire() == 2.0


def test_observe_on_a_429_blocks_every_thread_for_retry_after() -> None:
    clock = FakeClock()
    rl = limiter(1, 1.0, clock)

    rl.observe(remaining=0, reset_in=5.0)

    assert rl.acquire() == 5.0


def test_a_lone_client_is_paced_by_its_own_record_not_by_the_rounded_reset() -> None:
    clock = FakeClock()
    rl = RateLimiter(5, 1.0, clock=clock, sleep=clock.sleep)
    sent = []
    for remaining in (4, 3, 2, 1, 0):
        sent.append(rl.acquire())
        clock.now += 0.1
        rl.observe(remaining, 1.0)

    assert sent == pytest.approx([0.0, 0.1, 0.2, 0.3, 0.4])
    assert rl.acquire() == pytest.approx(1.0)


def test_a_429_blocks_even_when_every_admission_is_on_record() -> None:
    clock = FakeClock()
    rl = RateLimiter(2, 1.0, clock=clock, sleep=clock.sleep)
    rl.acquire()
    rl.acquire()

    rl.observe(0, 3.0, force=True)

    assert rl.acquire() == pytest.approx(3.0)


def test_reconfigure_keeps_recent_admissions() -> None:
    clock = FakeClock()
    rl = limiter(1, 1.0, clock)
    rl.acquire()

    rl.reconfigure(5, 1.0)

    assert rl.requests == 5
    assert [rl.acquire() for _ in range(5)] == [0.0, 0.0, 0.0, 0.0, 1.0]


def test_reconfigure_to_a_lower_rate_trims_the_log() -> None:
    clock = FakeClock()
    rl = limiter(5, 1.0, clock)
    for _ in range(5):
        rl.acquire()

    rl.reconfigure(2, 10.0)

    assert rl.window == 10.0
    assert rl.acquire() == 10.0


@pytest.mark.parametrize(
    ("per_second", "requests", "window"),
    [(5, 5, 1.0), (0.5, 1, 2.0), (2.5, 2, 0.8), (0.1, 1, 10.0), (100, 100, 1.0)],
)
def test_from_rate(per_second: float, requests: int, window: float) -> None:
    rl = RateLimiter.from_rate(per_second)

    assert rl.requests == requests
    assert rl.window == pytest.approx(window)


@pytest.mark.parametrize(
    ("requests", "window", "tracked", "tracked_window"),
    [(1000, 1.0, 1000, 1.0), (1500, 1.0, 750, 0.5), (1_000_000, 1.0, 1000, 0.001), (2001, 60.0, 667, 20.0)],
)
def test_a_large_count_is_tracked_over_a_shorter_window(
    requests: int, window: float, tracked: int, tracked_window: float
) -> None:
    rl = RateLimiter(requests, window)

    assert rl.requests == tracked
    assert rl.window == pytest.approx(tracked_window)
    assert rl.requests * round(window / rl.window) <= requests

    rl.reconfigure(requests, window)

    assert rl.requests == tracked
    assert rl.window == pytest.approx(tracked_window)


def test_observing_a_very_high_rate_stays_small() -> None:
    clock = FakeClock()
    rl = RateLimiter.from_rate(1e9, clock=clock, sleep=clock.sleep)

    rl.observe(4, 1.0)

    assert len(rl._log) <= 1000
    assert [rl.acquire() for _ in range(5)] == [0.0, 0.0, 0.0, 0.0, 1.0]


def test_an_infinite_rate_never_waits() -> None:
    clock = FakeClock()
    rl = RateLimiter.from_rate(math.inf, clock=clock, sleep=clock.sleep)

    assert rl.window == 0.0
    assert [rl.acquire() for _ in range(50)] == [0.0] * 50
    assert clock.slept == []


@pytest.mark.parametrize("per_second", [0, -1, math.nan])
def test_from_rate_rejects_non_positive(per_second: float) -> None:
    with pytest.raises(ValueError, match="requests_per_second must be positive"):
        RateLimiter.from_rate(per_second)


def test_validation() -> None:
    with pytest.raises(ValueError, match="requests must be at least 1"):
        RateLimiter(0, 1.0)
    with pytest.raises(ValueError, match="window must be a finite"):
        RateLimiter(1, math.inf)
    with pytest.raises(ValueError, match="window must be a finite"):
        RateLimiter(1, -1.0)
    with pytest.raises(ValueError, match="requests must be at least 1"):
        RateLimiter(1, 1.0).reconfigure(0, 1.0)


def test_twenty_threads_never_exceed_the_rate_on_the_real_clock() -> None:
    requests, window = 20, 0.2
    rl = RateLimiter(requests, window, clock=_REAL_CLOCK, sleep=_REAL_SLEEP)
    admits: list[float] = []
    late_wakeups: list[float] = []
    lock = threading.Lock()

    def worker() -> None:
        for _ in range(5):
            admit = rl.acquire()
            woke = _REAL_CLOCK()
            with lock:
                admits.append(admit)
                late_wakeups.append(woke - admit)

    threads = [threading.Thread(target=worker) for _ in range(20)]
    started = _REAL_CLOCK()
    for thread in threads:
        thread.start()
    for thread in threads:
        thread.join()
    elapsed = _REAL_CLOCK() - started

    assert len(admits) == 100
    ordered = sorted(admits)
    for earlier, later in zip(ordered, ordered[requests:], strict=False):
        assert later - earlier >= window - 1e-9
    assert min(late_wakeups) >= 0.0
    assert elapsed >= (100 - requests) / requests * window


class TestAdaptive:
    def test_a_429_halves_the_rate_at_the_same_pace(self) -> None:
        clock = FakeClock()
        five = limiter(5, 1.0, clock)

        assert five.back_off()

        assert five.share == 0.5
        assert five.requests == 2
        assert five.window == pytest.approx(0.8)
        assert five.rate == pytest.approx(2.5)

    def test_one_per_second_halves_to_one_per_two_seconds(self) -> None:
        clock = FakeClock()
        one = limiter(1, 1.0, clock)

        one.back_off()

        assert (one.requests, one.window) == (1, 2.0)

    def test_429s_within_one_window_are_one_signal(self) -> None:
        clock = FakeClock()
        five = limiter(5, 1.0, clock)

        assert five.back_off()
        assert not five.back_off()
        clock.now += 0.79
        assert not five.back_off()
        clock.now += 0.02
        assert five.back_off()
        assert five.share == 0.25

    def test_the_share_never_falls_below_the_floor(self) -> None:
        clock = FakeClock()
        five = limiter(5, 1.0, clock)

        for _ in range(20):
            five.back_off()
            clock.now += 1000

        assert five.share == throttle.MIN_SHARE

    def test_the_floor_holds_for_a_share_that_halving_would_take_below_it(self) -> None:
        clock = FakeClock()
        hundred = limiter(100, 1.0, clock)
        hundred.back_off()
        clock.now += throttle.RECOVERY_INTERVAL
        hundred.acquire()
        assert hundred.share == 0.5 + throttle.RECOVERY_STEP

        shares = []
        for _ in range(6):
            clock.now += 1
            hundred.back_off()
            shares.append(hundred.share)

        assert shares == pytest.approx([0.3, 0.15, 0.075, 0.0375, throttle.MIN_SHARE, throttle.MIN_SHARE])
        assert hundred.rate == pytest.approx(100 * throttle.MIN_SHARE)

    def test_the_rate_recovers_a_step_per_quiet_interval(self) -> None:
        clock = FakeClock()
        five = limiter(5, 1.0, clock)
        five.back_off()

        clock.now += throttle.RECOVERY_INTERVAL - 0.01
        five.acquire()
        assert five.share == 0.5
        clock.now += 0.01
        five.acquire()
        assert five.share == 0.5 + throttle.RECOVERY_STEP
        for _ in range(10):
            clock.now += throttle.RECOVERY_INTERVAL
            five.acquire()
        assert five.share == 1.0
        assert (five.requests, five.window) == (5, 1.0)

    def test_a_key_shared_at_capacity_lowers_the_share_by_this_clients_part(self) -> None:
        clock = FakeClock()
        five = limiter(5, 1.0, clock)
        five.acquire()
        five.acquire()

        five.observe(remaining=0, reset_in=1.0)

        assert five.share == pytest.approx(1.0 + 2 / 5 * (throttle.TARGET_USE - 1.0))

    def test_a_key_shared_below_the_target_raises_the_share(self) -> None:
        clock = FakeClock()
        five = limiter(5, 1.0, clock)
        five.back_off()
        clock.now += 1.0
        five.acquire()

        five.observe(remaining=3, reset_in=1.0)

        assert five.share == pytest.approx(0.5 + 1 / 2 * (throttle.TARGET_USE - 2 / 5))

    def test_a_key_used_by_this_client_alone_steps_back_up(self) -> None:
        clock = FakeClock()
        five = limiter(5, 1.0, clock)
        five.back_off()
        clock.now += 1.0
        five.acquire()

        five.observe(remaining=4, reset_in=1.0)

        assert five.share == pytest.approx(0.5 + throttle.RECOVERY_STEP)

    def test_the_share_is_tuned_at_most_once_per_window(self) -> None:
        clock = FakeClock()
        five = limiter(5, 1.0, clock)
        five.acquire()

        five.observe(remaining=0, reset_in=1.0)
        tuned = five.share
        five.observe(remaining=0, reset_in=1.0)

        assert five.share == tuned < 1.0

    def test_a_rate_header_holds_the_timed_recovery(self) -> None:
        clock = FakeClock()
        five = limiter(5, 1.0, clock)
        five.back_off()

        for _ in range(4):
            clock.now += throttle.RECOVERY_INTERVAL / 2
            five.acquire()
            five.observe(remaining=0, reset_in=1.0)

        assert five.share < 0.5

    def test_reconfigure_keeps_the_share(self) -> None:
        clock = FakeClock()
        five = limiter(5, 1.0, clock)
        five.back_off()

        five.reconfigure(10, 1.0)

        assert (five.requests, five.window) == (5, 1.0)


def simulate(clients: int, *, adaptive: bool, limit: int = 5, seconds: float = 300.0) -> tuple[float, float]:
    """Clients sharing one key against a server that allows ``limit`` requests per second.

    Each client sends as fast as its limiter lets it. ``adaptive=False`` is the limiter without
    the share: it neither tunes from the headers nor backs off on a 429. Returns the share of
    requests refused with 429 and the accepted requests as a share of the key's capacity.
    """
    clock = FakeClock()
    limiters = [RateLimiter(limit, 1.0, clock=clock, sleep=lambda _: None) for _ in range(clients)]
    if not adaptive:
        for fixed in limiters:
            fixed._tune = lambda remaining, now: None  # type: ignore[method-assign]
    accepted: deque[float] = deque()
    events = [(0.0, 0, index, "reserve") for index in range(clients)]
    sent = refused = sequence = 0
    while events:
        at, _, index, kind = heapq.heappop(events)
        if at > seconds:
            break
        clock.now = at
        sequence += 1
        if kind == "reserve":
            heapq.heappush(events, (limiters[index].acquire(), sequence, index, "arrive"))
            continue
        while accepted and accepted[0] + 1.0 <= at:
            accepted.popleft()
        sent += 1
        if len(accepted) >= limit:
            refused += 1
            if adaptive:
                limiters[index].back_off()
            limiters[index].observe(0, math.ceil(accepted[0] + 1.0 - at), force=True)
        else:
            accepted.append(at)
            limiters[index].observe(limit - len(accepted), math.ceil(accepted[0] + 1.0 - at))
        heapq.heappush(events, (at, sequence, index, "reserve"))
    return refused / sent, (sent - refused) / (seconds * limit)


@pytest.mark.parametrize("clients", [2, 3, 5])
def test_clients_sharing_a_key_settle_with_few_429s(clients: int) -> None:
    refused, used = simulate(clients, adaptive=True)
    refused_without, _ = simulate(clients, adaptive=False)

    assert refused < refused_without / 2.5
    assert used > 0.85


def test_a_lone_client_never_sees_a_429_and_keeps_its_full_rate() -> None:
    refused, used = simulate(1, adaptive=True)

    assert refused == 0
    assert used > 0.99
