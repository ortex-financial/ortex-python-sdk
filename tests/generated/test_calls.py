"""Every generated method sends the request its spec operation describes.

``test_method_passes_the_spec_request_to_fetch`` checks what each method hands to ``Ortex.fetch``;
``test_every_argument_reaches_the_wire_encoded`` checks the bytes that leave the client.
"""

from __future__ import annotations

import json
from datetime import date, datetime
from typing import Any

import httpx
import pytest
import respx

import ortex
from ortex import Ortex, OrtexResponse
from ortex._generated.manifest import OPERATIONS
from tests.core.conftest import BASE_URL, envelope
from tests.generated.conftest import SpecOperation, receiver

SENTINEL = object()


@pytest.fixture
def recorded(monkeypatch: pytest.MonkeyPatch) -> list[dict[str, Any]]:
    calls: list[dict[str, Any]] = []

    def fetch(self: Ortex, method: str, path: str, **kwargs: Any) -> Any:
        calls.append({"method": method, "path": path, **kwargs})
        return SENTINEL

    monkeypatch.setattr(Ortex, "fetch", fetch)
    return calls


@pytest.mark.parametrize("operation_id", sorted(OPERATIONS))
@pytest.mark.parametrize("all_parameters", [False, True], ids=["required", "every"])
def test_method_passes_the_spec_request_to_fetch(
    operation_id: str,
    all_parameters: bool,
    spec_operations: dict[str, SpecOperation],
    client: Ortex,
    recorded: list[dict[str, Any]],
) -> None:
    spec = spec_operations[operation_id]
    method_name = OPERATIONS[operation_id][2]
    target = receiver(client, spec, method_name)
    arguments = spec.sample_arguments(all_parameters=all_parameters)

    result = getattr(target, method_name)(**arguments)

    assert result is SENTINEL
    assert len(recorded) == 1
    call = recorded[0]
    assert call["method"] == spec.method
    assert call["path"] == spec.relative_path
    assert call["metered"] is spec.charged
    sent = {**(call.get("params") or {}), **(call.get("json") or {})}
    assert set(sent) <= spec.parameter_names
    assert {k for k, v in sent.items() if v is not None} == set(arguments)
    for name, value in arguments.items():
        expected = value.isoformat() if isinstance(value, date) else value
        assert sent[name] == expected


@pytest.mark.parametrize("operation_id", sorted(id for id, entry in ortex.OPERATIONS.items() if entry.paginated))
def test_a_page_below_1_is_refused_before_any_request(
    operation_id: str, spec_operations: dict[str, SpecOperation], client: Ortex, recorded: list[dict[str, Any]]
) -> None:
    spec = spec_operations[operation_id]
    method_name = OPERATIONS[operation_id][2]
    method = getattr(receiver(client, spec, method_name), method_name)
    arguments = spec.sample_arguments(all_parameters=False)

    for page in (0, -1):
        with pytest.raises(ValueError, match=f"page must be 1 or greater: {page}"):
            method(**{**arguments, "page": page})
    with pytest.raises(TypeError, match="page must be an integer, not bool"):
        method(**{**arguments, "page": True})
    assert recorded == []

    assert method(**{**arguments, "page": 1}) is SENTINEL
    assert recorded[0]["params"]["page"] == 1


def on_the_wire(value: object) -> str:
    """A query argument as the API should receive it."""
    if isinstance(value, bool):
        return "true" if value else "false"
    if isinstance(value, date | datetime):
        return value.isoformat()
    return str(value)


@pytest.mark.parametrize("operation_id", sorted(OPERATIONS))
def test_every_argument_reaches_the_wire_encoded(
    operation_id: str, spec_operations: dict[str, SpecOperation], client: Ortex, api: respx.MockRouter
) -> None:
    spec = spec_operations[operation_id]
    method_name = OPERATIONS[operation_id][2]
    route = api.route().mock(return_value=httpx.Response(200, json=envelope()))
    arguments = spec.sample_arguments(all_parameters=True)

    getattr(receiver(client, spec, method_name), method_name)(**arguments)

    request = route.calls.last.request
    properties, _ = spec.body
    body = json.loads(request.content) if request.content else {}
    query = {name: request.url.params.get_list(name) for name in request.url.params}
    assert request.method == spec.method
    assert request.url.path == httpx.URL(BASE_URL).path + spec.relative_path
    for name, value in arguments.items():
        if name in properties:
            assert body[name] == (value.isoformat() if isinstance(value, date) else value), name
        else:
            assert query[name] == [on_the_wire(value)], name
    assert set(query) | set(body) == set(arguments)


class TestEndToEnd:
    def test_stock_timeseries(self, client: Ortex, api: respx.MockRouter) -> None:
        route = api.get("stock/NASDAQ/AAPL/short/short_interest/").mock(
            return_value=httpx.Response(200, json=envelope([{"shortInterest": 1}]))
        )

        response = client.stock("NASDAQ", "AAPL").short.short_interest(from_date=date(2026, 1, 1), page_size=50)

        assert isinstance(response, OrtexResponse)
        assert response.rows == [{"shortInterest": 1}]
        assert (
            str(route.calls.last.request.url)
            == f"{BASE_URL}stock/NASDAQ/AAPL/short/short_interest/?from_date=2026-01-01&page_size=50"
        )

    def test_page_is_sent_when_given_and_omitted_when_not(self, client: Ortex, api: respx.MockRouter) -> None:
        route = api.get("stock/NASDAQ/AAPL/short/short_interest/").mock(
            return_value=httpx.Response(200, json=envelope([{"shortInterest": 1}]))
        )
        short = client.stock("NASDAQ", "AAPL").short

        short.short_interest(from_date="2026-01-01", page=3, page_size=50)
        short.short_interest(from_date="2026-01-01", page_size=50)

        assert [str(call.request.url.query, "ascii") for call in route.calls] == [
            "from_date=2026-01-01&page=3&page_size=50",
            "from_date=2026-01-01&page_size=50",
        ]

    def test_a_page_below_1_sends_nothing(self, client: Ortex, api: respx.MockRouter) -> None:
        route = api.get("stock/NASDAQ/AAPL/short/short_interest/").mock(
            return_value=httpx.Response(200, json=envelope([{"shortInterest": 1}]))
        )
        short = client.stock("NASDAQ", "AAPL").short

        with pytest.raises(ValueError, match="page must be 1 or greater: 0"):
            short.short_interest(from_date="2026-01-01", page=0)
        with pytest.raises(ValueError, match="page must be 1 or greater: 0"):
            client.method("stock_short_interest_retrieve", namespace="NASDAQ", identifier="AAPL")(
                from_date="2026-01-01", page=0
            )

        assert not api.calls
        assert not route.called

    def test_enterprise_requires_both_dates(self, client: Ortex) -> None:
        with pytest.raises(TypeError, match="to_date"):
            client.enterprise.stock.isin("US00165C1045").short.short_interest(from_date="2026-01-01")  # type: ignore[call-arg]

    def test_positional_parameters_are_refused(self, client: Ortex) -> None:
        with pytest.raises(TypeError):
            client.bulk.short.ctb("US500")  # type: ignore[call-arg]

    def test_write_endpoint_sends_json(self, client: Ortex, api: respx.MockRouter) -> None:
        route = api.post("universes/growth/constituents/").mock(
            return_value=httpx.Response(200, json=envelope({"added": 1}))
        )

        client.universes("growth").constituents.add(constituents=[{"ortex_tid": 1}], as_of=date(2026, 1, 2))

        assert route.calls.last.request.read() == b'{"constituents":[{"ortex_tid":1}],"as_of":"2026-01-02"}'

    def test_none_is_omitted_from_a_body(self, client: Ortex, api: respx.MockRouter) -> None:
        route = api.patch("universes/growth/").mock(return_value=httpx.Response(200, json=envelope({"name": "growth"})))

        client.universes("growth").rename()

        assert route.calls.last.request.read() == b"{}"

    def test_uncharged_endpoint_passes_the_breaker(self, client: Ortex, api: respx.MockRouter) -> None:
        from ortex import CreditsExhaustedError

        api.get("stock/NASDAQ/AAPL/short/ftd/").mock(return_value=httpx.Response(200, json=envelope([])))
        client._credits_exhausted = CreditsExhaustedError("spent", status=402, code="creditsExhausted")

        assert client.stock("NASDAQ", "AAPL").short.ftd(from_date="2026-01-01").rows == []
        with pytest.raises(CreditsExhaustedError):
            client.stock("NASDAQ", "AAPL").short.ctb(from_date="2026-01-01")

    def test_a_universe_name_cannot_add_a_query_or_a_fragment(self, client: Ortex, api: respx.MockRouter) -> None:
        route = api.route().mock(return_value=httpx.Response(200, json=envelope({"name": "a?b#c %"})))

        client.universes("a?b#c %").constituents.list()

        request = route.calls.last.request
        assert repr(client.universes("a?b#c %")) == "<Universe universes/a%3Fb%23c%20%25/>"
        assert request.url.raw_path == b"/api/v11/universes/a%3Fb%23c%20%25/constituents/"
        assert request.url.query == b""
        assert request.url.fragment == ""

    def test_reprs_and_item_validation(self, client: Ortex) -> None:
        assert repr(client.bulk.short) == "<BulkShort bulk/short/>"
        assert repr(client.enterprise.bulk) == "<Bulk enterprise/bulk/>"
        assert repr(client.universes("growth")) == "<Universe universes/growth/>"
        with pytest.raises(ValueError, match="universe_name must not contain '/'"):
            client.universes("a/b")
