from __future__ import annotations

import logging
import warnings
from datetime import UTC, date, datetime
from typing import Any

import httpx
import pytest
import respx

from ortex import (
    Availability,
    Credits,
    FundInstrument,
    IgnoredParameter,
    IgnoredParameterError,
    IgnoredParameterWarning,
    Instrument,
    Ortex,
    OrtexError,
    OrtexResponse,
    Pagination,
    Restriction,
    ValidationError,
)
from ortex._core import response as r
from tests.core.conftest import BASE_URL, envelope

INSTRUMENT = {
    "exchange_symbol": "NASDAQ",
    "ticker": "AAPL",
    "companyName": "Apple Inc.",
    "ortexCid": 1045749,
    "ortexSid": 3020802,
    "ortexTid": 6683219,
    "isin": "US0378331005",
    "figi": "BBG000B9Y5X2",
    "mic": "XNAS",
    "operatingMic": "XNAS",
}
EXTENDED = {
    **INSTRUMENT,
    "exchangeCountry": "US",
    "mainTid": True,
    "shareClassFigi": "BBG001S5N8V8",
    "tidCurrency": "USD",
    "changes": [{"field": "ticker", "from": "APPL", "to": "AAPL", "on": "2026-02-01"}],
}
FUND = {
    "exchange_symbol": "NYSEARCA",
    "ticker": "SPY",
    "exchange": "NYSE Arca",
    "mic": "ARCX",
    "isin": "US78462F1030",
    "fundName": "SPDR S&P 500 ETF Trust",
    "provider": "State Street",
    "productType": "ETF",
    "country": "US",
    "ortexFundId": 42,
    "fundCurrency": "USD",
    "listingCurrency": "USD",
}


def build(raw: dict[str, Any], *, strict: bool = False, metered: bool = True) -> OrtexResponse:
    with Ortex(api_key="k", requests_per_second=5) as client:
        return OrtexResponse(raw, client=client, metered=metered, strict=strict)


class TestEnvelope:
    def test_every_block_is_typed(self) -> None:
        raw = envelope(
            [{"date": "2026-01-02", "siShares": 1}],
            meta={
                "credits": {"used": 1.5, "remaining": 98.5},
                "restriction": {"fromDate": "2026-01-01", "toDate": "2026-01-15", "message": "Limited."},
            },
            request={"namespace": "NASDAQ", "identifier": "AAPL", "from_date": "2026-01-01"},
            resolved={
                "from_date": "2026-01-01",
                "to_date": "2026-01-15",
                "page": 1,
                "page_size": 100,
                "defaultedFields": ["page"],
            },
            instrument=INSTRUMENT,
            scope={"index": "US500", "date": "2026-01-15"},
        )
        raw["pagination"] = {"next": f"{BASE_URL}x/?page=2", "previous": None, "rowsThisPage": 1, "totalRows": 107}

        response = build(raw)

        assert response.raw is raw
        assert response.data == [{"date": "2026-01-02", "siShares": 1}]
        assert response.rows == [{"date": "2026-01-02", "siShares": 1}]
        assert len(response) == 1
        assert response.request == {"namespace": "NASDAQ", "identifier": "AAPL", "from_date": "2026-01-01"}
        assert response.resolved["defaultedFields"] == ["page"]
        assert response.scope == {"index": "US500", "date": "2026-01-15"}
        assert response.pagination == Pagination(
            next=f"{BASE_URL}x/?page=2", previous=None, rows_this_page=1, total_rows=107
        )
        assert response.pagination.has_next is True
        assert response.credits == Credits(used=1.5, remaining=98.5)
        assert response.meta.response_generated_at == datetime(2026, 11, 4, 12, tzinfo=UTC)
        assert response.meta.restriction == Restriction(
            from_date=date(2026, 1, 1), to_date=date(2026, 1, 15), message="Limited."
        )
        assert response.meta.empty_reason is None
        assert response.meta.availability is None
        assert response.meta.test_key_note is None
        assert response.meta.raw == raw["meta"]
        assert response.ignored == ()
        assert repr(response) == "OrtexResponse(rows=1, total_rows=107, has_next=True)"

    def test_absent_blocks_are_none_or_empty(self) -> None:
        response = build({"data": []})

        assert response.request == {}
        assert response.resolved == {}
        assert response.scope is None
        assert response.instrument is None
        assert response.pagination == Pagination(None, None, None, None)
        assert response.pagination.has_next is False
        assert response.credits is None
        assert response.meta.response_generated_at is None
        assert response.rows == []
        assert repr(response) == "OrtexResponse(rows=0, total_rows=None, has_next=False)"

    def test_uncharged_response_has_no_credits(self) -> None:
        response = build(envelope([{"a": 1}]))

        assert response.credits is None
        assert response.meta.credits is None

    def test_test_key_credits_are_none_not_zero(self) -> None:
        response = build(envelope([{"a": 1}], meta={"credits": {"used": None, "remaining": None}}))

        assert response.credits == Credits(used=None, remaining=None)

    def test_single_object_data_is_one_row(self) -> None:
        response = build(envelope({"name": "u", "constituentCount": 3}))

        assert response.data == {"name": "u", "constituentCount": 3}
        assert response.rows == [{"name": "u", "constituentCount": 3}]
        assert len(response) == 1

    def test_rows_are_built_once(self) -> None:
        response = build(envelope([{"a": 1}, {"a": 2}]))

        assert response.rows is response.rows

    def test_rows_skip_non_dict_entries_and_odd_data(self) -> None:
        assert build(envelope([{"a": 1}, "junk", 7])).rows == [{"a": 1}]
        assert build({"data": "text"}).rows == []
        assert build({"data": None}).rows == []

    def test_unparseable_dates_and_times_are_none(self) -> None:
        response = build(
            envelope(
                [],
                meta={
                    "responseGeneratedAt": "noon",
                    "availability": {"from_date": "soon", "to_date": 7},
                    "restriction": {"fromDate": None, "toDate": "2026-13-01"},
                },
            )
        )

        assert response.meta.response_generated_at is None
        assert response.meta.availability == Availability(None, None)
        assert response.meta.restriction == Restriction(None, None, None)
        assert r.parse_meta({"responseGeneratedAt": "2026-01-01T00:00:00"}).response_generated_at == datetime(
            2026, 1, 1, tzinfo=UTC
        )


class TestInstrument:
    def test_retail_block(self) -> None:
        instrument = r.parse_instrument(INSTRUMENT)

        assert instrument == Instrument(
            exchange_symbol="NASDAQ",
            ticker="AAPL",
            company_name="Apple Inc.",
            ortex_cid=1045749,
            ortex_sid=3020802,
            ortex_tid=6683219,
            isin="US0378331005",
            figi="BBG000B9Y5X2",
            mic="XNAS",
            operating_mic="XNAS",
        )
        assert isinstance(instrument, Instrument)
        assert instrument.exchange_country is None
        assert instrument.changes == ()
        assert instrument.raw is INSTRUMENT

    def test_extended_enterprise_block(self) -> None:
        instrument = r.parse_instrument(EXTENDED)

        assert isinstance(instrument, Instrument)
        assert instrument.exchange_country == "US"
        assert instrument.main_tid is True
        assert instrument.share_class_figi == "BBG001S5N8V8"
        assert instrument.tid_currency == "USD"
        assert instrument.changes == ({"field": "ticker", "from": "APPL", "to": "AAPL", "on": "2026-02-01"},)

    def test_hashable_whatever_it_carries(self) -> None:
        plain, extended = r.parse_instrument(INSTRUMENT), r.parse_instrument(EXTENDED)

        assert len({plain, extended, r.parse_instrument(dict(EXTENDED))}) == 2
        assert extended != r.parse_instrument({**EXTENDED, "changes": []})

    def test_fund_block(self) -> None:
        instrument = r.parse_instrument(FUND)

        assert instrument == FundInstrument(
            exchange_symbol="NYSEARCA",
            ticker="SPY",
            exchange="NYSE Arca",
            mic="ARCX",
            isin="US78462F1030",
            fund_name="SPDR S&P 500 ETF Trust",
            provider="State Street",
            product_type="ETF",
            country="US",
            ortex_fund_id=42,
            fund_currency="USD",
            listing_currency="USD",
        )
        assert instrument.raw is FUND

    @pytest.mark.parametrize("fund_id", [None, 0])
    def test_a_fund_is_told_by_the_key_not_by_its_value(self, fund_id: int | None) -> None:
        instrument = r.parse_instrument({**FUND, "ortexFundId": fund_id})

        assert isinstance(instrument, FundInstrument)
        assert instrument.ortex_fund_id == fund_id
        assert instrument.fund_name == "SPDR S&P 500 ETF Trust"

    def test_odd_values_are_none(self) -> None:
        instrument = r.parse_instrument({"ticker": "", "ortexTid": True, "mainTid": "yes", "changes": "none"})

        assert isinstance(instrument, Instrument)
        assert instrument.ticker is None
        assert instrument.ortex_tid is None
        assert instrument.main_tid is None
        assert instrument.changes == ()
        assert r.parse_instrument(["not", "a", "block"]) is None


IGNORED: list[Any] = [
    {"parameter": "split_adjusted", "reason": "notSupportedByEndpoint", "note": "Single basis."},
    {"parameter": "foo", "reason": "unknownParameter"},
    {"reason": "unknownParameter"},
    "junk",
]
IGNORED_PATTERN = (
    r"ignored 2 parameter\(s\).*split_adjusted \(notSupportedByEndpoint: Single basis\.\); foo \(unknownParameter\)"
)


class TestIgnored:
    def test_parsed(self) -> None:
        assert r.parse_ignored(IGNORED) == (
            IgnoredParameter("split_adjusted", "notSupportedByEndpoint", "Single basis."),
            IgnoredParameter("foo", "unknownParameter", None),
        )
        assert r.parse_ignored({"parameter": "x"}) == ()

    def test_warns_by_default(self) -> None:
        with pytest.warns(IgnoredParameterWarning, match=IGNORED_PATTERN) as record:
            response = build(envelope([{"a": 1}], ignored=IGNORED))

        assert len(record) == 1
        assert len(response.ignored) == 2

    def test_raises_when_strict(self) -> None:
        with pytest.raises(IgnoredParameterError, match="ignored 2 parameter") as info:
            build(envelope([{"a": 1}], ignored=IGNORED), strict=True)

        assert isinstance(info.value, OrtexError)
        assert info.value.status == 200
        assert [item.parameter for item in info.value.ignored] == ["split_adjusted", "foo"]

    def test_error_clones_with_its_parameters(self) -> None:
        error = IgnoredParameterError(
            "ignored", ignored=(IgnoredParameter("foo", "unknownParameter", None),), request_id="r"
        )

        clone = error._clone("again")

        assert type(clone) is IgnoredParameterError
        assert clone.message == "again"
        assert clone.ignored == error.ignored
        assert (clone.status, clone.request_id) == (200, "r")

    def test_silent_when_nothing_ignored(self) -> None:
        with warnings.catch_warnings():
            warnings.simplefilter("error")
            build(envelope([{"a": 1}]), strict=True)


class TestEmpty:
    def test_logs_reason_and_availability(self, caplog: pytest.LogCaptureFixture) -> None:
        raw = envelope(
            [],
            meta={
                "emptyReason": "requestedRangeOutsideAvailableData",
                "availability": {"from_date": "2026-03-01", "to_date": "2026-08-14"},
            },
        )

        with caplog.at_level(logging.INFO, logger="ortex"):
            response = build(raw)

        assert response.meta.empty_reason == "requestedRangeOutsideAvailableData"
        assert response.meta.availability == Availability(date(2026, 3, 1), date(2026, 8, 14))
        assert "empty result: requestedRangeOutsideAvailableData; available 2026-03-01 to 2026-08-14" in caplog.text

    def test_logs_without_a_reason(self, caplog: pytest.LogCaptureFixture) -> None:
        with caplog.at_level(logging.INFO, logger="ortex"):
            build(envelope([]))

        assert "empty result: no reason given; available None to None" in caplog.text

    def test_rows_present_do_not_log(self, caplog: pytest.LogCaptureFixture) -> None:
        with caplog.at_level(logging.INFO, logger="ortex"):
            build(envelope([{"a": 1}]))

        assert "empty result" not in caplog.text


class TestDataFrames:
    def test_df_is_lazy_and_cached(self) -> None:
        response = build(envelope([{"date": "2026-01-02", "siShares": 1}, {"date": "2026-01-03", "siShares": 2}]))

        assert response._df is None
        frame = response.df
        assert list(frame.columns) == ["date", "siShares"]
        assert frame["siShares"].tolist() == [1, 2]
        assert response.df is frame

    def test_empty_df(self) -> None:
        assert build(envelope([])).df.empty

    def test_single_object_df(self) -> None:
        frame = build(envelope({"name": "u"})).df

        assert frame.shape == (1, 1)
        assert frame["name"].tolist() == ["u"]


def page(number: int, total: int, *, rows: list[dict[str, Any]] | None = None) -> dict[str, Any]:
    body = envelope(
        rows if rows is not None else [{"page": number}], meta={"credits": {"used": 1, "remaining": 100 - number}}
    )
    body["pagination"] = {
        "next": f"{BASE_URL}x/?page={number + 1}" if number < total else None,
        "previous": f"{BASE_URL}x/?page={number - 1}" if number > 1 else None,
        "rowsThisPage": len(body["data"]),
        "totalRows": total,
    }
    return body


class TestPages:
    def test_three_page_walk(self, client: Ortex, whoami: respx.Route, api: respx.MockRouter) -> None:
        route = api.get("x/").mock(
            side_effect=lambda request: httpx.Response(200, json=page(int(request.url.params.get("page", 1)), 3))
        )

        first = client.fetch("GET", "x/")
        pages = list(first.pages())

        assert pages[0] is first
        assert [p.rows for p in pages] == [[{"page": 1}], [{"page": 2}], [{"page": 3}]]
        assert route.call_count == 3
        assert str(route.calls[1].request.url) == f"{BASE_URL}x/?page=2"
        assert client.credits_remaining == 97.0

    def test_a_walk_continues_from_the_page_asked_for(
        self, client: Ortex, whoami: respx.Route, api: respx.MockRouter
    ) -> None:
        route = api.get("x/").mock(
            side_effect=lambda request: httpx.Response(200, json=page(int(request.url.params.get("page", 1)), 5))
        )

        third = client.fetch("GET", "x/", params={"page": 3})

        assert third.rows == [{"page": 3}]
        assert [p.rows for p in third.pages()] == [[{"page": 3}], [{"page": 4}], [{"page": 5}]]
        assert list(third.iter_rows()) == [{"page": 3}, {"page": 4}, {"page": 5}]
        assert third.all()["page"].tolist() == [3, 4, 5]
        assert [call.request.url.params.get_list("page") for call in route.calls[:3]] == [["3"], ["4"], ["5"]]

    def test_no_page_is_sent_when_none_is_asked_for(
        self, client: Ortex, whoami: respx.Route, api: respx.MockRouter
    ) -> None:
        route = api.get("x/").mock(return_value=httpx.Response(200, json=page(1, 1)))

        client.fetch("GET", "x/", params={"page": None, "page_size": 10})

        assert str(route.calls.last.request.url) == f"{BASE_URL}x/?page_size=10"

    def test_each_page_carries_its_own_request_id(
        self, client: Ortex, whoami: respx.Route, api: respx.MockRouter
    ) -> None:
        def answer(request: httpx.Request) -> httpx.Response:
            number = int(request.url.params.get("page", 1))
            return httpx.Response(200, json=page(number, 2), headers={"Ortex-Request-Id": f"req-{number}"})

        api.get("x/").mock(side_effect=answer)

        first = client.fetch("GET", "x/")

        assert [p.request_id for p in first.pages()] == ["req-1", "req-2"]

    def test_request_id_is_none_without_the_header(
        self, client: Ortex, whoami: respx.Route, api: respx.MockRouter
    ) -> None:
        api.get("x/").mock(return_value=httpx.Response(200, json=page(1, 1)))

        assert client.fetch("GET", "x/").request_id is None

    def test_iter_rows_and_all(self, client: Ortex, whoami: respx.Route, api: respx.MockRouter) -> None:
        api.get("x/").mock(
            side_effect=lambda request: httpx.Response(200, json=page(int(request.url.params.get("page", 1)), 3))
        )

        first = client.fetch("GET", "x/")

        assert list(first.iter_rows()) == [{"page": 1}, {"page": 2}, {"page": 3}]
        assert first.all()["page"].tolist() == [1, 2, 3]

    def test_all_on_a_single_page_is_its_df(self, client: Ortex, whoami: respx.Route, api: respx.MockRouter) -> None:
        api.get("x/").mock(return_value=httpx.Response(200, json=page(1, 1)))

        first = client.fetch("GET", "x/")

        assert first.all() is first.df

    def test_all_infers_types_over_the_whole_result(
        self, client: Ortex, whoami: respx.Route, api: respx.MockRouter
    ) -> None:
        pages = {1: page(1, 2, rows=[{"volume": 1.5}, {"volume": 2.5}]), 2: page(2, 2, rows=[{"volume": None}])}
        api.get("x/").mock(
            side_effect=lambda request: httpx.Response(200, json=pages[int(request.url.params.get("page", 1))])
        )

        frame = client.fetch("GET", "x/").all()

        assert frame["volume"].dtype == "float64"
        assert len(frame) == 3

    def test_all_with_an_empty_last_page(self, client: Ortex, whoami: respx.Route, api: respx.MockRouter) -> None:
        api.get("x/").mock(
            side_effect=lambda request: httpx.Response(
                200,
                json=page(
                    int(request.url.params.get("page", 1)),
                    2,
                    rows=[] if request.url.params.get("page") == "2" else None,
                ),
            )
        )

        assert client.fetch("GET", "x/").all()["page"].tolist() == [1]

    def test_all_when_every_page_is_empty(self, client: Ortex, whoami: respx.Route, api: respx.MockRouter) -> None:
        api.get("x/").mock(
            side_effect=lambda request: httpx.Response(
                200, json=page(int(request.url.params.get("page", 1)), 2, rows=[])
            )
        )

        assert client.fetch("GET", "x/").all().empty

    def test_pages_keep_the_metered_flag(self, client: Ortex, whoami: respx.Route, api: respx.MockRouter) -> None:
        api.get("x/").mock(
            side_effect=lambda request: httpx.Response(200, json=page(int(request.url.params.get("page", 1)), 2))
        )
        first = client.fetch("GET", "x/", metered=False)

        assert [p._metered for p in first.pages()] == [False, False]

    def test_pagination_loop_on_the_test_key_says_why(
        self, client: Ortex, whoami: respx.Route, api: respx.MockRouter
    ) -> None:
        body = page(1, 3)
        body["pagination"]["next"] = f"{BASE_URL}x/?page=2"
        body["meta"]["testKeyNote"] = "TEST key active"
        api.get("x/").mock(return_value=httpx.Response(200, json=body))

        with pytest.raises(OrtexError, match=r"was already fetched \(TEST key active\)"):
            client.fetch("GET", "x/").all()

    def test_pagination_loop_is_an_error(self, client: Ortex, whoami: respx.Route, api: respx.MockRouter) -> None:
        body = page(1, 3)
        body["pagination"]["next"] = f"{BASE_URL}x/?page=2"
        api.get("x/").mock(return_value=httpx.Response(200, json=body))

        with pytest.raises(OrtexError, match="pagination loop"):
            list(client.fetch("GET", "x/").pages())

    @pytest.mark.parametrize("link", ["wss://evil.example/x?page=2", "https://evil.example/api/v11/x/?page=2", "x\x00"])
    def test_a_next_link_outside_the_base_is_an_error_and_is_not_followed(
        self, client: Ortex, whoami: respx.Route, api: respx.MockRouter, link: str
    ) -> None:
        body = page(1, 3)
        body["pagination"]["next"] = link
        route = api.get("x/").mock(return_value=httpx.Response(200, json=body))

        with pytest.raises(OrtexError, match="next link the client will not follow"):
            client.fetch("GET", "x/").all()

        assert route.call_count == 1
        assert all(call.request.url.host == "api.ortex.com" for call in api.calls)

    def test_walk_is_throttled(
        self, client: Ortex, whoami: respx.Route, api: respx.MockRouter, sleeps: list[float]
    ) -> None:
        api.get("x/").mock(
            side_effect=lambda request: httpx.Response(200, json=page(int(request.url.params.get("page", 1)), 6))
        )

        list(client.fetch("GET", "x/").pages())

        assert sleeps == [1.0]


class TestFetch:
    def test_fetch_wraps_request_and_honors_strict(self, whoami: respx.Route, api: respx.MockRouter) -> None:
        api.get("x/").mock(
            return_value=httpx.Response(
                200, json=envelope([{"a": 1}], ignored=[{"parameter": "foo", "reason": "unknownParameter"}])
            )
        )

        with Ortex(api_key="k", strict=True) as client, pytest.raises(IgnoredParameterError):
            client.fetch("GET", "x/")
        with Ortex(api_key="k") as client, pytest.warns(IgnoredParameterWarning):
            response = client.fetch("GET", "x/")
        assert response.rows == [{"a": 1}]

    def test_page_size_is_capped_to_the_key_maximum(
        self, client: Ortex, whoami: respx.Route, api: respx.MockRouter, caplog: pytest.LogCaptureFixture
    ) -> None:
        route = api.get("x/").mock(return_value=httpx.Response(200, json=envelope([])))

        with caplog.at_level(logging.WARNING, logger="ortex"):
            client.fetch("GET", "x/", params={"page_size": 5000, "page": 1})
            client.fetch("GET", "x/", params={"page_size": 500})
            client.fetch("GET", "x/", params={"page_size": "big"})
            client.fetch("GET", "x/")

        assert str(route.calls[0].request.url) == f"{BASE_URL}x/?page_size=500&page=1"
        assert str(route.calls[1].request.url) == f"{BASE_URL}x/?page_size=500"
        assert str(route.calls[2].request.url) == f"{BASE_URL}x/?page_size=big"
        assert str(route.calls[3].request.url) == f"{BASE_URL}x/"
        assert caplog.text.count("page_size 5000 exceeds the key's maximum of 500; sending 500") == 1

    def test_page_size_is_sent_as_given_with_a_page_after_the_first(
        self, client: Ortex, whoami: respx.Route, api: respx.MockRouter, caplog: pytest.LogCaptureFixture
    ) -> None:
        route = api.get("x/").mock(return_value=httpx.Response(200, json=envelope([])))
        refused = api.get("stock/NYSE/AMC/short/ctb/").mock(
            return_value=httpx.Response(
                400, json={"error": {"code": "invalidPageSize", "message": "page_size too large"}}
            )
        )

        with caplog.at_level(logging.WARNING, logger="ortex"):
            client.fetch("GET", "x/", params={"page": 3, "page_size": 5000})
            client.fetch("GET", "x/", params={"page": 2, "page_size": 400})
            with pytest.raises(ValidationError):
                client.stock("NYSE", "AMC").short.ctb(from_date="2026-01-01", page=3, page_size=5000)

        assert str(route.calls[0].request.url) == f"{BASE_URL}x/?page=3&page_size=5000"
        assert str(route.calls[1].request.url) == f"{BASE_URL}x/?page=2&page_size=400"
        assert dict(refused.calls[0].request.url.params) == {
            "from_date": "2026-01-01",
            "page": "3",
            "page_size": "5000",
        }
        assert "exceeds the key's maximum" not in caplog.text

    def test_the_warning_points_at_the_line_that_made_the_call(self, api: respx.MockRouter) -> None:
        ignored = [{"parameter": "foo", "reason": "unknownParameter"}]
        api.get("stock/NASDAQ/AAPL/short/short_interest/").mock(
            return_value=httpx.Response(200, json=envelope([{"a": 1}], ignored=ignored))
        )
        api.get("x/", params={"page": "2"}).mock(return_value=httpx.Response(200, json=envelope([], ignored=ignored)))
        api.get("x/").mock(
            return_value=httpx.Response(
                200, json=envelope([{"a": 1}], pagination={"next": f"{BASE_URL}x/?page=2", "previous": None})
            )
        )

        with Ortex(api_key="k", requests_per_second=5) as client, warnings.catch_warnings(record=True) as record:
            warnings.simplefilter("default")
            client.stock("NASDAQ", "AAPL").short.short_interest(from_date="2026-01-01")
            client.stock("NASDAQ", "AAPL").short.short_interest(from_date="2026-01-01")
            client.fetch("GET", "stock/NASDAQ/AAPL/short/short_interest/")
            client.fetch("GET", "x/").all()

        assert [warning.filename for warning in record] == [__file__] * 4
        assert len({warning.lineno for warning in record}) == 4

    def test_no_cap_without_whoami(self, api: respx.MockRouter) -> None:
        route = api.get("x/").mock(return_value=httpx.Response(200, json=envelope([])))

        with Ortex(api_key="k", requests_per_second=5) as client:
            client.fetch("GET", "x/", params={"page_size": 5000})

        assert str(route.calls[0].request.url) == f"{BASE_URL}x/?page_size=5000"
