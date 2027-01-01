from __future__ import annotations

import pytest

from ortex import CreditsExhaustedError, KeyDenylistedError, OrtexError, RequestTimeout, TransportError
from ortex._core.retry import RetryPolicy


def http_error(
    status: int, *, code: str | None = "someCode", retryable: bool = False, retry_after: float | None = None
) -> OrtexError:
    return OrtexError("failed", status=status, code=code, retryable=retryable, retry_after=retry_after)


POLICY = RetryPolicy(max_retries=3, max_retry_wait=60.0, backoff_base=1.0)


@pytest.mark.parametrize("method", ["GET", "head", "PUT"])
def test_a_read_or_a_put_is_retried_after_any_transient_failure(method: str) -> None:
    assert POLICY.wait_before_retry(http_error(429), 1, method) == 1.0
    assert POLICY.wait_before_retry(http_error(503, retryable=True), 1, method) == 1.0
    assert POLICY.wait_before_retry(http_error(502, code=None), 1, method) == 1.0
    assert POLICY.wait_before_retry(RequestTimeout("x"), 1, method) == 1.0
    assert POLICY.wait_before_retry(TransportError("x"), 1, method, unsent=True) == 1.0


@pytest.mark.parametrize("method", ["POST", "patch", "DELETE"])
def test_a_write_is_retried_only_when_the_server_cannot_have_acted(method: str) -> None:
    assert POLICY.wait_before_retry(http_error(429), 1, method) == 1.0
    assert POLICY.wait_before_retry(http_error(429, retry_after=2.5), 1, method) == 2.5
    assert POLICY.wait_before_retry(TransportError("x"), 1, method, unsent=True) == 1.0
    assert POLICY.wait_before_retry(RequestTimeout("x"), 1, method, unsent=True) == 1.0

    assert POLICY.wait_before_retry(TransportError("x"), 1, method) is None
    assert POLICY.wait_before_retry(RequestTimeout("x"), 1, method) is None
    assert POLICY.wait_before_retry(http_error(503, retryable=True, retry_after=1.0), 1, method) is None
    assert POLICY.wait_before_retry(http_error(502, code=None), 1, method) is None


def test_max_retries_counts_every_retry() -> None:
    error = http_error(429, retry_after=1.0)

    assert POLICY.wait_before_retry(error, 3, "GET") == 1.0
    assert POLICY.wait_before_retry(error, 4, "GET") is None
    assert RetryPolicy(max_retries=0).wait_before_retry(error, 1, "GET") is None


def test_denylisted_and_exhausted_keys_are_never_retried() -> None:
    denylisted = KeyDenylistedError("blocked", status=403, code="apiKeyDenylisted", retryable=True, retry_after=5.0)
    exhausted = CreditsExhaustedError("gone", status=402, code="creditsExhausted", retryable=True, retry_after=5.0)
    any_402 = CreditsExhaustedError("gone", status=402, code="somethingElse", retryable=True, retry_after=5.0)

    assert POLICY.wait_before_retry(denylisted, 1, "GET") is None
    assert POLICY.wait_before_retry(exhausted, 1, "GET") is None
    assert POLICY.wait_before_retry(any_402, 1, "GET") is None


def test_transport_errors_back_off() -> None:
    assert POLICY.wait_before_retry(TransportError("x"), 1, "GET") == 1.0
    assert POLICY.wait_before_retry(RequestTimeout("x"), 2, "GET") == 2.0
    assert POLICY.wait_before_retry(RequestTimeout("x"), 3, "GET") == 4.0


def test_retry_after_decides_when_and_is_bounded() -> None:
    assert POLICY.wait_before_retry(http_error(429, retry_after=2.5), 1, "GET") == 2.5
    assert POLICY.wait_before_retry(http_error(429, retry_after=60.0), 1, "GET") == 60.0
    assert POLICY.wait_before_retry(http_error(429, retry_after=61.0), 1, "GET") is None
    assert (
        POLICY.wait_before_retry(http_error(503, code="dataServiceBusy", retryable=True, retry_after=3.0), 1, "GET")
        == 3.0
    )


def test_retryable_decides_whether() -> None:
    assert POLICY.wait_before_retry(http_error(403, retryable=True), 1, "GET") == 1.0
    assert POLICY.wait_before_retry(http_error(403, retryable=False), 1, "GET") is None
    assert POLICY.wait_before_retry(http_error(500, retryable=False), 1, "GET") is None
    assert POLICY.wait_before_retry(http_error(500, retryable=True), 1, "GET") == 1.0


@pytest.mark.parametrize("status", [400, 401, 402, 404, 422])
def test_client_errors_are_raised_immediately(status: int) -> None:
    assert POLICY.wait_before_retry(http_error(status), 1, "GET") is None


def test_a_5xx_without_an_envelope_backs_off() -> None:
    assert POLICY.wait_before_retry(http_error(502, code=None), 1, "GET") == 1.0
    assert POLICY.wait_before_retry(http_error(404, code=None), 1, "GET") is None


def test_backoff_doubles_with_jitter_and_caps() -> None:
    policy = RetryPolicy(max_retry_wait=5.0, backoff_base=1.0)

    assert [policy.backoff(attempt) for attempt in (1, 2, 3, 4)] == [1.0, 2.0, 4.0, 5.0]


def test_backoff_jitter_range(monkeypatch: pytest.MonkeyPatch) -> None:
    import random

    monkeypatch.setattr(random, "uniform", lambda low, _high: low)
    assert RetryPolicy().backoff(1) == 0.5
