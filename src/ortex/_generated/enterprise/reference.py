"""Generated from the vendored v11 specs by tools/generate.py. Do not edit; regenerate instead."""

from __future__ import annotations

from typing import TYPE_CHECKING

from ortex._core.resource import Resource

if TYPE_CHECKING:
    from ortex._core.client import Ortex
    from ortex._core.response import OrtexResponse


class Reference(Resource):
    """``/api/v11/enterprise/reference/``."""

    def __init__(self, client: Ortex) -> None:
        super().__init__(client, "enterprise/reference/")

    @property
    def altdata(self) -> ReferenceAltdata:
        """The ``altdata`` endpoints.

        ``/api/v11/enterprise/reference/altdata/``.
        """
        return ReferenceAltdata(self._client, self._path + "altdata/")

    @property
    def companies(self) -> ReferenceCompanies:
        """The ``companies`` endpoints.

        ``/api/v11/enterprise/reference/companies/``.
        """
        return ReferenceCompanies(self._client, self._path + "companies/")

    @property
    def dividends(self) -> ReferenceDividends:
        """The ``dividends`` endpoints.

        ``/api/v11/enterprise/reference/dividends/``.
        """
        return ReferenceDividends(self._client, self._path + "dividends/")

    @property
    def etf(self) -> ReferenceEtf:
        """The ``etf`` endpoints.

        ``/api/v11/enterprise/reference/etf/``.
        """
        return ReferenceEtf(self._client, self._path + "etf/")

    @property
    def exchanges(self) -> ReferenceExchanges:
        """The ``exchanges`` endpoints.

        ``/api/v11/enterprise/reference/exchanges/``.
        """
        return ReferenceExchanges(self._client, self._path + "exchanges/")

    @property
    def index_rebalance(self) -> ReferenceIndexRebalance:
        """The ``index_rebalance`` endpoints.

        ``/api/v11/enterprise/reference/index_rebalance/``.
        """
        return ReferenceIndexRebalance(self._client, self._path + "index_rebalance/")

    @property
    def indices(self) -> ReferenceIndices:
        """The ``indices`` endpoints.

        ``/api/v11/enterprise/reference/indices/``.
        """
        return ReferenceIndices(self._client, self._path + "indices/")

    @property
    def insiders(self) -> ReferenceInsiders:
        """The ``insiders`` endpoints.

        ``/api/v11/enterprise/reference/insiders/``.
        """
        return ReferenceInsiders(self._client, self._path + "insiders/")

    @property
    def listings(self) -> ReferenceListings:
        """The ``listings`` endpoints.

        ``/api/v11/enterprise/reference/listings/``.
        """
        return ReferenceListings(self._client, self._path + "listings/")

    @property
    def securities(self) -> ReferenceSecurities:
        """The ``securities`` endpoints.

        ``/api/v11/enterprise/reference/securities/``.
        """
        return ReferenceSecurities(self._client, self._path + "securities/")

    @property
    def themes(self) -> ReferenceThemes:
        """The ``themes`` endpoints.

        ``/api/v11/enterprise/reference/themes/``.
        """
        return ReferenceThemes(self._client, self._path + "themes/")


class ReferenceAltdata(Resource):
    """``/api/v11/enterprise/reference/altdata/``."""

    def catalog(
        self,
        *,
        theme: str | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """Alt Data catalog.

        Every alternative-data series ORTEX publishes, with its cadence, unit and how far ahead of the
        reported figure it typically arrives.

        Start here. The ``seriesSlug`` values this returns are what the observations and signals endpoints
        take as their ``series`` parameter.

        ``GET /api/v11/enterprise/reference/altdata/catalog/``. Not charged. Plans: enterprise.

        Args:
            theme: Restrict the catalog to one theme tag, e.g. `semiconductors`. Series are tagged by theme
                rather than by a GICS code, so a taxonomy revision does not silently change what a series
                covers.
            page: The page to fetch, counted from 1: a value below 1 raises ``ValueError``, and ``True`` or
                ``False`` ``TypeError``, before any request is sent. The API's default is the first page.
                ``pages()``, ``all()`` and ``iter_rows()`` on the response continue from the page fetched.
                Which rows a page holds depends on ``page_size``, so pass the same ``page_size`` with every
                ``page``: after a first page the client lowered, that is the lowered value. The TEST trial key
                always serves the first page.
            page_size: Rows per page. Above the key's maximum the API answers 400. When the walk starts at the
                first page the client lowers a larger value to that maximum, once it has read it from whoami;
                with a ``page`` after the first it sends the value as given, because lowering it would return
                different rows. The following pages are reached through the response, or one at a time with
                ``page``.

        Returns:
            An ``OrtexResponse`` whose rows carry ``attribution``, ``description``, ``frequency``,
            ``leadDays``, ``licenseName``, ``publisher``, ``rawAvailable``, ``seriesName``, ``seriesSlug``,
            ``signalsAvailable``, ``sourceName``, ``sourceSlug``, ``themes``, ``unit``, ``valueType``.
        """
        return self._call(
            "GET",
            "catalog/",
            params={
                "theme": theme,
                "page": page,
                "page_size": page_size,
            },
            metered=False,
        )


class ReferenceCompanies(Resource):
    """``/api/v11/enterprise/reference/companies/``."""

    def list(
        self,
        *,
        region: str | None = None,
        country: str | None = None,
        active: bool | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """Companies.

        Every company ORTEX covers, active and retired: one row per issuer, with its country and main listing.

        Only what ORTEX holds data for is listed: a listing is included when at least one enterprise dataset
        (prices, short interest, short score, short volume, free float, market cap, options, fails to deliver)
        carries data for it, a security when one of its listings is, a company when one of its securities is.
        Coverage is rebuilt daily. Active and retired entries are both listed; pass active=true or
        active=false to keep one. A listing is active while it trades: listed as active and priced by ORTEX
        within the last 90 days. A security or company is active while any of its listings is, in any country.
        The main-listing and primary-security flags prefer lines that still trade, so a company whose main
        line stopped trading moves to the line that did not.

        The three lists nest: companies/list (one row per ortexCid), securities/list (one per ortexSid) and
        listings/list (one per ortexTid, carrying all three ids). Every id pastes into a stock path:
        stock/cid/{ortexCid}/, stock/sid/{ortexSid}/, stock/tid/{ortexTid}/.

        region and country select by the country of the exchange a listing trades on; a security or company is
        included when it has a covered listing there. region defaults to US.

        Built to seed and refresh your security master: pull it with region=ALL, page through it (page_size up
        to 10,000; CSV is paged the same way, with Ortex-Total-Rows in the headers), and join every other
        endpoint on the ORTEX ids. Rows are ordered by their ORTEX id, so the pages are stable between calls.
        The response is uncharged (no credits).

        ``GET /api/v11/enterprise/reference/companies/list/``. Not charged. Plans: enterprise.

        Args:
            region: Which instruments to return: a region name, a two-character ISO-2 country code, or "ALL"
                for the whole covered universe. Defaults to "US". An unrecognized value returns 400
                invalidRegion.
            country: Limit the result to one country, as an ISO 3166-1 alpha-2 code (case-insensitive). Omit
                it for every country covered. A code that is not covered returns 400 invalidCountry, whose
                message lists the codes that are valid.
            active: Limit the list to entries that are currently active (`true`) or to those that have been
                delisted or retired (`false`). Omit it for both. Any other value returns 400 invalidActive.
            page: The page to fetch, counted from 1: a value below 1 raises ``ValueError``, and ``True`` or
                ``False`` ``TypeError``, before any request is sent. The API's default is the first page.
                ``pages()``, ``all()`` and ``iter_rows()`` on the response continue from the page fetched.
                Which rows a page holds depends on ``page_size``, so pass the same ``page_size`` with every
                ``page``: after a first page the client lowered, that is the lowered value. The TEST trial key
                always serves the first page.
            page_size: Rows per page. Above the key's maximum the API answers 400. When the walk starts at the
                first page the client lowers a larger value to that maximum, once it has read it from whoami;
                with a ``page`` after the first it sends the value as given, because lowering it would return
                different rows. The following pages are reached through the response, or one at a time with
                ``page``.

        Returns:
            An ``OrtexResponse`` whose rows carry ``active``, ``companyName``, ``country``, ``ortexCid``,
            ``primaryExchangeSymbol``, ``primaryTicker``.
        """
        return self._call(
            "GET",
            "list/",
            params={
                "region": region,
                "country": country,
                "active": active,
                "page": page,
                "page_size": page_size,
            },
            metered=False,
        )


class ReferenceDividends(Resource):
    """``/api/v11/enterprise/reference/dividends/``."""

    def index_points(
        self,
        *,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """Index dividend points.

        ORTEX index dividend points: the dividends the constituents of the main equity indices pay in a year,
        in index points, the unit the listed dividend futures trade in. One row per index and year: last year
        (closed), this year and next year.

        Each constituent's regular cash dividends with an ex-date in the period are counted at its index
        weight: a dividend D on a stock with weight w and price P adds w x L x D / P points, L being the index
        level, all on the date of the weights. Constituents and weights come from the index's tracker fund
        holdings, refreshed quarterly. Paid and declared dividends count at their amounts; the rest of the
        year is the ORTEX dividend forecast, with a range from its p10 to its p90.

        ``GET /api/v11/enterprise/reference/dividends/index_points/``. Not charged. Plans: enterprise.

        Args:
            page: The page to fetch, counted from 1: a value below 1 raises ``ValueError``, and ``True`` or
                ``False`` ``TypeError``, before any request is sent. The API's default is the first page.
                ``pages()``, ``all()`` and ``iter_rows()`` on the response continue from the page fetched.
                Which rows a page holds depends on ``page_size``, so pass the same ``page_size`` with every
                ``page``: after a first page the client lowered, that is the lowered value. The TEST trial key
                always serves the first page.
            page_size: Rows per page. Above the key's maximum the API answers 400. When the walk starts at the
                first page the client lowers a larger value to that maximum, once it has read it from whoami;
                with a ``page`` after the first it sends the value as given, because lowering it would return
                different rows. The following pages are reached through the response, or one at a time with
                ``page``.

        Returns:
            An ``OrtexResponse`` whose rows carry ``basis``, ``changePct``, ``constituents``, ``currency``,
            ``declaredPoints``, ``forecastPoints``, ``forecastWeightPct``, ``forecastsVisible``, ``index``,
            ``indexName``, ``level``, ``levelDate``, ``paidPoints``, ``periodEnd``, ``periodStart``,
            ``periodStatus``, ``pointsP10``, ``pointsP50``, ``pointsP90``, ``priorPoints``, ``weightsAsOf``,
            ``year``, ``yieldP10Pct``, ``yieldP90Pct``, ``yieldPct``.
        """
        return self._call(
            "GET",
            "index_points/",
            params={
                "page": page,
                "page_size": page_size,
            },
            metered=False,
        )

    def index_points_expiries(
        self,
        *,
        index_code: str | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """Index dividend points by expiry.

        ORTEX index dividend points by futures expiry: one row per index and monthly expiry, the index
        dividends expected in the window in index points, with a range for the amounts and the ex-dates.

        The windows are the next four monthly futures expiries of the Hang Seng Index (HSI), the Hang Seng
        China Enterprises Index (HSCEI) and the Hang Seng TECH Index (HSTECH). An HKEX index future expires on
        the business day before the last business day of its month; a window counts the dividends going ex
        after the expiry before, up to and including its own expiry.

        Paid and declared dividends count in full in the window of their ex-date. An ORTEX forecast dividend
        is spread over the business days around its forecast ex-date, from the forecast's own date band (the
        range that held 80% of the method's past ex-dates) and date confidence (the share it hit exactly), and
        counts in each window at the probability that it goes ex there. A dividend D on a stock with index
        weight w and price P adds w x L x D / P points, L being the index level, on the date of the weights
        (the index's tracker fund holdings, refreshed quarterly).

        ``GET /api/v11/enterprise/reference/dividends/index_points_expiries/``. Not charged. Plans:
        enterprise.

        Args:
            index_code: Comma-separated ORTEX index codes, matched case-insensitively: HSI, HSCEI or HSTECH.
                Omit it for every index served by expiry. Any other code is rejected with 400
                invalidSelection.
            page: The page to fetch, counted from 1: a value below 1 raises ``ValueError``, and ``True`` or
                ``False`` ``TypeError``, before any request is sent. The API's default is the first page.
                ``pages()``, ``all()`` and ``iter_rows()`` on the response continue from the page fetched.
                Which rows a page holds depends on ``page_size``, so pass the same ``page_size`` with every
                ``page``: after a first page the client lowered, that is the lowered value. The TEST trial key
                always serves the first page.
            page_size: Rows per page. Above the key's maximum the API answers 400. When the walk starts at the
                first page the client lowers a larger value to that maximum, once it has read it from whoami;
                with a ``page`` after the first it sends the value as given, because lowering it would return
                different rows. The following pages are reached through the response, or one at a time with
                ``page``.

        Returns:
            An ``OrtexResponse`` whose rows carry ``constituents``, ``contractMonth``, ``currency``,
            ``declaredPoints``, ``expiry``, ``forecastPoints``, ``forecastWeightPct``, ``forecastsVisible``,
            ``index``, ``indexName``, ``level``, ``levelDate``, ``paidPoints``, ``periodEnd``,
            ``periodStart``, ``periodStatus``, ``pointsP10``, ``pointsP50``, ``pointsP90``, ``timingPoints``,
            ``weightsAsOf``, ``yieldP10Pct``, ``yieldP90Pct``, ``yieldPct``.
        """
        return self._call(
            "GET",
            "index_points_expiries/",
            params={
                "index_code": index_code,
                "page": page,
                "page_size": page_size,
            },
            metered=False,
        )

    def index_points_expiry_constituents(
        self,
        *,
        index_code: str | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """Index dividend points by expiry: constituents.

        ORTEX index dividend points by futures expiry, per constituent: one row per index, monthly expiry and
        constituent with a dividend in the window, its dividend per share and what it adds in index points.

        The windows are the next four monthly futures expiries of the Hang Seng Index (HSI), the Hang Seng
        China Enterprises Index (HSCEI) and the Hang Seng TECH Index (HSTECH). An HKEX index future expires on
        the business day before the last business day of its month; a window counts the dividends going ex
        after the expiry before, up to and including its own expiry.

        Paid and declared dividends count in full in the window of their ex-date. An ORTEX forecast dividend
        is spread over the business days around its forecast ex-date, from the forecast's own date band (the
        range that held 80% of the method's past ex-dates) and date confidence (the share it hit exactly), and
        counts in each window at the probability that it goes ex there. A dividend D on a stock with index
        weight w and price P adds w x L x D / P points, L being the index level, on the date of the weights
        (the index's tracker fund holdings, refreshed quarterly).

        ``GET /api/v11/enterprise/reference/dividends/index_points_expiry_constituents/``. Not charged. Plans:
        enterprise.

        Args:
            index_code: Comma-separated ORTEX index codes, matched case-insensitively: HSI, HSCEI or HSTECH.
                Omit it for every index served by expiry. Any other code is rejected with 400
                invalidSelection.
            page: The page to fetch, counted from 1: a value below 1 raises ``ValueError``, and ``True`` or
                ``False`` ``TypeError``, before any request is sent. The API's default is the first page.
                ``pages()``, ``all()`` and ``iter_rows()`` on the response continue from the page fetched.
                Which rows a page holds depends on ``page_size``, so pass the same ``page_size`` with every
                ``page``: after a first page the client lowered, that is the lowered value. The TEST trial key
                always serves the first page.
            page_size: Rows per page. Above the key's maximum the API answers 400. When the walk starts at the
                first page the client lowers a larger value to that maximum, once it has read it from whoami;
                with a ``page`` after the first it sends the value as given, because lowering it would return
                different rows. The following pages are reached through the response, or one at a time with
                ``page``.

        Returns:
            An ``OrtexResponse`` whose rows carry ``companyName``, ``contractMonth``, ``dateConfidence``,
            ``declaredPoints``, ``dividendP10``, ``dividendP50``, ``dividendP90``, ``exBandDays``, ``exDate``,
            ``exDateProbability``, ``exchangeSymbol``, ``expectedDividend``, ``expiry``, ``forecastPoints``,
            ``forecastsVisible``, ``index``, ``ortexCid``, ``ortexSid``, ``ortexTid``, ``paidPoints``,
            ``pointsP10``, ``pointsP50``, ``pointsP90``, ``pointsPerDividendUnit``, ``priceCurrency``,
            ``status``, ``ticker``, ``weightPct``, ``yieldPct``.
        """
        return self._call(
            "GET",
            "index_points_expiry_constituents/",
            params={
                "index_code": index_code,
                "page": page,
                "page_size": page_size,
            },
            metered=False,
        )

    def scorecard(
        self,
        *,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """Dividend forecast scorecard.

        The ORTEX dividend forecast scorecard: how accurate our dividend forecasts have been, by region,
        payment frequency and horizon. It is the same table the ORTEX Dividends pages publish.

        Every figure is computed from frozen forecasts, each dated before the company declared, compared with
        what it then declared. Frozen forecasts are never revised, so a published forecast cannot be improved
        after the fact; replayed forecasts, rebuilt afterwards for the years before the forecast service, are
        counted too (see Published and replayed forecasts). A forecast is matched to the first regular
        declaration for the same listing whose ex-date is within 31 days of the forecast ex-date and which was
        announced after the forecast was made; an event with nothing declared 60 days after its expected
        declaration date counts as an omission. Special payments are not scored.

        ``GET /api/v11/enterprise/reference/dividends/scorecard/``. Not charged. Plans: enterprise.

        Args:
            page: The page to fetch, counted from 1: a value below 1 raises ``ValueError``, and ``True`` or
                ``False`` ``TypeError``, before any request is sent. The API's default is the first page.
                ``pages()``, ``all()`` and ``iter_rows()`` on the response continue from the page fetched.
                Which rows a page holds depends on ``page_size``, so pass the same ``page_size`` with every
                ``page``: after a first page the client lowered, that is the lowered value. The TEST trial key
                always serves the first page.
            page_size: Rows per page. Above the key's maximum the API answers 400. When the walk starts at the
                first page the client lowers a larger value to that maximum, once it has read it from whoami;
                with a ``page`` after the first it sends the value as given, because lowering it would return
                different rows. The following pages are reached through the response, or one at a time with
                ``page``.

        Returns:
            An ``OrtexResponse`` whose rows carry ``amountExactPct``, ``amountWithin5Pct``, ``brier``,
            ``cutPrecisionPct``, ``cutRecallPct``, ``events``, ``exExactPct``, ``exWithin3Pct``,
            ``frequency``, ``horizon``, ``region``, ``scoredSince``.
        """
        return self._call(
            "GET",
            "scorecard/",
            params={
                "page": page,
                "page_size": page_size,
            },
            metered=False,
        )


class ReferenceEtf(Resource):
    """``/api/v11/enterprise/reference/etf/``."""

    def funds(
        self,
        *,
        region: str | None = None,
        country: str | None = None,
        active: bool | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """ETF funds.

        The universe of exchange-traded products ORTEX sources directly from issuers and exchanges: one row
        per fund, or per share class of a fund, with its identifiers, issuer, listing, classification and
        lifecycle. This is the reference list the other ETF endpoints key on.

        Built for enterprise consumers: pull it weekly to refresh your fund master, join the daily and history
        endpoints on ortexFundId, and use updatedAt to diff against your last pull. The response is uncharged
        (no credits).

        A share class is not a fund. European issuers report assets at both levels, and summing both inflates
        every total, so a share class row carries shareClassOf naming its parent. When you aggregate, count
        share classes and skip rows that other rows point at.

        ``GET /api/v11/enterprise/reference/etf/funds/``. Not charged. Plans: enterprise.

        Args:
            region: Which instruments to return: a region name, a two-character ISO-2 country code, or "ALL"
                for the whole covered universe. Defaults to "US". An unrecognized value returns 400
                invalidRegion.
            country: Limit the result to one country, as an ISO 3166-1 alpha-2 code (case-insensitive). Omit
                it for every country covered. A code that is not covered returns 400 invalidCountry, whose
                message lists the codes that are valid.
            active: Limit the list to entries that are currently active (`true`) or to those that have been
                delisted or retired (`false`). Omit it for both. Any other value returns 400 invalidActive.
            page: The page to fetch, counted from 1: a value below 1 raises ``ValueError``, and ``True`` or
                ``False`` ``TypeError``, before any request is sent. The API's default is the first page.
                ``pages()``, ``all()`` and ``iter_rows()`` on the response continue from the page fetched.
                Which rows a page holds depends on ``page_size``, so pass the same ``page_size`` with every
                ``page``: after a first page the client lowered, that is the lowered value. The TEST trial key
                always serves the first page.
            page_size: Rows per page. Above the key's maximum the API answers 400. When the walk starts at the
                first page the client lowers a larger value to that maximum, once it has read it from whoami;
                with a ``page`` after the first it sends the value as given, because lowering it would return
                different rows. The following pages are reached through the response, or one at a time with
                ``page``.

        Returns:
            An ``OrtexResponse`` whose rows carry ``assetClass``, ``compositeFigi``, ``country``,
            ``dataSource``, ``delistedDate``, ``exchange``, ``exchangeSymbol``, ``figi``, ``fundCurrency``,
            ``geoBroad``, ``geoExposure``, ``holdsDerivatives``, ``inceptionDate``, ``isActive``,
            ``isActivelyManaged``, ``isInverse``, ``isLeveraged``, ``isSynthetic``, ``isin``,
            ``leverageFactor``, ``listingCurrency``, ``mic``, ``name``, ``ortexFundId``, ``productType``,
            ``provider``, ``sectorFocus``, ``shareClassFigi``, ``shareClassOf``, ``sizeFocus``, ``strategy``,
            ``ticker``, ``underlyingIndex``, ``updatedAt``.
        """
        return self._call(
            "GET",
            "funds/",
            params={
                "region": region,
                "country": country,
                "active": active,
                "page": page,
                "page_size": page_size,
            },
            metered=False,
        )


class ReferenceExchanges(Resource):
    """``/api/v11/enterprise/reference/exchanges/``."""

    def list(
        self,
        *,
        country: str | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """Exchanges.

        Every exchange ORTEX covers, with the symbol and MIC code you use to identify it in the rest of the
        API. Start here when you are building a request and need to know how to name a venue.

        Only exchanges with at least one active instrument are listed, so every entry is one you can actually
        query.

        ``GET /api/v11/enterprise/reference/exchanges/list/``. Not charged. Plans: enterprise.

        Args:
            country: Limit the result to one country, as an ISO 3166-1 alpha-2 code (case-insensitive). Omit
                it for every country covered. A code that is not covered returns 400 invalidCountry, whose
                message lists the codes that are valid.
            page: The page to fetch, counted from 1: a value below 1 raises ``ValueError``, and ``True`` or
                ``False`` ``TypeError``, before any request is sent. The API's default is the first page.
                ``pages()``, ``all()`` and ``iter_rows()`` on the response continue from the page fetched.
                Which rows a page holds depends on ``page_size``, so pass the same ``page_size`` with every
                ``page``: after a first page the client lowered, that is the lowered value. The TEST trial key
                always serves the first page.
            page_size: Rows per page. Above the key's maximum the API answers 400. When the walk starts at the
                first page the client lowers a larger value to that maximum, once it has read it from whoami;
                with a ``page`` after the first it sends the value as given, because lowering it would return
                different rows. The following pages are reached through the response, or one at a time with
                ``page``.

        Returns:
            An ``OrtexResponse`` whose rows carry ``countryCode``, ``exchangeName``, ``exchangeSymbol``,
            ``micCode``.
        """
        return self._call(
            "GET",
            "list/",
            params={
                "country": country,
                "page": page,
                "page_size": page_size,
            },
            metered=False,
        )


class ReferenceIndexRebalance(Resource):
    """``/api/v11/enterprise/reference/index_rebalance/``."""

    def indices(
        self,
        *,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """Index list.

        The indices ORTEX forecasts rebalances for. Each `index` is a value the Index Rebalance overview and
        detail endpoints accept in their `indices` parameter. An index is listed when ORTEX publishes model
        forecasts for it: it joins the list with its first model forecast.

        ``GET /api/v11/enterprise/reference/index_rebalance/indices/``. Not charged. Plans: enterprise.

        Args:
            page: The page to fetch, counted from 1: a value below 1 raises ``ValueError``, and ``True`` or
                ``False`` ``TypeError``, before any request is sent. The API's default is the first page.
                ``pages()``, ``all()`` and ``iter_rows()`` on the response continue from the page fetched.
                Which rows a page holds depends on ``page_size``, so pass the same ``page_size`` with every
                ``page``: after a first page the client lowered, that is the lowered value. The TEST trial key
                always serves the first page.
            page_size: Rows per page. Above the key's maximum the API answers 400. When the walk starts at the
                first page the client lowers a larger value to that maximum, once it has read it from whoami;
                with a ``page`` after the first it sends the value as given, because lowering it would return
                different rows. The following pages are reached through the response, or one at a time with
                ``page``.

        Returns:
            An ``OrtexResponse`` whose rows carry ``flagship``, ``index``, ``indexFamily``, ``indexName``,
            ``indexProvider``.
        """
        return self._call(
            "GET",
            "indices/",
            params={
                "page": page,
                "page_size": page_size,
            },
            metered=False,
        )


class ReferenceIndices(Resource):
    """``/api/v11/enterprise/reference/indices/``."""

    def list(
        self,
        *,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """Indices.

        Every market index you can use as a stock set on the bulk endpoints, with the identifier you pass as
        their index parameter. Start here when you want a whole index in one call and need to know how to name
        it.

        Only indices that resolve to a constituent list today are listed, so every entry is one you can
        actually query.

        ``GET /api/v11/enterprise/reference/indices/list/``. Not charged. Plans: enterprise.

        Args:
            page: The page to fetch, counted from 1: a value below 1 raises ``ValueError``, and ``True`` or
                ``False`` ``TypeError``, before any request is sent. The API's default is the first page.
                ``pages()``, ``all()`` and ``iter_rows()`` on the response continue from the page fetched.
                Which rows a page holds depends on ``page_size``, so pass the same ``page_size`` with every
                ``page``: after a first page the client lowered, that is the lowered value. The TEST trial key
                always serves the first page.
            page_size: Rows per page. Above the key's maximum the API answers 400. When the walk starts at the
                first page the client lowers a larger value to that maximum, once it has read it from whoami;
                with a ``page`` after the first it sends the value as given, because lowering it would return
                different rows. The following pages are reached through the response, or one at a time with
                ``page``.

        Returns:
            An ``OrtexResponse`` whose rows carry ``asOf``, ``constituentCount``, ``country``, ``identifier``,
            ``name``.
        """
        return self._call(
            "GET",
            "list/",
            params={
                "page": page,
                "page_size": page_size,
            },
            metered=False,
        )

    def membership_coverage(
        self,
        *,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """Index membership coverage.

        The indices ORTEX holds an announced, point-in-time membership history for, with the dates the history
        covers and whether your key is entitled to each.

        Start here: every identifier listed is one the membership, changes and spells endpoints accept.

        ``GET /api/v11/enterprise/reference/indices/membership_coverage/``. Not charged. Plans: enterprise.

        Args:
            page: The page to fetch, counted from 1: a value below 1 raises ``ValueError``, and ``True`` or
                ``False`` ``TypeError``, before any request is sent. The API's default is the first page.
                ``pages()``, ``all()`` and ``iter_rows()`` on the response continue from the page fetched.
                Which rows a page holds depends on ``page_size``, so pass the same ``page_size`` with every
                ``page``: after a first page the client lowered, that is the lowered value. The TEST trial key
                always serves the first page.
            page_size: Rows per page. Above the key's maximum the API answers 400. When the walk starts at the
                first page the client lowers a larger value to that maximum, once it has read it from whoami;
                with a ``page`` after the first it sends the value as given, because lowering it would return
                different rows. The following pages are reached through the response, or one at a time with
                ``page``.

        Returns:
            An ``OrtexResponse`` whose rows carry ``country``, ``entitled``, ``eventCount``, ``historyFrom``,
            ``identifier``, ``lastEventDate``, ``launchDate``, ``linkedShare``, ``memberCount``, ``name``,
            ``published``.
        """
        return self._call(
            "GET",
            "membership_coverage/",
            params={
                "page": page,
                "page_size": page_size,
            },
            metered=False,
        )


class ReferenceInsiders(Resource):
    """``/api/v11/enterprise/reference/insiders/``."""

    def coverage(
        self,
        *,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """Insider coverage.

        What each official insider source publishes and how much of it ORTEX holds - the same profile as the
        retail coverage endpoint, to read before comparing two markets in the global insider transactions and
        holdings feeds.

        One row per source. The shares are measured on the last twelve months of rows. The 2iQ history appears
        as one source per market (2iq_<country>). The response is uncharged (no credits).

        ``GET /api/v11/enterprise/reference/insiders/coverage/``. Not charged. Plans: enterprise.

        Args:
            page: The page to fetch, counted from 1: a value below 1 raises ``ValueError``, and ``True`` or
                ``False`` ``TypeError``, before any request is sent. The API's default is the first page.
                ``pages()``, ``all()`` and ``iter_rows()`` on the response continue from the page fetched.
                Which rows a page holds depends on ``page_size``, so pass the same ``page_size`` with every
                ``page``: after a first page the client lowered, that is the lowered value. The TEST trial key
                always serves the first page.
            page_size: Rows per page. Above the key's maximum the API answers 400. When the walk starts at the
                first page the client lowers a larger value to that maximum, once it has read it from whoami;
                with a ``page`` after the first it sends the value as given, because lowering it would return
                different rows. The following pages are reached through the response, or one at a time with
                ``page``.

        Returns:
            An ``OrtexResponse`` whose rows carry ``blockedOn``, ``cadence``, ``country``, ``datedShare``,
            ``firstDate``, ``fullEvidenceShare``, ``holdingsLastDate``, ``holdingsTotal``, ``lastDate``,
            ``mappedShare``, ``name``, ``namedShare``, ``pricedShare``, ``provenance``, ``publisher``,
            ``publisherUrl``, ``rollingWindow``, ``rowsLastYear``, ``rowsTotal``, ``servedRaw``,
            ``sizedShare``, ``sourceCode``.
        """
        return self._call(
            "GET",
            "coverage/",
            params={
                "page": page,
                "page_size": page_size,
            },
            metered=False,
        )


class ReferenceListings(Resource):
    """``/api/v11/enterprise/reference/listings/``."""

    def list(
        self,
        *,
        region: str | None = None,
        country: str | None = None,
        active: bool | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """Listings.

        Every listing ORTEX covers, active and retired, with its ORTEX ids, ticker, exchange and market
        identifiers. This is the reference table for mapping ORTEX to your own instruments.

        Only what ORTEX holds data for is listed: a listing is included when at least one enterprise dataset
        (prices, short interest, short score, short volume, free float, market cap, options, fails to deliver)
        carries data for it, a security when one of its listings is, a company when one of its securities is.
        Coverage is rebuilt daily. Active and retired entries are both listed; pass active=true or
        active=false to keep one. A listing is active while it trades: listed as active and priced by ORTEX
        within the last 90 days. A security or company is active while any of its listings is, in any country.
        The main-listing and primary-security flags prefer lines that still trade, so a company whose main
        line stopped trading moves to the line that did not.

        The three lists nest: companies/list (one row per ortexCid), securities/list (one per ortexSid) and
        listings/list (one per ortexTid, carrying all three ids). Every id pastes into a stock path:
        stock/cid/{ortexCid}/, stock/sid/{ortexSid}/, stock/tid/{ortexTid}/.

        region and country select by the country of the exchange a listing trades on; a security or company is
        included when it has a covered listing there. region defaults to US.

        Built to seed and refresh your security master: pull it with region=ALL, page through it (page_size up
        to 10,000; CSV is paged the same way, with Ortex-Total-Rows in the headers), and join every other
        endpoint on the ORTEX ids. Rows are ordered by their ORTEX id, so the pages are stable between calls.
        The response is uncharged (no credits).

        ``GET /api/v11/enterprise/reference/listings/list/``. Not charged. Plans: enterprise.

        Args:
            region: Which instruments to return: a region name, a two-character ISO-2 country code, or "ALL"
                for the whole covered universe. Defaults to "US". An unrecognized value returns 400
                invalidRegion.
            country: Limit the result to one country, as an ISO 3166-1 alpha-2 code (case-insensitive). Omit
                it for every country covered. A code that is not covered returns 400 invalidCountry, whose
                message lists the codes that are valid.
            active: Limit the list to entries that are currently active (`true`) or to those that have been
                delisted or retired (`false`). Omit it for both. Any other value returns 400 invalidActive.
            page: The page to fetch, counted from 1: a value below 1 raises ``ValueError``, and ``True`` or
                ``False`` ``TypeError``, before any request is sent. The API's default is the first page.
                ``pages()``, ``all()`` and ``iter_rows()`` on the response continue from the page fetched.
                Which rows a page holds depends on ``page_size``, so pass the same ``page_size`` with every
                ``page``: after a first page the client lowered, that is the lowered value. The TEST trial key
                always serves the first page.
            page_size: Rows per page. Above the key's maximum the API answers 400. When the walk starts at the
                first page the client lowers a larger value to that maximum, once it has read it from whoami;
                with a ``page`` after the first it sends the value as given, because lowering it would return
                different rows. The following pages are reached through the response, or one at a time with
                ``page``.

        Returns:
            An ``OrtexResponse`` whose rows carry ``active``, ``companyName``, ``compositeFigi``, ``country``,
            ``currency``, ``exchangeName``, ``exchangeSymbol``, ``figi``, ``firstPriceDate``,
            ``isPrimaryListing``, ``isin``, ``lastPriceDate``, ``mic``, ``operatingMic``, ``ortexCid``,
            ``ortexSid``, ``ortexTid``, ``securityName``, ``securityType``, ``shareClassFigi``, ``ticker``.
        """
        return self._call(
            "GET",
            "list/",
            params={
                "region": region,
                "country": country,
                "active": active,
                "page": page,
                "page_size": page_size,
            },
            metered=False,
        )


class ReferenceSecurities(Resource):
    """``/api/v11/enterprise/reference/securities/``."""

    def list(
        self,
        *,
        region: str | None = None,
        country: str | None = None,
        active: bool | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """Securities.

        Every security ORTEX covers, active and retired: one row per instrument across all its listings, with
        its ISIN, share-class FIGI and main listing.

        Only what ORTEX holds data for is listed: a listing is included when at least one enterprise dataset
        (prices, short interest, short score, short volume, free float, market cap, options, fails to deliver)
        carries data for it, a security when one of its listings is, a company when one of its securities is.
        Coverage is rebuilt daily. Active and retired entries are both listed; pass active=true or
        active=false to keep one. A listing is active while it trades: listed as active and priced by ORTEX
        within the last 90 days. A security or company is active while any of its listings is, in any country.
        The main-listing and primary-security flags prefer lines that still trade, so a company whose main
        line stopped trading moves to the line that did not.

        The three lists nest: companies/list (one row per ortexCid), securities/list (one per ortexSid) and
        listings/list (one per ortexTid, carrying all three ids). Every id pastes into a stock path:
        stock/cid/{ortexCid}/, stock/sid/{ortexSid}/, stock/tid/{ortexTid}/.

        region and country select by the country of the exchange a listing trades on; a security or company is
        included when it has a covered listing there. region defaults to US.

        Built to seed and refresh your security master: pull it with region=ALL, page through it (page_size up
        to 10,000; CSV is paged the same way, with Ortex-Total-Rows in the headers), and join every other
        endpoint on the ORTEX ids. Rows are ordered by their ORTEX id, so the pages are stable between calls.
        The response is uncharged (no credits).

        ``GET /api/v11/enterprise/reference/securities/list/``. Not charged. Plans: enterprise.

        Args:
            region: Which instruments to return: a region name, a two-character ISO-2 country code, or "ALL"
                for the whole covered universe. Defaults to "US". An unrecognized value returns 400
                invalidRegion.
            country: Limit the result to one country, as an ISO 3166-1 alpha-2 code (case-insensitive). Omit
                it for every country covered. A code that is not covered returns 400 invalidCountry, whose
                message lists the codes that are valid.
            active: Limit the list to entries that are currently active (`true`) or to those that have been
                delisted or retired (`false`). Omit it for both. Any other value returns 400 invalidActive.
            page: The page to fetch, counted from 1: a value below 1 raises ``ValueError``, and ``True`` or
                ``False`` ``TypeError``, before any request is sent. The API's default is the first page.
                ``pages()``, ``all()`` and ``iter_rows()`` on the response continue from the page fetched.
                Which rows a page holds depends on ``page_size``, so pass the same ``page_size`` with every
                ``page``: after a first page the client lowered, that is the lowered value. The TEST trial key
                always serves the first page.
            page_size: Rows per page. Above the key's maximum the API answers 400. When the walk starts at the
                first page the client lowers a larger value to that maximum, once it has read it from whoami;
                with a ``page`` after the first it sends the value as given, because lowering it would return
                different rows. The following pages are reached through the response, or one at a time with
                ``page``.

        Returns:
            An ``OrtexResponse`` whose rows carry ``active``, ``companyName``, ``isPrimarySecurity``,
            ``isin``, ``ortexCid``, ``ortexSid``, ``primaryCountry``, ``primaryExchangeSymbol``,
            ``primaryTicker``, ``securityName``, ``securityType``, ``shareClassFigi``.
        """
        return self._call(
            "GET",
            "list/",
            params={
                "region": region,
                "country": country,
                "active": active,
                "page": page,
                "page_size": page_size,
            },
            metered=False,
        )


class ReferenceThemes(Resource):
    """``/api/v11/enterprise/reference/themes/``."""

    def catalog(
        self,
        *,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """Themes.

        Every business theme in the ORTEX taxonomy: the vocabulary behind the company themes endpoint and the
        Peers endpoint's source=market set. Use it to learn what a theme name means, how many companies carry
        it, and how large the peer universes built from it are.

        Themes are curated by ORTEX from the business segments companies report. They cut across GICS: a
        company with cloud, ai and data_center segments is compared with peers in all three, whatever its
        industry code.

        ``GET /api/v11/enterprise/reference/themes/catalog/``. Not charged. Plans: enterprise.

        Args:
            page: The page to fetch, counted from 1: a value below 1 raises ``ValueError``, and ``True`` or
                ``False`` ``TypeError``, before any request is sent. The API's default is the first page.
                ``pages()``, ``all()`` and ``iter_rows()`` on the response continue from the page fetched.
                Which rows a page holds depends on ``page_size``, so pass the same ``page_size`` with every
                ``page``: after a first page the client lowered, that is the lowered value. The TEST trial key
                always serves the first page.
            page_size: Rows per page. Above the key's maximum the API answers 400. When the walk starts at the
                first page the client lowers a larger value to that maximum, once it has read it from whoami;
                with a ``page`` after the first it sends the value as given, because lowering it would return
                different rows. The following pages are reached through the response, or one at a time with
                ``page``.

        Returns:
            An ``OrtexResponse`` whose rows carry ``companyCount``, ``description``, ``membersLarge``,
            ``membersMega``, ``membersMid``, ``membersTotal``, ``superCluster``, ``theme``.
        """
        return self._call(
            "GET",
            "catalog/",
            params={
                "page": page,
                "page_size": page_size,
            },
            metered=False,
        )
