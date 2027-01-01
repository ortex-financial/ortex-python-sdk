"""The client against a real HTTP server on this machine: real sockets, real clock, nothing mocked.

Each test is one promise the client makes that only holds if ``httpx`` and the operating system
behave as the mocked tests assume. A test that waits says so in its name; none waits for more
than one backoff or one rate-limit window. A wait is asserted as a lower bound only: the client
guarantees it waits at least that long, and an upper bound would fail on a slow runner.
"""

from __future__ import annotations

import gzip
import json
import logging
import threading
import time
import warnings
from datetime import date

import httpx
import pytest

from ortex import (
    CreditsExhaustedError,
    IgnoredParameterError,
    IgnoredParameterWarning,
    InstrumentNotFoundError,
    Ortex,
    OrtexError,
    RequestTimeout,
    ServerError,
    TransportError,
    __version__,
)
from tests.core.conftest import envelope, error_body, whoami_payload
from tests.e2e.conftest import API_PATH, DROP, KEY, LocalApi, Reply, closed_port, json_reply

CTB = "stock/NYSE/AMC/short/ctb/"
ROWS = [{"date": "2026-01-02", "costToBorrowAvg": 1.5}]
WRITES = ["POST", "PATCH", "DELETE"]


def page(rows: list[dict[str, object]], next_url: str | None) -> dict[str, object]:
    body = envelope(rows)
    body["pagination"]["next"] = next_url
    return body


class TestRequests:
    def test_a_generated_call_arrives_with_the_key_and_its_arguments(self, server: LocalApi, client: Ortex) -> None:
        server.script("GET", CTB, json_reply(envelope(ROWS), headers={"Ortex-Request-Id": "req-7"}))

        response = client.stock("NYSE", "AMC").short.ctb(from_date=date(2026, 1, 1), page_size=50)

        (seen,) = server.received("GET", CTB)
        assert response.rows == ROWS
        assert response.request_id == "req-7"
        assert seen.query == {"from_date": ["2026-01-01"], "page_size": ["50"]}
        assert seen.headers["ortex-api-key"] == KEY
        assert seen.headers["user-agent"] == f"ortex-python-sdk/{__version__}"
        assert seen.headers["accept"] == "application/json"

    def test_whoami_is_asked_once_and_the_key_goes_with_every_request(self, server: LocalApi, client: Ortex) -> None:
        server.script("GET", CTB, json_reply(envelope(ROWS)))

        for _ in range(3):
            client.stock("NYSE", "AMC").short.ctb(from_date="2026-01-01")

        assert [seen.path for seen in server.arrivals] == [API_PATH + "whoami/"] + [API_PATH + CTB] * 3
        assert {seen.headers.get("ortex-api-key") for seen in server.arrivals} == {KEY}
        assert client.key_info.rate_limit.requests == 100

    def test_a_write_arrives_as_a_json_body(self, server: LocalApi, client: Ortex) -> None:
        server.script("POST", "universes/growth/constituents/", json_reply(envelope({"added": 1})))

        client.universes("growth").constituents.add(constituents=[{"ortex_tid": 1}], as_of=date(2026, 1, 2))

        (seen,) = server.received("POST", "universes/growth/constituents/")
        assert json.loads(seen.body) == {"constituents": [{"ortex_tid": 1}], "as_of": "2026-01-02"}
        assert seen.headers["content-type"] == "application/json"
        assert seen.query == {}

    def test_what_the_user_names_stays_inside_its_path_segment(self, server: LocalApi, client: Ortex) -> None:
        stock_path = "stock/NYSE/BRK%20B%3Fx%23y/short/ctb/"
        universe_path = "universes/a%3Fb%23c%20%25/"
        server.script("GET", stock_path, json_reply(envelope(ROWS)))
        server.script("GET", universe_path, json_reply(envelope({"name": "a?b#c %"})))

        client.stock("NYSE", "BRK B?x#y").short.ctb(from_date="2026-01-01")
        client.universes("a?b#c %").retrieve()

        (stock,) = server.received("GET", stock_path)
        (universe,) = server.received("GET", universe_path)
        assert stock.query == {"from_date": ["2026-01-01"]}
        assert universe.query == {}

    def test_a_compressed_response_is_decoded(self, server: LocalApi, client: Ortex) -> None:
        body = gzip.compress(json.dumps(envelope(ROWS)).encode())
        headers = (("Content-Type", "application/json"), ("Content-Encoding", "gzip"))
        server.script("GET", CTB, Reply(body=body, headers=headers))

        assert client.fetch("GET", CTB).rows == ROWS
        assert "gzip" in server.received("GET", CTB)[0].headers["accept-encoding"]

    def test_a_connection_the_server_closed_is_replaced(self, server: LocalApi, client: Ortex) -> None:
        server.script("POST", "universes/", json_reply(envelope({"name": "growth"}), headers={"Connection": "close"}))

        for _ in range(3):
            assert client.request("POST", "universes/", json={"name": "growth"})["data"] == {"name": "growth"}

        assert len(server.received("POST", "universes/")) == 3


class TestPagination:
    def test_pages_follow_the_absolute_links_the_server_sends(self, server: LocalApi, client: Ortex) -> None:
        server.script(
            "GET",
            CTB,
            json_reply(page([{"n": 1}], f"{server.url}{CTB}?page=2&page_size=1"), headers={"Ortex-Request-Id": "a"}),
            json_reply(page([{"n": 2}], f"{server.url}{CTB}?page=3&page_size=1"), headers={"Ortex-Request-Id": "b"}),
            json_reply(page([{"n": 3}], None), headers={"Ortex-Request-Id": "c"}),
        )

        first = client.stock("NYSE", "AMC").short.ctb(from_date="2026-01-01", page_size=1)
        pages = list(first.pages())

        assert [each.rows for each in pages] == [[{"n": 1}], [{"n": 2}], [{"n": 3}]]
        assert [each.request_id for each in pages] == ["a", "b", "c"]
        assert [seen.query for seen in server.received("GET", CTB)] == [
            {"from_date": ["2026-01-01"], "page_size": ["1"]},
            {"page": ["2"], "page_size": ["1"]},
            {"page": ["3"], "page_size": ["1"]},
        ]

    def test_all_pages_become_one_frame(self, server: LocalApi, client: Ortex) -> None:
        server.script(
            "GET",
            CTB,
            json_reply(page([{"n": 1, "v": None}], f"{server.url}{CTB}?page=2")),
            json_reply(page([{"n": 2, "v": 0.5}], None)),
        )

        frame = client.fetch("GET", CTB).all()

        assert frame["n"].tolist() == [1, 2]
        assert len(server.received("GET", CTB)) == 2

    def test_a_next_link_to_another_origin_is_refused_and_the_key_stays_here(
        self, server: LocalApi, elsewhere: LocalApi, client: Ortex
    ) -> None:
        server.script("GET", CTB, json_reply(page([{"n": 1}], f"{elsewhere.url}{CTB}?page=2")))

        with pytest.raises(OrtexError, match="next link the client will not follow"):
            list(client.fetch("GET", CTB).pages())

        assert elsewhere.arrivals == []

    def test_a_redirect_is_not_followed(self, server: LocalApi, elsewhere: LocalApi, client: Ortex) -> None:
        server.script("GET", CTB, Reply(status=302, headers=(("Location", elsewhere.url + CTB),)))

        with pytest.raises(OrtexError) as info:
            client.fetch("GET", CTB)

        assert info.value.status == 302
        assert len(server.received("GET", CTB)) == 1
        assert elsewhere.arrivals == []


class TestFailures:
    def test_an_error_envelope_is_raised_as_its_class(self, server: LocalApi, client: Ortex) -> None:
        body = error_body(404, "instrumentNotFound", "No listing NYSE/NOPE", requestId="req-404")
        server.script("GET", "stock/NYSE/NOPE/short/ctb/", json_reply(body, 404))

        with pytest.raises(InstrumentNotFoundError, match="No listing NYSE/NOPE") as info:
            client.stock("NYSE", "NOPE").short.ctb(from_date="2026-01-01")

        assert (info.value.status, info.value.code, info.value.request_id) == (404, "instrumentNotFound", "req-404")
        assert len(server.received("GET", "stock/NYSE/NOPE/short/ctb/")) == 1

    def test_a_success_that_is_not_json_is_an_error(self, server: LocalApi, client: Ortex) -> None:
        server.script("GET", CTB, Reply(body=b"<html>maintenance</html>", headers=(("Content-Type", "text/html"),)))

        with pytest.raises(OrtexError, match="returned text/html instead of JSON") as info:
            client.fetch("GET", CTB)

        assert info.value.body == "<html>maintenance</html>"

    def test_an_ignored_parameter_warns_and_a_strict_client_raises(self, server: LocalApi, client: Ortex) -> None:
        ignored = [{"parameter": "to_date", "reason": "unsupported", "note": None}]
        server.script("GET", CTB, json_reply(envelope(ROWS, ignored=ignored)))

        with pytest.warns(IgnoredParameterWarning, match="to_date") as caught:
            client.stock("NYSE", "AMC").short.ctb(from_date="2026-01-01")
        with (
            Ortex(api_key=KEY, base_url=server.url, strict=True) as strict,
            pytest.raises(IgnoredParameterError, match="to_date"),
        ):
            strict.stock("NYSE", "AMC").short.ctb(from_date="2026-01-01")

        assert caught[0].filename == __file__

    def test_exhausted_credits_stop_metered_requests_until_whoami_reports_some(
        self, server: LocalApi, client: Ortex
    ) -> None:
        server.script("GET", CTB, json_reply(error_body(402, "creditsExhausted", "No credits left"), 402))

        with pytest.raises(CreditsExhaustedError, match="No credits left"):
            client.fetch("GET", CTB)
        with pytest.raises(CreditsExhaustedError, match="not sent"):
            client.fetch("GET", CTB)

        assert len(server.received("GET", CTB)) == 1
        assert client.credits_exhausted

        server.script("GET", CTB, json_reply(envelope(ROWS)))
        client.refresh_key_info()

        assert client.fetch("GET", CTB).rows == ROWS
        assert not client.credits_exhausted


class TestRetries:
    """Each of these waits for one real backoff, between half a second and a second."""

    def test_a_read_is_sent_again_after_the_connection_drops(self, server: LocalApi, client: Ortex) -> None:
        server.script("GET", CTB, DROP, json_reply(envelope(ROWS)))

        assert client.fetch("GET", CTB).rows == ROWS
        assert len(server.received("GET", CTB)) == 2

    @pytest.mark.parametrize("method", WRITES)
    def test_a_write_is_sent_once_when_the_connection_drops(self, server: LocalApi, client: Ortex, method: str) -> None:
        server.script(method, "universes/growth/", DROP, json_reply(envelope({"name": "growth"})))

        with pytest.raises(TransportError) as info:
            client.request(method, "universes/growth/", json={"name": "value"})

        assert not isinstance(info.value, RequestTimeout)
        assert len(server.received(method, "universes/growth/")) == 1

    def test_a_read_is_sent_again_after_a_timeout(self, server: LocalApi) -> None:
        server.script("GET", CTB, json_reply(envelope([]), delay=1.0), json_reply(envelope(ROWS)))

        with Ortex(api_key=KEY, base_url=server.url, timeout=0.4, max_retries=1) as client:
            assert client.fetch("GET", CTB).rows == ROWS

        assert len(server.received("GET", CTB)) == 2

    @pytest.mark.parametrize("method", WRITES)
    def test_a_write_is_sent_once_when_the_answer_times_out(self, server: LocalApi, method: str) -> None:
        server.script(method, "universes/growth/", json_reply(envelope({}), delay=1.0), json_reply(envelope({})))

        with (
            Ortex(api_key=KEY, base_url=server.url, timeout=0.4, max_retries=1) as client,
            pytest.raises(RequestTimeout, match=r"timed out after 0\.4s"),
        ):
            client.request(method, "universes/growth/", json={"name": "value"})

        assert len(server.received(method, "universes/growth/")) == 1

    @pytest.mark.parametrize("method", ["GET", "POST"])
    def test_a_refused_connection_is_tried_again_whatever_the_method(
        self, method: str, caplog: pytest.LogCaptureFixture
    ) -> None:
        base_url = f"http://127.0.0.1:{closed_port()}{API_PATH}"

        with (
            caplog.at_level(logging.INFO, logger="ortex"),
            Ortex(api_key=KEY, base_url=base_url, requests_per_second=100, max_retries=1) as client,
            pytest.raises(TransportError) as info,
        ):
            client.request(method, "universes/", json={})

        assert isinstance(info.value.__cause__, httpx.ConnectError)
        assert [record.getMessage().count("retry 1 of 1") for record in caplog.records] == [1]

    def test_a_gateway_page_is_retried_then_raised_with_its_text(self, server: LocalApi, client: Ortex) -> None:
        server.script("GET", CTB, Reply(status=502, body=b"<html>bad gateway</html>"))

        with pytest.raises(ServerError) as info:
            client.fetch("GET", CTB)

        assert (info.value.status, info.value.code, info.value.body) == (502, None, "<html>bad gateway</html>")
        assert len(server.received("GET", CTB)) == 2

    def test_a_429_waits_as_long_as_retry_after_says(self, server: LocalApi, client: Ortex) -> None:
        refusal = json_reply(error_body(429, "rateLimited", retryable=True), 429, headers={"Retry-After": "1"})
        server.script("POST", "universes/", refusal, json_reply(envelope({"name": "growth"})))

        started = time.monotonic()
        body = client.request("POST", "universes/", json={"name": "growth"})
        elapsed = time.monotonic() - started

        first, second = server.received("POST", "universes/")
        assert body["data"] == {"name": "growth"}
        assert elapsed >= 1.0
        assert second.at - first.at >= 0.95


class TestRateLimit:
    def test_threads_share_one_whoami_and_stay_inside_the_rate_it_reports(self, server: LocalApi) -> None:
        """Eleven requests on a key allowed ten a second cannot finish inside the first second."""
        server.script("GET", "whoami/", json_reply(whoami_payload(rateLimit={"requests": 10, "per": "second"})))
        server.script("GET", CTB, json_reply(envelope(ROWS)))
        failures: list[BaseException] = []

        def work(client: Ortex) -> None:
            try:
                client.fetch("GET", CTB)
            except BaseException as error:
                failures.append(error)

        with Ortex(api_key=KEY, base_url=server.url) as client, warnings.catch_warnings():
            warnings.simplefilter("error")
            threads = [threading.Thread(target=work, args=(client,)) for _ in range(11)]
            started = time.monotonic()
            for thread in threads:
                thread.start()
            for thread in threads:
                thread.join(timeout=30)
            elapsed = time.monotonic() - started

        assert not any(thread.is_alive() for thread in threads)
        assert failures == []
        assert len(server.received("GET", "whoami/")) == 1
        assert len(server.received("GET", CTB)) == 11
        assert elapsed >= 1.0
