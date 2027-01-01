"""One live request per domain: the unit tests prove the SDK matches the spec, these prove the spec matches the server.

Assertions are on shape, never on values. The instrument is fixed; the TEST key chooses the date
window, the page and the page size itself, so nothing here depends on what was asked for.
"""

from __future__ import annotations

from typing import Any

import pytest

from ortex import (
    AddOnRequiredError,
    IgnoredParameterError,
    IgnoredParameterWarning,
    Instrument,
    InstrumentNotFoundError,
    InsufficientSubscriptionError,
    Ortex,
    OrtexError,
    OrtexResponse,
    ValidationError,
)
from ortex._generated.manifest import OPERATIONS
from tests.generated.conftest import SpecOperation, receiver
from tools.generate import read_rows

FROM_DATE = "2026-06-01"
TO_DATE = "2026-06-30"
AMC_TID = 6777647
AMC_ISIN = "US00165C3025"
AMC_FIGI = "BBG000TDCWW0"

STOCK_DOMAINS: dict[str, tuple[str, dict[str, Any]]] = {
    "activist": ("stock_activist_filings_retrieve", {"from_date": FROM_DATE}),
    "altdata": ("stock_altdata_share_buybacks_retrieve", {"from_date": FROM_DATE}),
    "buybacks": ("stock_buybacks_executions_retrieve", {"from_date": FROM_DATE}),
    "corporate_actions": ("stock_corporate_actions_events_retrieve", {"from_date": FROM_DATE}),
    "dividends": ("stock_dividends_history_retrieve", {"from_date": FROM_DATE}),
    "estimates": ("stock_estimates_consensus_retrieve", {"from_date": FROM_DATE}),
    "etf": ("etf_holders_retrieve", {}),
    "events": ("stock_earnings_retrieve", {"from_date": FROM_DATE}),
    "fundamentals": ("stock_fundamentals_income_retrieve", {"period": "LASTY"}),
    "insiders": ("stock_insiders_transactions_retrieve", {"from_date": FROM_DATE}),
    "institutional": ("institutional_holders_retrieve", {}),
    "market_intelligence": ("stock_market_intelligence_content_retrieve", {"from_date": FROM_DATE}),
    "options": ("stock_options_pcr_ts_retrieve", {"from_date": FROM_DATE}),
    "peers": ("stock_peers_ranked_retrieve", {}),
    "reference": ("stock_reference_closing_prices_retrieve", {"from_date": FROM_DATE}),
    "scores": ("stock_scores_stock_scores_retrieve", {"from_date": FROM_DATE}),
    "short": ("stock_short_interest_retrieve", {"from_date": FROM_DATE}),
    "themes": ("stock_themes_company_retrieve", {}),
    "volatility": ("stock_volatility_historic_retrieve", {"from_date": FROM_DATE}),
    "volume": ("stock_volume_average_retrieve", {"from_date": FROM_DATE}),
}

OTHER_SHAPES: dict[str, tuple[str, dict[str, Any]]] = {
    "bulk": ("bulk_short_interest_retrieve", {"index": "US500"}),
    "market": ("market_macro_events_retrieve", {"from_date": FROM_DATE, "to_date": TO_DATE}),
    "reference": ("reference_exchanges_list_retrieve", {}),
    "universes": ("universes_list", {}),
    "enterprise.stock": ("enterprise_stock_short_interest_retrieve", {"from_date": FROM_DATE, "to_date": TO_DATE}),
    "enterprise.bulk": ("enterprise_bulk_short_interest_retrieve", {"region": "US"}),
    "enterprise.market": ("enterprise_market_macro_events_retrieve", {"from_date": FROM_DATE, "to_date": TO_DATE}),
    "enterprise.reference": ("enterprise_reference_exchanges_retrieve", {}),
}


def call(client: Ortex, spec: SpecOperation, arguments: dict[str, Any]) -> OrtexResponse:
    """Call the generated method for an operation, on AMC when it is a stock endpoint."""
    method_name = OPERATIONS[spec.operation_id][2]
    if "{namespace}" in spec.path:
        domain = spec.path.split("{identifier}/")[1].split("/")[0]
        selector = client.enterprise.stock if "/enterprise/" in spec.path else client.stock
        target = getattr(selector("NYSE", "AMC"), domain)
    else:
        target = receiver(client, spec, method_name)
    response = getattr(target, method_name)(**arguments)
    assert isinstance(response, OrtexResponse)
    return response


def undocumented_fields(response: OrtexResponse, spec: SpecOperation) -> set[str]:
    """Row fields the server sent that the spec's success schema does not list."""
    documented = set(read_rows(spec.document, spec.raw)[0])
    return set().union(*(set(row) for row in response.rows)) - documented


def assert_envelope(response: OrtexResponse, spec: SpecOperation) -> None:
    """The envelope is whole, self-consistent, and its rows carry only fields the spec documents."""
    assert response.meta.response_generated_at is not None
    assert response.ignored == ()
    assert response.pagination.rows_this_page == len(response.rows)
    assert all(isinstance(row, dict) for row in response.rows)
    if response.rows:
        undocumented = undocumented_fields(response, spec)
        assert not undocumented, (
            f"{spec.operation_id} returns fields the spec does not document: {sorted(undocumented)}"
        )
        assert len(response.df) == len(response.rows)
    else:
        assert response.meta.empty_reason, "an empty result must say why"


def test_every_retail_stock_domain_has_a_smoke_test() -> None:
    domains = {
        class_name.removeprefix("Stock")
        for module, class_name, _ in OPERATIONS.values()
        if module == "ortex._generated.retail.stock"
    }
    covered = {"".join(part.title() for part in domain.split("_")) for domain in STOCK_DOMAINS}
    assert covered == domains


@pytest.mark.smoke
class TestWhoami:
    def test_rate_limit_is_structured(self, client: Ortex) -> None:
        data = client.request("GET", "whoami/", metered=False)["data"]

        assert isinstance(data["rateLimit"], dict), "the string form is the fallback, the structured form is expected"
        assert isinstance(data["rateLimit"]["requests"], int)
        assert data["rateLimit"]["per"] in {"second", "minute", "hour", "day"}
        assert isinstance(data["maxPageSize"], int)
        assert {"tier", "creditsRemaining", "expiresAt", "enterprise", "regionRestriction"} <= set(data)

    def test_key_info_parses_it(self, client: Ortex) -> None:
        info = client.refresh_key_info()

        assert info.tier
        assert info.rate_limit.requests >= 1
        assert info.rate_limit.window > 0
        assert info.max_page_size is not None
        assert info.max_page_size >= 1


@pytest.mark.smoke
class TestStock:
    @pytest.mark.parametrize("domain", sorted(STOCK_DOMAINS))
    def test_domain(self, domain: str, client: Ortex, spec_operations: dict[str, SpecOperation]) -> None:
        operation_id, arguments = STOCK_DOMAINS[domain]
        spec = spec_operations[operation_id]

        try:
            response = call(client, spec, arguments)
        except AddOnRequiredError as error:
            refused = error
        else:
            assert_envelope(response, spec)
            assert isinstance(response.instrument, Instrument)
            assert response.instrument.ortex_tid == AMC_TID
            assert response.instrument.ticker == "AMC"
            assert response.request["namespace"] == "NYSE"
            assert response.request["identifier"] == "AMC"
            assert "defaultedFields" in response.resolved
            return
        assert refused.status == 403
        assert refused.request_id
        assert refused.required_add_on, "the refusal names the add-on in its context"
        pytest.skip(f"{domain}: the key's account lacks the {refused.required_add_on} add-on; the error is typed")

    def test_dividends_forecast_matches_the_spec(
        self, client: Ortex, spec_operations: dict[str, SpecOperation]
    ) -> None:
        spec = spec_operations["stock_dividends_forecast_retrieve"]

        response = client.stock("NASDAQ", "AAPL").dividends.forecast()

        assert response.rows, "AAPL has a dividend forecast; AMC does not"
        assert_envelope(response, spec)

    @pytest.mark.parametrize(
        "name",
        [("isin", AMC_ISIN), ("figi", AMC_FIGI), ("tid", AMC_TID), ("XNYS", "AMC"), ("US", "AMC")],
        ids=["isin", "figi", "tid", "mic", "country"],
    )
    def test_every_way_of_naming_the_listing_resolves_to_it(self, name: tuple[str, str | int], client: Ortex) -> None:
        response = client.stock(*name).short.ctb(from_date=FROM_DATE)

        assert isinstance(response.instrument, Instrument)
        assert response.instrument.ortex_tid == AMC_TID
        assert response.request["namespace"] == name[0]

    def test_following_the_next_link(self, client: Ortex) -> None:
        first = client.stock("NYSE", "AMC").short.short_interest(from_date=FROM_DATE)
        assert first.pagination.has_next, "108 rows at ten a page must have a next page"

        pages = first.pages()
        assert next(pages) is first
        second = next(pages)

        assert second.rows
        assert second.pagination.rows_this_page == len(second.rows)
        assert set(second.rows[0]) == set(first.rows[0])

    def test_walking_every_page_matches_what_the_key_allows(self, client: Ortex) -> None:
        first = client.stock("NYSE", "AMC").short.ctb(from_date=FROM_DATE)
        if first.meta.test_key_note is None:
            assert len(first.all()) == first.pagination.total_rows
            return

        if not first.pagination.has_next:
            pytest.skip("the key's window gave a single page, so there is no next link to repeat")
        with pytest.raises(OrtexError, match="pagination loop") as caught:
            first.all()
        assert first.meta.test_key_note in str(caught.value)


@pytest.mark.smoke
class TestIgnoredParameters:
    PARAMS = {"from_date": FROM_DATE, "from_dat": FROM_DATE}  # noqa: RUF012
    PATH = "stock/NYSE/AMC/short/short_interest/"

    def test_a_typo_raises_on_a_strict_client(self, client: Ortex) -> None:
        with pytest.raises(IgnoredParameterError) as caught:
            client.fetch("GET", self.PATH, params=self.PARAMS)

        assert [(i.parameter, i.reason) for i in caught.value.ignored] == [("from_dat", "unknownParameter")]

    def test_a_typo_warns_by_default(self, client: Ortex, monkeypatch: pytest.MonkeyPatch) -> None:
        monkeypatch.setattr(client, "strict", False)

        with pytest.warns(IgnoredParameterWarning, match=r"from_dat \(unknownParameter\)"):
            response = client.fetch("GET", self.PATH, params=self.PARAMS)

        assert response.rows, "the request is still answered, without the ignored parameter"


@pytest.mark.smoke
class TestErrors:
    def test_unknown_ticker(self, client: Ortex) -> None:
        with pytest.raises(InstrumentNotFoundError) as caught:
            client.stock("NYSE", "ZZZZQQ").short.ctb(from_date=FROM_DATE)

        assert caught.value.status == 404
        assert caught.value.code == "instrumentNotFound"
        assert caught.value.request_id

    def test_malformed_identifier(self, client: Ortex) -> None:
        with pytest.raises(ValidationError) as caught:
            client.stock.isin("NOTANISIN").short.ctb(from_date=FROM_DATE)

        assert caught.value.code == "invalidIdentifier"
        assert caught.value.details == [{"field": "identifier", "issue": "malformed"}]


@pytest.mark.smoke
class TestOtherShapes:
    """The TEST key reaches the retail stock, market and reference trees; a fuller key checks the rest."""

    @pytest.mark.parametrize("shape", sorted(OTHER_SHAPES))
    def test_shape_is_served_or_refused_by_entitlement(
        self, shape: str, client: Ortex, spec_operations: dict[str, SpecOperation]
    ) -> None:
        operation_id, arguments = OTHER_SHAPES[shape]
        spec = spec_operations[operation_id]

        try:
            response = call(client, spec, arguments)
        except InsufficientSubscriptionError as error:
            refused = error
        else:
            assert_envelope(response, spec)
            return
        assert refused.status == 403
        assert refused.request_id
        pytest.skip(f"{shape}: the key is not entitled; the path exists and the error is typed")
