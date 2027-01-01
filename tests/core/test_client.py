from __future__ import annotations

import logging
import threading
from types import TracebackType

import httpx
import pytest
import respx

from ortex import (
    AuthenticationError,
    CreditsExhaustedError,
    KeyDenylistedError,
    Ortex,
    OrtexError,
    RateLimitError,
    RequestTimeout,
    TransportError,
    __version__,
)
from tests.core.conftest import BASE_URL, envelope, error_body, whoami_payload

DATA = {"data": [{"shortInterest": 1}]}

FAILURES_AFTER_CONNECTING = [
    httpx.ReadError("reset"),
    httpx.WriteError("broken pipe"),
    httpx.RemoteProtocolError("server disconnected"),
    httpx.ReadTimeout("slow"),
    httpx.WriteTimeout("slow"),
]
"""Transport failures that leave it unknown whether the server acted on the request."""


class EntryCountingLock:
    """Wraps the client's whoami lock and counts the threads that have reached it.

    A thread reads the attempt count before it takes the lock, so once ``wait_for(n)`` returns,
    ``n`` threads have read it, whether or not they hold the lock yet.
    """

    def __init__(self, lock: threading.Lock) -> None:
        self._lock = lock
        self._entered = 0
        self._changed = threading.Condition()

    def __enter__(self) -> bool:
        with self._changed:
            self._entered += 1
            self._changed.notify_all()
        return self._lock.__enter__()

    def __exit__(
        self, kind: type[BaseException] | None, error: BaseException | None, trace: TracebackType | None
    ) -> None:
        self._lock.__exit__(kind, error, trace)

    def wait_for(self, count: int) -> bool:
        with self._changed:
            return self._changed.wait_for(lambda: self._entered >= count, timeout=5)


class TestConstruction:
    def test_requires_a_key(self, monkeypatch: pytest.MonkeyPatch) -> None:
        monkeypatch.delenv("ORTEX_API_KEY", raising=False)
        with pytest.raises(AuthenticationError, match="pass api_key= or set ORTEX_API_KEY"):
            Ortex()
        with pytest.raises(AuthenticationError):
            Ortex(api_key="   ")

    def test_reads_the_environment(self, monkeypatch: pytest.MonkeyPatch, api: respx.MockRouter) -> None:
        monkeypatch.setenv("ORTEX_API_KEY", " env.key ")
        route = api.get("x/").mock(return_value=httpx.Response(200, json=envelope()))

        with Ortex(requests_per_second=5) as client:
            client.request("GET", "x/")

        assert route.calls.last.request.headers["Ortex-Api-Key"] == "env.key"

    @pytest.mark.parametrize("key", ["k.sec\nret", "k.sec ret", "k.sec\x00ret", "\ufeffk.secret", "k.secr\u00e9t"])
    def test_a_key_no_key_could_be_is_refused_without_being_shown(self, key: str) -> None:
        with pytest.raises(AuthenticationError, match="It is not shown here") as info:
            Ortex(api_key=key)

        assert "sec" not in str(info.value)

    @pytest.mark.parametrize("base_url", ["http://api.ortex.com/api/v11/", "ws://api.ortex.com/", "api.ortex.com/api"])
    def test_a_base_url_that_is_not_https_is_refused(self, base_url: str) -> None:
        with pytest.raises(ValueError, match="base_url must be https"):
            Ortex(api_key="k", base_url=base_url)

    def test_plain_http_is_allowed_to_this_machine(self) -> None:
        with Ortex(api_key="k", base_url="http://localhost:8000/api/v11") as client:
            assert client.base_url == "http://localhost:8000/api/v11/"

    def test_repr_survives_a_failed_construction(self) -> None:
        assert repr(Ortex.__new__(Ortex)) == "Ortex(base_url=None)"

    def test_no_network_at_construction(self, api: respx.MockRouter) -> None:
        Ortex(api_key="k").close()

        assert not api.calls

    def test_rejects_out_of_range_numbers(self) -> None:
        with pytest.raises(ValueError, match="timeout"):
            Ortex(api_key="k", timeout=0)
        with pytest.raises(ValueError, match="max_retries"):
            Ortex(api_key="k", max_retries=-1)
        with pytest.raises(ValueError, match="max_retry_wait"):
            Ortex(api_key="k", max_retry_wait=-1)
        with pytest.raises(ValueError, match="requests_per_second"):
            Ortex(api_key="k", requests_per_second=0)

    def test_repr_and_base_url_hide_the_key(self) -> None:
        client = Ortex(api_key="k.secret", base_url="https://example.test/api/v11")

        assert repr(client) == "Ortex(base_url='https://example.test/api/v11/')"
        assert client.base_url == "https://example.test/api/v11/"
        assert client.timeout == 30.0
        assert client.strict is False
        assert "secret" not in repr(client)
        client.close()

    def test_context_manager_closes(self, api: respx.MockRouter) -> None:
        with Ortex(api_key="k", requests_per_second=1) as client:
            pass
        with pytest.raises(RuntimeError, match="closed"):
            client.request("GET", "x/")


class TestHeadersAndUrls:
    def test_headers(self, client: Ortex, whoami: respx.Route, api: respx.MockRouter) -> None:
        route = api.get("stock/NASDAQ/AAPL/short/short_interest/").mock(
            return_value=httpx.Response(200, json=envelope())
        )

        client.request("GET", "stock/NASDAQ/AAPL/short/short_interest/")

        headers = route.calls.last.request.headers
        assert headers["Ortex-Api-Key"] == "k.secret"
        assert headers["User-Agent"] == f"ortex-python-sdk/{__version__}"
        assert headers["Accept"] == "application/json"

    def test_params_drop_none_and_leading_slash_is_tolerated(
        self, client: Ortex, whoami: respx.Route, api: respx.MockRouter
    ) -> None:
        route = api.get("bulk/short/ctb/").mock(return_value=httpx.Response(200, json=envelope()))

        client.request(
            "GET", "/bulk/short/ctb/", params={"index": "US500", "date": None, "split_adjusted": True, "page": 2}
        )

        assert str(route.calls.last.request.url) == f"{BASE_URL}bulk/short/ctb/?index=US500&split_adjusted=true&page=2"

    def test_absolute_urls_under_the_base_are_used_as_they_are(
        self, client: Ortex, whoami: respx.Route, api: respx.MockRouter
    ) -> None:
        route = api.get("reference/exchanges/list/").mock(return_value=httpx.Response(200, json=envelope()))

        client.request("GET", f"{BASE_URL}reference/exchanges/list/?page=2")

        assert str(route.calls.last.request.url) == f"{BASE_URL}reference/exchanges/list/?page=2"

    def test_absolute_urls_under_the_base_match_as_parsed(
        self, client: Ortex, whoami: respx.Route, api: respx.MockRouter
    ) -> None:
        route = api.get("reference/exchanges/list/").mock(return_value=httpx.Response(200, json=envelope()))

        client.request("GET", "HTTPS://API.ORTEX.COM:443/api/v11/reference/exchanges/list/?page=2")

        assert str(route.calls.last.request.url) == f"{BASE_URL}reference/exchanges/list/?page=2"

    @pytest.mark.parametrize(
        "url",
        [
            "https://evil.example/api/v11/whoami/",
            "HTTPS://evil.example/api/v11/whoami/",
            "Https://api.ortex.com.evil.example/api/v11/whoami/",
            "https://api.ortex.com@evil.example/api/v11/whoami/",
            "http://api.ortex.com/api/v11/whoami/",
            "ws://evil.example/api/v11/whoami/",
            "WSS://evil.example/api/v11/whoami/",
            "wss://api.ortex.com/api/v11/whoami/",
            "https://api.ortex.com/api/v11/../../internal/",
            "https://api.ortex.com:8443/api/v11/whoami/",
            "https://api.ortex.com/api/v1/whoami/",
            "https://api.ortex.com/api/v11/../v1/whoami/",
        ],
    )
    def test_absolute_urls_elsewhere_are_refused(
        self, client: Ortex, whoami: respx.Route, api: respx.MockRouter, url: str
    ) -> None:
        with pytest.raises(ValueError, match="is not under"):
            client.request("GET", url)

        assert all(call.request.url.host == "api.ortex.com" for call in api.calls)

    def test_a_redirect_is_an_error_and_is_not_followed(
        self, client: Ortex, whoami: respx.Route, api: respx.MockRouter
    ) -> None:
        route = api.get("x/").mock(return_value=httpx.Response(302, headers={"Location": f"{BASE_URL}y/"}))
        target = api.get("y/").mock(return_value=httpx.Response(200, json=DATA))

        with pytest.raises(OrtexError) as info:
            client.request("GET", "x/")

        assert info.value.status == 302
        assert (route.call_count, target.call_count) == (1, 0)

    def test_a_malformed_url_is_a_value_error(self, client: Ortex, whoami: respx.Route) -> None:
        with pytest.raises(ValueError, match="is not a valid URL"):
            client.request("GET", "https://api.ortex.com:port/api/v11/whoami/")

    def test_json_body_is_sent(self, client: Ortex, whoami: respx.Route, api: respx.MockRouter) -> None:
        route = api.post("universes/").mock(return_value=httpx.Response(201, json=envelope({"name": "u"})))

        client.request("POST", "universes/", json={"name": "u"})

        assert route.calls.last.request.content == b'{"name":"u"}'


class TestWhoami:
    def test_first_request_fetches_whoami_once_and_applies_the_rate(
        self, client: Ortex, whoami: respx.Route, api: respx.MockRouter
    ) -> None:
        api.get("x/").mock(return_value=httpx.Response(200, json=envelope()))

        client.request("GET", "x/")
        client.request("GET", "x/")

        assert whoami.call_count == 1
        assert client.key_info.tier == "Quant"
        assert client.key_info.rate_limit.requests == 5
        assert client._limiter.requests == 5
        assert client._limiter.window == 1.0
        assert client.credits_remaining == 1234.5

    def test_key_info_property_fetches_lazily(self, client: Ortex, whoami: respx.Route) -> None:
        assert whoami.call_count == 0
        info = client.key_info
        assert whoami.call_count == 1
        assert client.key_info is info
        assert whoami.call_count == 1

    def test_refresh_fetches_again(self, client: Ortex, whoami: respx.Route) -> None:
        first = client.key_info
        whoami.mock(return_value=httpx.Response(200, json=whoami_payload(tier="Developer", creditsRemaining=9)))

        second = client.refresh_key_info()

        assert whoami.call_count == 2
        assert first.tier == "Quant"
        assert second.tier == "Developer"
        assert client.key_info is second
        assert client.credits_remaining == 9.0

    def test_override_skips_whoami_but_key_info_still_works(self, whoami: respx.Route, api: respx.MockRouter) -> None:
        api.get("x/").mock(return_value=httpx.Response(200, json=envelope()))
        with Ortex(api_key="k", requests_per_second=2) as client:
            client.request("GET", "x/")
            assert whoami.call_count == 0
            assert client.key_info.rate_limit.requests == 5
            assert client._limiter.requests == 2

    def test_whoami_is_debited_from_the_configured_rate(
        self, client: Ortex, whoami: respx.Route, api: respx.MockRouter, sleeps: list[float]
    ) -> None:
        whoami.mock(return_value=httpx.Response(200, json=whoami_payload(rateLimit={"requests": 1, "per": "second"})))
        api.get("x/").mock(return_value=httpx.Response(200, json=envelope()))

        client.request("GET", "x/")

        assert len(sleeps) == 1
        assert sleeps[0] == pytest.approx(1.0, abs=0.05)

    def test_string_rate_limit_and_per_minute(self, client: Ortex, whoami: respx.Route) -> None:
        whoami.mock(return_value=httpx.Response(200, json=whoami_payload(rateLimit="120/min")))

        info = client.key_info

        assert info.rate_limit.requests == 120
        assert info.rate_limit.per == "minute"
        assert client._limiter.requests == 120
        assert client._limiter.window == 60.0

    def test_unparseable_rate_limit_keeps_the_conservative_rate(
        self, client: Ortex, whoami: respx.Route, caplog: pytest.LogCaptureFixture
    ) -> None:
        whoami.mock(return_value=httpx.Response(200, json=whoami_payload(rateLimit="plenty")))

        with caplog.at_level(logging.WARNING, logger="ortex"):
            _ = client.key_info

        assert client._limiter.requests == 1
        assert client._limiter.window == 1.0
        assert "unparseable rateLimit" in caplog.text

    def test_whoami_without_a_data_block_is_an_error(self, client: Ortex, whoami: respx.Route) -> None:
        whoami.mock(return_value=httpx.Response(200, json={"meta": {}}))

        with pytest.raises(OrtexError, match="whoami returned no data block"):
            _ = client.key_info

    def test_whoami_failure_propagates(self, client: Ortex, whoami: respx.Route) -> None:
        whoami.mock(return_value=httpx.Response(401, json=error_body(401, "apiKeyUnknown", "Unknown key")))

        with pytest.raises(AuthenticationError, match="Unknown key"):
            client.request("GET", "x/")

    def test_twenty_threads_share_one_whoami(self, client: Ortex, whoami: respx.Route, api: respx.MockRouter) -> None:
        api.get("x/").mock(return_value=httpx.Response(200, json=envelope()))
        failures: list[BaseException] = []

        def worker() -> None:
            try:
                client.request("GET", "x/")
            except BaseException as exc:
                failures.append(exc)

        threads = [threading.Thread(target=worker) for _ in range(20)]
        for thread in threads:
            thread.start()
        for thread in threads:
            thread.join()

        assert failures == []
        assert whoami.call_count == 1
        assert api.get("x/").call_count == 20

    def test_threads_behind_a_failing_whoami_share_its_error(self, client: Ortex, whoami: respx.Route) -> None:
        started = threading.Event()
        release = threading.Event()

        def refuse(request: httpx.Request) -> httpx.Response:
            started.set()
            release.wait(5)
            return httpx.Response(401, json=error_body(401, "apiKeyUnknown", "Unknown key"))

        whoami.mock(side_effect=refuse)
        failures: list[BaseException] = []

        def worker() -> None:
            try:
                client.request("GET", "x/")
            except BaseException as exc:
                failures.append(exc)

        lock = EntryCountingLock(client._whoami_lock)
        client._whoami_lock = lock  # type: ignore[assignment]
        first = threading.Thread(target=worker)
        first.start()
        assert started.wait(5)
        waiting = [threading.Thread(target=worker) for _ in range(19)]
        for thread in waiting:
            thread.start()
        assert lock.wait_for(20)
        release.set()
        for thread in [first, *waiting]:
            thread.join()

        assert whoami.call_count == 1
        assert len(failures) == 20
        assert all(isinstance(failure, AuthenticationError) for failure in failures)
        assert len({id(failure) for failure in failures}) == 20

    def test_a_forced_refresh_behind_a_failing_whoami_sends_its_own(self, client: Ortex, whoami: respx.Route) -> None:
        started = threading.Event()
        release = threading.Event()
        answers = iter(
            [
                httpx.Response(401, json=error_body(401, "apiKeyUnknown", "Unknown key")),
                httpx.Response(200, json=whoami_payload()),
            ]
        )

        def answer(request: httpx.Request) -> httpx.Response:
            if not started.is_set():
                started.set()
                release.wait(5)
            return next(answers)

        whoami.mock(side_effect=answer)
        lock = EntryCountingLock(client._whoami_lock)
        client._whoami_lock = lock  # type: ignore[assignment]
        failures: list[BaseException] = []

        def fail() -> None:
            try:
                client.request("GET", "x/")
            except BaseException as exc:
                failures.append(exc)

        first = threading.Thread(target=fail)
        first.start()
        assert started.wait(5)
        refreshed: list[object] = []
        second = threading.Thread(target=lambda: refreshed.append(client.refresh_key_info()))
        second.start()
        assert lock.wait_for(2)
        release.set()
        first.join()
        second.join()

        assert [type(failure) for failure in failures] == [AuthenticationError]
        assert whoami.call_count == 2
        assert refreshed == [client.key_info]

    def test_a_whoami_that_raises_something_else_does_not_leave_an_old_failure(
        self, client: Ortex, whoami: respx.Route
    ) -> None:
        started = threading.Event()
        release = threading.Event()
        calls = 0

        def answer(request: httpx.Request) -> httpx.Response:
            nonlocal calls
            calls += 1
            if calls == 1:
                return httpx.Response(401, json=error_body(401, "apiKeyUnknown", "Unknown key"))
            if calls == 2:
                started.set()
                release.wait(5)
                raise RuntimeError("not an API error")
            return httpx.Response(200, json=whoami_payload())

        whoami.mock(side_effect=answer)
        with pytest.raises(AuthenticationError):
            client.key_info  # noqa: B018
        lock = EntryCountingLock(client._whoami_lock)
        client._whoami_lock = lock  # type: ignore[assignment]
        outcomes: list[object] = []

        def load() -> None:
            try:
                outcomes.append(client.key_info)
            except BaseException as exc:
                outcomes.append(exc)

        first = threading.Thread(target=load)
        first.start()
        assert started.wait(5)
        second = threading.Thread(target=load)
        second.start()
        assert lock.wait_for(2)
        release.set()
        first.join()
        second.join()

        assert whoami.call_count == 3
        assert sorted(type(outcome).__name__ for outcome in outcomes) == ["KeyInfo", "RuntimeError"]

    def test_a_call_after_a_failed_whoami_tries_again(self, client: Ortex, whoami: respx.Route) -> None:
        whoami.mock(
            side_effect=[
                httpx.Response(401, json=error_body(401, "apiKeyUnknown", "Unknown key")),
                httpx.Response(200, json=whoami_payload()),
            ]
        )

        with pytest.raises(AuthenticationError):
            _ = client.key_info
        assert client.key_info.tier == "Quant"
        assert whoami.call_count == 2


class TestSuccess:
    def test_returns_the_envelope_and_tracks_credits(
        self, client: Ortex, whoami: respx.Route, api: respx.MockRouter
    ) -> None:
        body = envelope([{"a": 1}], meta={"credits": {"used": 1.5, "remaining": 98.5}})
        api.get("x/").mock(return_value=httpx.Response(200, json=body))

        result = client.request("GET", "x/")

        assert result == body
        assert client.credits_remaining == 98.5

    def test_credits_absent_leaves_the_last_value(
        self, client: Ortex, whoami: respx.Route, api: respx.MockRouter
    ) -> None:
        api.get("x/").mock(
            return_value=httpx.Response(200, json=envelope(meta={"credits": {"used": None, "remaining": None}}))
        )

        client.request("GET", "x/")

        assert client.credits_remaining == 1234.5

    def test_non_json_success_is_an_error(self, client: Ortex, whoami: respx.Route, api: respx.MockRouter) -> None:
        api.get("x/").mock(
            return_value=httpx.Response(200, text="<html>login</html>", headers={"Content-Type": "text/html"})
        )

        with pytest.raises(OrtexError, match="returned text/html instead of JSON") as info:
            client.request("GET", "x/")
        assert info.value.status == 200
        assert info.value.body == "<html>login</html>"

    def test_non_object_json_is_an_error(self, client: Ortex, whoami: respx.Route, api: respx.MockRouter) -> None:
        api.get("x/").mock(return_value=httpx.Response(200, json=[1, 2]))

        with pytest.raises(OrtexError, match="returned a JSON list instead of the v11 envelope"):
            client.request("GET", "x/")

    def test_rate_headers_tighten_the_limiter(
        self, client: Ortex, whoami: respx.Route, api: respx.MockRouter, sleeps: list[float]
    ) -> None:
        api.get("x/").mock(
            return_value=httpx.Response(
                200, json=envelope(), headers={"RateLimit-Remaining": "0", "RateLimit-Reset": "2"}
            )
        )

        client.request("GET", "x/")
        client.request("GET", "x/")

        assert len(sleeps) == 1
        assert sleeps[0] == pytest.approx(2.0, abs=0.05)

    @pytest.mark.parametrize(
        ("remaining", "reset"), [("none", "soon"), ("0", "inf"), ("0", "nan"), ("0", "-5"), ("0", "1e999")]
    )
    def test_malformed_rate_headers_are_ignored(
        self,
        client: Ortex,
        whoami: respx.Route,
        api: respx.MockRouter,
        sleeps: list[float],
        remaining: str,
        reset: str,
    ) -> None:
        api.get("x/").mock(
            return_value=httpx.Response(
                200, json=envelope(), headers={"RateLimit-Remaining": remaining, "RateLimit-Reset": reset}
            )
        )

        client.request("GET", "x/")
        client.request("GET", "x/")

        assert sleeps == []

    def test_a_reset_header_never_holds_back_longer_than_max_retry_wait(
        self, whoami: respx.Route, api: respx.MockRouter, sleeps: list[float]
    ) -> None:
        api.get("x/").mock(
            return_value=httpx.Response(
                200, json=envelope(), headers={"RateLimit-Remaining": "0", "RateLimit-Reset": "1794950400"}
            )
        )

        with Ortex(api_key="k", max_retry_wait=30) as client:
            client.request("GET", "x/")
            client.request("GET", "x/")

        assert sleeps == [pytest.approx(30.0, abs=0.05)]

    def test_a_hostile_body_or_header_is_still_an_ortex_error(
        self, client: Ortex, whoami: respx.Route, api: respx.MockRouter
    ) -> None:
        deep = b"[" * 100_000 + b"]" * 100_000
        api.get("deep/").mock(return_value=httpx.Response(200, content=deep))
        api.get("deep-error/").mock(return_value=httpx.Response(400, content=deep))
        api.get("date/").mock(
            return_value=httpx.Response(
                400, json=error_body(400, "x"), headers={"Retry-After": "Wed, 21 Oct 99999999999999999999 07:28:00 GMT"}
            )
        )

        # Whether 100,000 nested lists parse depends on the interpreter and its stack: either it is
        # refused as not JSON, or it parses and is refused as not the envelope.
        with pytest.raises(OrtexError, match=r"instead of JSON|instead of the v11 envelope"):
            client.request("GET", "deep/")
        with pytest.raises(OrtexError, match="HTTP 400"):
            client.request("GET", "deep-error/")
        with pytest.raises(OrtexError) as info:
            client.request("GET", "date/")
        assert info.value.retry_after is None

    def test_debug_log_carries_the_request_id(
        self, client: Ortex, whoami: respx.Route, api: respx.MockRouter, caplog: pytest.LogCaptureFixture
    ) -> None:
        api.get("x/").mock(
            return_value=httpx.Response(
                200,
                json=envelope(meta={"credits": {"used": 1, "remaining": 9}}),
                headers={"Ortex-Request-Id": "rid-42"},
            )
        )

        with caplog.at_level(logging.DEBUG, logger="ortex"):
            client.request("GET", "x/")

        assert "GET x/ -> 200, request id rid-42, credits used 1.0 remaining 9.0" in caplog.text


class TestRetry:
    def test_429_waits_retry_after_and_succeeds(
        self, client: Ortex, whoami: respx.Route, api: respx.MockRouter, sleeps: list[float]
    ) -> None:
        route = api.get("x/").mock(
            side_effect=[
                httpx.Response(429, json=error_body(429, "rateLimited"), headers={"Retry-After": "2"}),
                httpx.Response(200, json=envelope()),
            ]
        )

        client.request("GET", "x/")

        assert route.call_count == 2
        assert sleeps == [2.0]

    def test_429_exhausts_retries(
        self, client: Ortex, whoami: respx.Route, api: respx.MockRouter, sleeps: list[float]
    ) -> None:
        route = api.get("x/").mock(
            return_value=httpx.Response(429, json=error_body(429, "rateLimited"), headers={"Retry-After": "1"})
        )

        with pytest.raises(RateLimitError) as info:
            client.request("GET", "x/")

        assert route.call_count == 4
        assert len(sleeps) == 3
        assert all(wait >= 1.0 for wait in sleeps)
        assert client._limiter.share < 1.0
        assert info.value.retry_after == 1.0

    def test_retry_after_above_the_bound_is_not_slept_on(
        self, client: Ortex, whoami: respx.Route, api: respx.MockRouter, sleeps: list[float]
    ) -> None:
        route = api.get("x/").mock(
            return_value=httpx.Response(429, json=error_body(429, "rateLimited"), headers={"Retry-After": "120"})
        )

        with pytest.raises(RateLimitError) as info:
            client.request("GET", "x/")

        assert route.call_count == 1
        assert sleeps == []
        assert info.value.retry_after == 120.0

    def test_503_busy_honors_retry_after(
        self, client: Ortex, whoami: respx.Route, api: respx.MockRouter, sleeps: list[float]
    ) -> None:
        route = api.get("x/").mock(
            side_effect=[
                httpx.Response(
                    503, json=error_body(503, "dataServiceBusy", retryable=True), headers={"Retry-After": "3"}
                ),
                httpx.Response(200, json=envelope()),
            ]
        )

        client.request("GET", "x/")

        assert route.call_count == 2
        assert sleeps == [3.0]

    def test_5xx_without_envelope_backs_off(
        self, client: Ortex, whoami: respx.Route, api: respx.MockRouter, sleeps: list[float]
    ) -> None:
        route = api.get("x/").mock(
            side_effect=[
                httpx.Response(502, text="<html>bad gateway</html>"),
                httpx.Response(500, text=""),
                httpx.Response(200, json=envelope()),
            ]
        )

        client.request("GET", "x/")

        assert route.call_count == 3
        assert sleeps == [1.0, 2.0]

    def test_timeouts_back_off_then_raise(
        self, client: Ortex, whoami: respx.Route, api: respx.MockRouter, sleeps: list[float]
    ) -> None:
        route = api.get("x/").mock(side_effect=httpx.ReadTimeout("slow"))

        with pytest.raises(RequestTimeout, match="GET x/ timed out after 30s") as info:
            client.request("GET", "x/")

        assert route.call_count == 4
        assert sleeps == [1.0, 2.0, 4.0]
        assert isinstance(info.value.__cause__, httpx.ReadTimeout)
        assert isinstance(info.value, TimeoutError)

    def test_connection_errors_are_transport_errors(
        self, client: Ortex, whoami: respx.Route, api: respx.MockRouter
    ) -> None:
        api.get("x/").mock(side_effect=httpx.ConnectError("refused"))

        with pytest.raises(TransportError, match="GET x/ failed: refused") as info:
            client.request("GET", "x/")

        assert not isinstance(info.value, RequestTimeout)
        assert isinstance(info.value.__cause__, httpx.ConnectError)

    def test_a_write_that_may_have_arrived_is_sent_once(
        self, client: Ortex, whoami: respx.Route, api: respx.MockRouter, sleeps: list[float]
    ) -> None:
        post = api.post("universes/").mock(
            return_value=httpx.Response(503, json=error_body(503, "dataServiceBusy", retryable=True))
        )
        delete = api.delete("universes/growth/").mock(side_effect=httpx.ReadTimeout("slow"))

        with pytest.raises(OrtexError) as info:
            client.request("POST", "universes/", json={})
        with pytest.raises(RequestTimeout):
            client.request("DELETE", "universes/growth/")

        assert (post.call_count, delete.call_count) == (1, 1)
        assert sleeps == []
        assert info.value.code == "dataServiceBusy"

    @pytest.mark.parametrize("method", ["POST", "PATCH", "DELETE"])
    @pytest.mark.parametrize("failure", FAILURES_AFTER_CONNECTING, ids=lambda failure: type(failure).__name__)
    def test_a_write_is_sent_once_unless_the_connection_was_never_made(
        self,
        client: Ortex,
        whoami: respx.Route,
        api: respx.MockRouter,
        sleeps: list[float],
        method: str,
        failure: httpx.TransportError,
    ) -> None:
        write = api.request(method, "universes/growth/").mock(side_effect=failure)

        with pytest.raises(TransportError) as info:
            client.request(method, "universes/growth/", json={})

        assert write.call_count == 1
        assert sleeps == []
        assert info.value.__cause__ is failure

    @pytest.mark.parametrize("failure", FAILURES_AFTER_CONNECTING, ids=lambda failure: type(failure).__name__)
    def test_a_read_is_sent_again_after_the_failures_that_stop_a_write(
        self,
        client: Ortex,
        whoami: respx.Route,
        api: respx.MockRouter,
        sleeps: list[float],
        failure: httpx.TransportError,
    ) -> None:
        read = api.get("universes/growth/").mock(side_effect=[failure, httpx.Response(200, json=DATA)])

        assert client.request("GET", "universes/growth/") == DATA

        assert read.call_count == 2
        assert sleeps == [1.0]

    def test_a_write_the_server_cannot_have_acted_on_is_retried(
        self, client: Ortex, whoami: respx.Route, api: respx.MockRouter, sleeps: list[float]
    ) -> None:
        delete = api.delete("universes/growth/").mock(
            side_effect=[httpx.ConnectError("refused"), httpx.ConnectTimeout("slow"), httpx.Response(200, json=DATA)]
        )
        post = api.post("universes/").mock(
            side_effect=[
                httpx.Response(429, json=error_body(429, "rateLimited"), headers={"Retry-After": "2"}),
                httpx.Response(201, json=DATA),
            ]
        )

        assert client.request("DELETE", "universes/growth/") == DATA
        assert client.request("POST", "universes/", json={}) == DATA

        assert (delete.call_count, post.call_count) == (3, 2)
        assert sleeps[:2] == [1.0, 2.0]

    @pytest.mark.parametrize(
        ("status", "code"), [(400, "invalidParameter"), (401, "apiKeyUnknown"), (404, "notFound"), (422, "invalid")]
    )
    def test_client_errors_raise_immediately(
        self, client: Ortex, whoami: respx.Route, api: respx.MockRouter, status: int, code: str
    ) -> None:
        route = api.get("x/").mock(return_value=httpx.Response(status, json=error_body(status, code)))

        with pytest.raises(OrtexError) as info:
            client.request("GET", "x/")

        assert route.call_count == 1
        assert info.value.code == code

    def test_denylisted_is_never_retried(
        self, client: Ortex, whoami: respx.Route, api: respx.MockRouter, sleeps: list[float]
    ) -> None:
        route = api.get("x/").mock(
            return_value=httpx.Response(
                403,
                json=error_body(403, "apiKeyDenylisted", retryable=True, context={"until": "2026-12-01T00:00:00Z"}),
                headers={"Retry-After": "5"},
            )
        )

        with pytest.raises(KeyDenylistedError) as info:
            client.request("GET", "x/")

        assert route.call_count == 1
        assert sleeps == []
        assert info.value.until is not None

    def test_retry_is_logged(
        self, client: Ortex, whoami: respx.Route, api: respx.MockRouter, caplog: pytest.LogCaptureFixture
    ) -> None:
        api.get("x/").mock(
            side_effect=[
                httpx.Response(429, json=error_body(429, "rateLimited"), headers={"Retry-After": "2"}),
                httpx.Response(200, json=envelope()),
            ]
        )

        with caplog.at_level(logging.INFO, logger="ortex"):
            client.request("GET", "x/")

        assert (
            "GET x/: [429 rateLimited] Something went wrong (request id req-1; "
            "see https://docs.ortex.com/errors#rateLimited); retry 1 of 3 in 2.0s"
        ) in caplog.text


class TestCreditsBreaker:
    EXHAUSTED = error_body(402, "creditsExhausted", "No credits left this cycle", context={"remaining": 0})

    def test_402_trips_the_breaker(
        self, client: Ortex, whoami: respx.Route, api: respx.MockRouter, caplog: pytest.LogCaptureFixture
    ) -> None:
        route = api.get("x/").mock(return_value=httpx.Response(402, json=self.EXHAUSTED))

        with caplog.at_level(logging.WARNING, logger="ortex"), pytest.raises(CreditsExhaustedError) as first:
            client.request("GET", "x/")
        with pytest.raises(CreditsExhaustedError) as second:
            client.request("GET", "x/")

        assert route.call_count == 1
        assert client.credits_exhausted is True
        assert client.credits_remaining == 0.0
        assert first.value.message == "No credits left this cycle"
        assert second.value.message == (
            "No credits left this cycle (not sent: the client refuses metered requests until "
            "refresh_key_info() reports credits)"
        )
        assert second.value.context == {"remaining": 0}
        assert second.value is not first.value
        assert "credits exhausted; metered requests are refused" in caplog.text

    def test_a_request_that_waited_for_the_limiter_is_refused_if_the_breaker_opened_meanwhile(
        self, client: Ortex, whoami: respx.Route, api: respx.MockRouter, monkeypatch: pytest.MonkeyPatch
    ) -> None:
        route = api.get("x/").mock(return_value=httpx.Response(402, json=self.EXHAUSTED))
        with pytest.raises(CreditsExhaustedError) as first:
            client.request("GET", "x/")
        stored, client._credits_exhausted = client._credits_exhausted, None
        acquire = client._limiter.acquire

        def another_thread_gets_the_402_while_this_one_waits() -> float:
            client._credits_exhausted = stored
            return acquire()

        monkeypatch.setattr(client._limiter, "acquire", another_thread_gets_the_402_while_this_one_waits)

        with pytest.raises(CreditsExhaustedError, match="not sent"):
            client.request("GET", "x/")

        assert route.call_count == 1
        assert first.value.status == 402

    def test_any_402_trips_the_breaker_and_is_not_retried(
        self, client: Ortex, whoami: respx.Route, api: respx.MockRouter, sleeps: list[float]
    ) -> None:
        route = api.get("x/").mock(
            return_value=httpx.Response(
                402, json=error_body(402, "somethingElse", retryable=True), headers={"Retry-After": "1"}
            )
        )

        with pytest.raises(CreditsExhaustedError) as info:
            client.request("GET", "x/")

        assert route.call_count == 1
        assert sleeps == []
        assert info.value.code == "somethingElse"
        assert client.credits_exhausted is True

    def test_unmetered_requests_still_go(self, client: Ortex, whoami: respx.Route, api: respx.MockRouter) -> None:
        api.get("x/").mock(return_value=httpx.Response(402, json=self.EXHAUSTED))
        free = api.get("enterprise/y/").mock(return_value=httpx.Response(200, json=envelope()))
        with pytest.raises(CreditsExhaustedError):
            client.request("GET", "x/")

        client.request("GET", "enterprise/y/", metered=False)

        assert free.call_count == 1

    def test_refresh_resumes_only_when_credits_are_back(
        self, client: Ortex, whoami: respx.Route, api: respx.MockRouter
    ) -> None:
        route = api.get("x/").mock(return_value=httpx.Response(402, json=self.EXHAUSTED))
        with pytest.raises(CreditsExhaustedError):
            client.request("GET", "x/")

        whoami.mock(return_value=httpx.Response(200, json=whoami_payload(creditsRemaining=0)))
        client.refresh_key_info()
        with pytest.raises(CreditsExhaustedError):
            client.request("GET", "x/")
        assert route.call_count == 1

        whoami.mock(return_value=httpx.Response(200, json=whoami_payload(creditsRemaining=50)))
        route.mock(return_value=httpx.Response(200, json=envelope()))
        client.refresh_key_info()
        client.request("GET", "x/")

        assert client.credits_exhausted is False
        assert route.call_count == 2

    def test_refresh_resumes_for_an_uncharged_key(
        self, client: Ortex, whoami: respx.Route, api: respx.MockRouter
    ) -> None:
        api.get("x/").mock(side_effect=[httpx.Response(402, json=self.EXHAUSTED), httpx.Response(200, json=envelope())])
        with pytest.raises(CreditsExhaustedError):
            client.request("GET", "x/")

        whoami.mock(return_value=httpx.Response(200, json=whoami_payload(creditsRemaining=None, enterprise=True)))
        client.refresh_key_info()

        assert client.credits_exhausted is False
        assert client.credits_remaining is None
        client.request("GET", "x/")

    def test_a_refresh_forgets_a_balance_whoami_no_longer_reports(
        self, client: Ortex, whoami: respx.Route, api: respx.MockRouter
    ) -> None:
        api.get("x/").mock(return_value=httpx.Response(200, json=envelope(meta={"credits": {"remaining": 7}})))
        whoami.mock(return_value=httpx.Response(200, json=whoami_payload(creditsRemaining=None)))

        client.request("GET", "x/")
        assert client.credits_remaining == 7.0

        client.refresh_key_info()
        assert client.credits_remaining is None
