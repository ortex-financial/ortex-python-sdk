from __future__ import annotations

import copy

import httpx
import pytest
import respx

import ortex
from ortex import Ortex, StockHandle, StockSelector
from ortex._core.instrument import SCHEMES
from ortex._generated.enterprise import Enterprise
from tests.core.conftest import BASE_URL, envelope


class TestPositionalForm:
    def test_venue_and_ticker(self, client: Ortex) -> None:
        handle = client.stock("NASDAQ", "AAPL")

        assert isinstance(handle, StockHandle)
        assert handle.namespace == "NASDAQ"
        assert handle.identifier == "AAPL"
        assert handle.enterprise is False
        assert handle.scheme is None
        assert handle.path == "stock/NASDAQ/AAPL/"

    @pytest.mark.parametrize("namespace", ["XNAS", "XNGS", "US", "nyse", "lse"])
    def test_venues_are_kept_as_given(self, client: Ortex, namespace: str) -> None:
        assert client.stock(namespace, "amc").path == f"stock/{namespace}/amc/"

    @pytest.mark.parametrize("keyword", sorted(SCHEMES))
    def test_scheme_keywords_are_lowercased(self, client: Ortex, keyword: str) -> None:
        handle = client.stock(keyword.upper(), "x")

        assert handle.namespace == keyword
        assert handle.scheme == keyword
        assert handle.path == f"stock/{keyword}/x/"

    def test_integer_identifier(self, client: Ortex) -> None:
        assert client.stock("tid", 6684014).path == "stock/tid/6684014/"

    def test_surrounding_whitespace_is_stripped(self, client: Ortex) -> None:
        assert client.stock(" NYSE ", " AMC\n").path == "stock/NYSE/AMC/"

    def test_segments_are_percent_encoded(self, client: Ortex) -> None:
        handle = client.stock("NYSE", "BRK B?x#y")

        assert handle.identifier == "BRK B?x#y"
        assert handle.path == "stock/NYSE/BRK%20B%3Fx%23y/"


class TestSchemeConstructors:
    @pytest.mark.parametrize(
        ("constructor", "value", "path"),
        [
            ("isin", "US00165C1045", "stock/isin/US00165C1045/"),
            ("figi", "BBG000B9XRY4", "stock/figi/BBG000B9XRY4/"),
            ("tid", 6684014, "stock/tid/6684014/"),
            ("tid", "6684014", "stock/tid/6684014/"),
            ("sid", 3020802, "stock/sid/3020802/"),
            ("cid", 1045749, "stock/cid/1045749/"),
        ],
    )
    def test_each_constructor(self, client: Ortex, constructor: str, value: str | int, path: str) -> None:
        handle = getattr(client.stock, constructor)(value)

        assert handle.namespace == constructor
        assert handle.scheme == constructor
        assert handle.identifier == str(value)
        assert handle.path == path

    def test_equals_the_positional_form(self, client: Ortex) -> None:
        assert client.stock.isin("US00165C1045") == client.stock("ISIN", "US00165C1045")


class TestValidation:
    @pytest.mark.parametrize("namespace", ["", "   "])
    def test_empty_namespace(self, client: Ortex, namespace: str) -> None:
        with pytest.raises(ValueError, match="namespace must not be empty"):
            client.stock(namespace, "AAPL")

    @pytest.mark.parametrize("identifier", ["", " "])
    def test_empty_identifier(self, client: Ortex, identifier: str) -> None:
        with pytest.raises(ValueError, match="identifier must not be empty"):
            client.stock("NASDAQ", identifier)

    def test_slash_in_namespace(self, client: Ortex) -> None:
        with pytest.raises(ValueError, match="namespace must not contain '/'"):
            client.stock("stock/NASDAQ", "AAPL")

    def test_slash_in_identifier(self, client: Ortex) -> None:
        with pytest.raises(ValueError, match="identifier must not contain '/': 'AAPL/short'"):
            client.stock("NASDAQ", "AAPL/short")

    @pytest.mark.parametrize("segment", [".", "..", "...", " .. "])
    def test_dot_segments(self, client: Ortex, segment: str) -> None:
        with pytest.raises(ValueError, match="namespace must not be a dot segment"):
            client.stock(segment, "AAPL")
        with pytest.raises(ValueError, match="identifier must not be a dot segment"):
            client.stock("NYSE", segment)

    def test_dots_inside_a_segment_are_fine(self, client: Ortex) -> None:
        assert client.stock("NYSE", "BRK.B").path == "stock/NYSE/BRK.B/"

    @pytest.mark.parametrize("namespace", [None, 1, b"NASDAQ", ["NASDAQ"]])
    def test_namespace_must_be_a_string(self, client: Ortex, namespace: object) -> None:
        with pytest.raises(TypeError, match="namespace must be a string"):
            client.stock(namespace, "AAPL")  # type: ignore[arg-type]

    @pytest.mark.parametrize("identifier", [None, 1.5, True, b"AAPL"])
    def test_identifier_must_be_a_string_or_an_integer(self, client: Ortex, identifier: object) -> None:
        with pytest.raises(TypeError, match="identifier must be a string or an integer"):
            client.stock("NASDAQ", identifier)  # type: ignore[arg-type]

    def test_scheme_constructors_validate_too(self, client: Ortex) -> None:
        with pytest.raises(ValueError, match="identifier must not be empty"):
            client.stock.isin("")


class TestHandle:
    def test_is_immutable(self, client: Ortex) -> None:
        handle = client.stock("NASDAQ", "AAPL")

        with pytest.raises(AttributeError):
            handle.identifier = "MSFT"
        with pytest.raises(AttributeError):
            handle.extra = 1

    def test_copies_are_the_same_handle(self, client: Ortex) -> None:
        handle = client.stock("NASDAQ", "AAPL")

        assert copy.copy(handle) is handle
        assert copy.deepcopy({"k": handle})["k"] is handle

    def test_equality_and_hashing(self, client: Ortex) -> None:
        a = client.stock("NASDAQ", "AAPL")

        assert a == client.stock("NASDAQ", "AAPL")
        assert a != client.stock("NYSE", "AAPL")
        assert a != client.enterprise.stock("NASDAQ", "AAPL")
        assert len({a, client.stock("NASDAQ", "AAPL"), client.stock("NYSE", "AAPL")}) == 2

    def test_handles_from_different_clients_differ(self, client: Ortex) -> None:
        with Ortex(api_key="other", requests_per_second=5) as other:
            assert client.stock("NASDAQ", "AAPL") != other.stock("NASDAQ", "AAPL")

    def test_repr_hides_the_client(self, client: Ortex) -> None:
        assert repr(client.stock("NASDAQ", "AAPL")) == "Stock('NASDAQ', 'AAPL')"
        assert repr(client.enterprise.stock.tid(1)) == "Stock('tid', '1', enterprise=True)"

    def test_carries_the_client(self, client: Ortex) -> None:
        assert client.stock("NASDAQ", "AAPL")._client is client


class TestEnterprise:
    def test_enterprise_tree(self, client: Ortex) -> None:
        assert isinstance(client.enterprise, Enterprise)
        assert isinstance(client.enterprise.stock, StockSelector)
        assert client.enterprise.stock.enterprise is True
        assert client.stock.enterprise is False

    def test_same_handle_type_bound_to_the_enterprise_tree(self, client: Ortex) -> None:
        handle = client.enterprise.stock("NYSE", "AMC")

        assert isinstance(handle, StockHandle)
        assert type(handle).__name__ == "Stock"
        assert type(handle).__module__ == "ortex._generated.enterprise.stock"
        assert handle.enterprise is True
        assert handle.path == "enterprise/stock/NYSE/AMC/"
        assert client.enterprise.stock.isin("US00165C1045").path == "enterprise/stock/isin/US00165C1045/"

    def test_reprs(self, client: Ortex) -> None:
        assert repr(client.stock) == "<StockSelector client.stock>"
        assert repr(client.enterprise.stock) == "<StockSelector client.enterprise.stock>"
        assert repr(client.enterprise) == "<Enterprise client.enterprise>"


class TestSubclassing:
    def test_selector_builds_its_handle_type(self, client: Ortex) -> None:
        class Stock(StockHandle):
            pass

        class Selector(StockSelector[Stock]):
            handle_type = Stock

        handle = Selector(client, enterprise=True).figi("BBG000B9XRY4")

        assert type(handle) is Stock
        assert handle.path == "enterprise/stock/figi/BBG000B9XRY4/"


class TestWithTheClient:
    def test_path_resolves_against_the_api(self, client: Ortex, api: respx.MockRouter, whoami: respx.Route) -> None:
        route = api.get("stock/isin/US00165C1045/short/short_interest/").mock(
            return_value=httpx.Response(200, json=envelope([{"shortInterest": 1}]))
        )
        handle = client.stock.isin("US00165C1045")

        response = client.fetch("GET", handle.path + "short/short_interest/", params={"from_date": "2026-01-01"})

        assert response.rows == [{"shortInterest": 1}]
        assert (
            str(route.calls.last.request.url)
            == f"{BASE_URL}stock/isin/US00165C1045/short/short_interest/?from_date=2026-01-01"
        )


def test_exports() -> None:
    assert "StockHandle" in ortex.__all__
    assert "StockSelector" in ortex.__all__
