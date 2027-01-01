"""Generated from the vendored v11 specs by tools/generate.py. Do not edit; regenerate instead."""

from __future__ import annotations

from typing import TYPE_CHECKING, Literal

from ortex._core.params import DateLike, DateTimeLike, date_param, datetime_param
from ortex._core.resource import Resource

if TYPE_CHECKING:
    from ortex._core.client import Ortex
    from ortex._core.response import OrtexResponse


class Bulk(Resource):
    """``/api/v11/bulk/``."""

    def __init__(self, client: Ortex) -> None:
        super().__init__(client, "bulk/")

    @property
    def activist(self) -> BulkActivist:
        """The ``activist`` endpoints.

        ``/api/v11/bulk/activist/``.
        """
        return BulkActivist(self._client, self._path + "activist/")

    @property
    def estimates(self) -> BulkEstimates:
        """The ``estimates`` endpoints.

        ``/api/v11/bulk/estimates/``.
        """
        return BulkEstimates(self._client, self._path + "estimates/")

    @property
    def etf(self) -> BulkEtf:
        """The ``etf`` endpoints.

        ``/api/v11/bulk/etf/``.
        """
        return BulkEtf(self._client, self._path + "etf/")

    @property
    def events(self) -> BulkEvents:
        """The ``events`` endpoints.

        ``/api/v11/bulk/events/``.
        """
        return BulkEvents(self._client, self._path + "events/")

    @property
    def insiders(self) -> BulkInsiders:
        """The ``insiders`` endpoints.

        ``/api/v11/bulk/insiders/``.
        """
        return BulkInsiders(self._client, self._path + "insiders/")

    @property
    def market_intelligence(self) -> BulkMarketIntelligence:
        """The ``market_intelligence`` endpoints.

        ``/api/v11/bulk/market_intelligence/``.
        """
        return BulkMarketIntelligence(self._client, self._path + "market_intelligence/")

    @property
    def options(self) -> BulkOptions:
        """The ``options`` endpoints.

        ``/api/v11/bulk/options/``.
        """
        return BulkOptions(self._client, self._path + "options/")

    @property
    def reference(self) -> BulkReference:
        """The ``reference`` endpoints.

        ``/api/v11/bulk/reference/``.
        """
        return BulkReference(self._client, self._path + "reference/")

    @property
    def scores(self) -> BulkScores:
        """The ``scores`` endpoints.

        ``/api/v11/bulk/scores/``.
        """
        return BulkScores(self._client, self._path + "scores/")

    @property
    def short(self) -> BulkShort:
        """The ``short`` endpoints.

        ``/api/v11/bulk/short/``.
        """
        return BulkShort(self._client, self._path + "short/")

    @property
    def volatility(self) -> BulkVolatility:
        """The ``volatility`` endpoints.

        ``/api/v11/bulk/volatility/``.
        """
        return BulkVolatility(self._client, self._path + "volatility/")

    @property
    def volume(self) -> BulkVolume:
        """The ``volume`` endpoints.

        ``/api/v11/bulk/volume/``.
        """
        return BulkVolume(self._client, self._path + "volume/")


class BulkActivist(Resource):
    """``/api/v11/bulk/activist/``."""

    def filer_history(
        self,
        *,
        filer_cik: str | None = None,
        filer_name: str | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """Activist Filer History.

        The full 13D/G filing history of one reporting person, newest first, across every company they have
        filed on.

        Address the filer by their SEC CIK (exact - as returned by the activist filings feed) or by name, in
        which case the most active filer whose name contains the query is selected.

        ``GET /api/v11/bulk/activist/filer_history/``. Charged per page. Plans: trader, quant, developer.

        Args:
            filer_cik: The filer's SEC CIK, as returned by the activist filings feed. Takes precedence over
                filer_name.
            filer_name: Filer name (case-insensitive substring; the most active matching filer is chosen).
                Provide either filer_cik or filer_name.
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
            An ``OrtexResponse`` whose rows carry ``company``, ``eventDate``, ``exchangeSymbol``,
            ``filedDate``, ``filerCik``, ``filerImageUrl``, ``filerName``, ``filingType``, ``ortexCid``,
            ``ortexSid``, ``ortexTid``, ``percentChange``, ``percentOfClass``, ``secUrl``, ``sharesOwned``,
            ``ticker``.
        """
        return self._call(
            "GET",
            "filer_history/",
            params={
                "filer_cik": filer_cik,
                "filer_name": filer_name,
                "page": page,
                "page_size": page_size,
            },
        )

    def filings(
        self,
        *,
        from_date: DateLike | None = None,
        to_date: DateLike | None = None,
        filing_type: str | None = None,
        filer_name: str | None = None,
        filer_kind: str | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """Activist Filings.

        Live SEC Schedule 13D and 13G ownership filings - activist stakes, 5% owners, amendments and exits -
        read directly from EDGAR by ORTEX, typically within minutes of the filing hitting the SEC.

        Each row carries the subject company, the reporting filer with an ORTEX-hosted image URL, the percent
        of class held and its change versus the filer's prior filing, and a link to the filing on sec.gov.

        ``GET /api/v11/bulk/activist/filings/``. Charged per page. Plans: trader, quant, developer.

        Args:
            from_date: Inclusive earliest filed date. Format: YYYY-MM-DD. Defaults to one year before to_date.
            to_date: Inclusive latest filed date (defaults to today). Format: YYYY-MM-DD. The window may span
                at most one year.
            filing_type: Schedule type. Amendments carry the /A suffix. A 13G-to-13D conversion is 13G>13D;
                rows show it as 13G→13D, and either spelling is accepted. Case-insensitive, and a leading
                "Schedule " is accepted (Schedule 13D matches 13D).
            filer_name: Filer name (case-insensitive substring match).
            filer_kind: 'Active' excludes the passive index-fund mega-managers; 'Passive giant' returns only
                them.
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
            An ``OrtexResponse`` whose rows carry ``company``, ``eventDate``, ``exchangeSymbol``,
            ``filedDate``, ``filerCik``, ``filerImageUrl``, ``filerKind``, ``filerName``, ``filingType``,
            ``ortexCid``, ``ortexSid``, ``ortexTid``, ``percentChange``, ``percentOfClass``, ``secUrl``,
            ``sharesOwned``, ``ticker``.
        """
        return self._call(
            "GET",
            "filings/",
            params={
                "from_date": date_param(from_date),
                "to_date": date_param(to_date),
                "filing_type": filing_type,
                "filer_name": filer_name,
                "filer_kind": filer_kind,
                "page": page,
                "page_size": page_size,
            },
        )


class BulkEstimates(Resource):
    """``/api/v11/bulk/estimates/``."""

    def analyst_actions(
        self,
        *,
        from_date: DateLike | None = None,
        to_date: DateLike | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """Analyst Actions.

        Individual analyst actions published by contributing brokers on US-listed stocks: upgrades,
        downgrades, initiations of coverage, reiterations and price-target changes, from the ORTEX analyst
        archive (history from February 2012).

        Each row is one action: when it was reported, the broker and analyst, the action, the rating before
        and after it (in the broker's own wording and as a buy / hold / sell bucket), and the price target
        before and after it with its currency.

        ``GET /api/v11/bulk/estimates/analyst_actions/``. Charged per page. Plans: trader, quant, developer.

        Args:
            from_date: Inclusive earliest report date. Format: YYYY-MM-DD. Defaults to seven days before
                to_date.
            to_date: Inclusive latest report date (defaults to today). Format: YYYY-MM-DD. The window may span
                at most 31 days.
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
            An ``OrtexResponse`` whose rows carry ``action``, ``actionWording``, ``analyst``, ``company``,
            ``currency``, ``date``, ``exchange``, ``firm``, ``isin``, ``newPriceTarget``, ``newRating``,
            ``newRatingBucket``, ``ortexCid``, ``ortexSid``, ``ortexTid``, ``priceTargetAction``,
            ``priceTargetChange``, ``priorPriceTarget``, ``priorRating``, ``priorRatingBucket``, ``ticker``,
            ``time``, ``updatedAt``.
        """
        return self._call(
            "GET",
            "analyst_actions/",
            params={
                "from_date": date_param(from_date),
                "to_date": date_param(to_date),
                "page": page,
                "page_size": page_size,
            },
        )

    def consensus(
        self,
        *,
        index: str | None = None,
        universe: str | None = None,
        date: DateLike | None = None,
        period_type: Literal["annual", "calendar_year", "quarterly"] | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """Consensus Estimates.

        Analyst consensus estimates for a whole stock set on a single date: for every constituent of the
        requested index or universe, the consensus EPS, revenue and EBITDA for each open forecast period as it
        stood on that date.

        This API returns data for multiple stocks - every constituent of a market index, or of one of your own
        universes - for the specified date.

        A response holds several rows per date, one per open forecast period - up to four fiscal years, eight
        fiscal quarters and four calendar years ahead, and any period that has ended but is not yet reported.
        Every row states its period on both the fiscal and the calendar basis, because the two disagree for
        most companies: the quarter ending 31 December 2026 is Apple's fiscal FY27 Q1 and Microsoft's fiscal
        FY27 Q2. Use the calendar columns to compare across companies and the fiscal ones to line up against a
        company's own reporting; the period end date is the unambiguous key either way.

        A weekend, a holiday or a date ahead of the latest snapshot resolves back to the most recent date that
        carries data.

        ``GET /api/v11/bulk/estimates/consensus/``. Charged per page. Plans: quant, developer.

        Args:
            index: The ORTEX index identifier used by this endpoint. Return one row per constituent of this
                market index, as of the requested date. Pick one from the examples, or type another ORTEX
                index identifier; the full list, with each index's name, country and constituent count, is GET
                /api/v11/reference/indices/list/. Matching ignores case, so `us500` and `US500` are the same
                index. Supply exactly one of 'index' or 'universe' - sending both, or neither, returns 400
                invalidSelection. An unrecognized index identifier returns 404 indexNotFound. Membership is
                point-in-time: a date before the index's membership history starts returns an empty page with
                emptyReason requestedRangeOutsideAvailableData, never today's constituents. Examples:
                ``ASIA``, ``DE40``, ``DK25``, ``EU50``, ``EU600``, ``EUROPE``, ``FI25``, ``FR40``, ``JP225``,
                ``LATINAMERICA``, ``NORTHAMERICA``, ``SH50``, ``STOXX600``, ``UK100``, ``US100``, ``US1000``,
                ``US2000``, ``US30``, ``US3000``, ``US500``, ``WORLD``.
            universe: Return one row per constituent of one of your own universes, matched case-insensitively
                by name. Supply exactly one of 'index' or 'universe' - sending both, or neither, returns 400
                invalidSelection. A name you do not own, or that does not exist, returns 404 universeNotFound.
                On a Quant key, a universe holding more than 250 constituents returns 409
                universeSizeExceeded; nothing in it is changed. Manage your universes at /api/v11/universes/.
            date: The single date to return data for (defaults to the latest available). Format: YYYY-MM-DD.
            period_type: Which periods to return. 'annual' is the company's own fiscal years (FY26, FY27,
                ...), 'quarterly' its fiscal quarters, and 'calendar_year' the vendor's calendarised years so
                companies with different year ends compare like for like. Omit for all three; every row says
                which it is.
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
            An ``OrtexResponse`` whose rows carry ``calendarQuarter``, ``calendarYear``, ``companyName``,
            ``currency``, ``date``, ``ebitdaConsensusHigh``, ``ebitdaConsensusLow``, ``ebitdaConsensusMean``,
            ``ebitdaConsensusMedian``, ``ebitdaNumEstimates``, ``ebitdaStandardDeviation``,
            ``epsConsensusHigh``, ``epsConsensusLow``, ``epsConsensusMean``, ``epsConsensusMedian``,
            ``epsNumEstimates``, ``epsStandardDeviation``, ``estimateAsOf``, ``exchangeCountry``,
            ``exchangeSymbol``, ``figi``, ``fiscalQuarter``, ``fiscalYear``, ``isin``, ``mainTid``, ``mic``,
            ``operatingMic``, ``ortexCid``, ``ortexSid``, ``ortexTid``, ``periodEndDate``, ``periodType``,
            ``revenueConsensusHigh``, ``revenueConsensusLow``, ``revenueConsensusMean``,
            ``revenueConsensusMedian``, ``revenueNumEstimates``, ``revenueStandardDeviation``,
            ``shareClassFigi``, ``ticker``, ``tidCurrency``.
        """
        return self._call(
            "GET",
            "consensus/",
            params={
                "index": index,
                "universe": universe,
                "date": date_param(date),
                "period_type": period_type,
                "page": page,
                "page_size": page_size,
            },
        )

    def reported_results(
        self,
        *,
        index: str | None = None,
        universe: str | None = None,
        date: DateLike | None = None,
        period_type: Literal["annual", "calendar_year", "quarterly"] | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """Reported Results.

        Reported results for a whole stock set on a single report date: for every constituent of the requested
        index or universe that published results that day, one row for each fiscal period reported, with its
        reported EPS, revenue and EBITDA and the time of publication.

        This API returns data for multiple stocks - every constituent of a market index, or of one of your own
        universes - for the specified date.

        The figures are on the same basis as the Consensus Estimates endpoint (EPS normalized, not GAAP, and
        adjusted for later share splits), so a reported figure and the consensus for its period can be
        compared directly to measure an earnings surprise.

        ``GET /api/v11/bulk/estimates/reported_results/``. Charged per page. Plans: quant, developer.

        Args:
            index: The ORTEX index identifier used by this endpoint. Return one row per constituent of this
                market index, as of the requested date. Pick one from the examples, or type another ORTEX
                index identifier; the full list, with each index's name, country and constituent count, is GET
                /api/v11/reference/indices/list/. Matching ignores case, so `us500` and `US500` are the same
                index. Supply exactly one of 'index' or 'universe' - sending both, or neither, returns 400
                invalidSelection. An unrecognized index identifier returns 404 indexNotFound. Membership is
                point-in-time: a date before the index's membership history starts returns an empty page with
                emptyReason requestedRangeOutsideAvailableData, never today's constituents. Examples:
                ``ASIA``, ``DE40``, ``DK25``, ``EU50``, ``EU600``, ``EUROPE``, ``FI25``, ``FR40``, ``JP225``,
                ``LATINAMERICA``, ``NORTHAMERICA``, ``SH50``, ``STOXX600``, ``UK100``, ``US100``, ``US1000``,
                ``US2000``, ``US30``, ``US3000``, ``US500``, ``WORLD``.
            universe: Return one row per constituent of one of your own universes, matched case-insensitively
                by name. Supply exactly one of 'index' or 'universe' - sending both, or neither, returns 400
                invalidSelection. A name you do not own, or that does not exist, returns 404 universeNotFound.
                On a Quant key, a universe holding more than 250 constituents returns 409
                universeSizeExceeded; nothing in it is changed. Manage your universes at /api/v11/universes/.
            date: The single date to return data for (defaults to the latest available). Format: YYYY-MM-DD.
            period_type: Which periods to return. 'annual' is the company's own fiscal years (FY26, FY27,
                ...), 'quarterly' its fiscal quarters, and 'calendar_year' the vendor's calendarised years so
                companies with different year ends compare like for like. Omit for all three; every row says
                which it is.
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
            An ``OrtexResponse`` whose rows carry ``calendarQuarter``, ``calendarYear``, ``companyName``,
            ``currency``, ``date``, ``ebitdaActual``, ``epsActual``, ``exchangeCountry``, ``exchangeSymbol``,
            ``figi``, ``fiscalQuarter``, ``fiscalYear``, ``isin``, ``mainTid``, ``mic``, ``operatingMic``,
            ``ortexCid``, ``ortexSid``, ``ortexTid``, ``periodEndDate``, ``periodType``, ``reportedAt``,
            ``revenueActual``, ``shareClassFigi``, ``ticker``, ``tidCurrency``.
        """
        return self._call(
            "GET",
            "reported_results/",
            params={
                "index": index,
                "universe": universe,
                "date": date_param(date),
                "period_type": period_type,
                "page": page,
                "page_size": page_size,
            },
        )


class BulkEtf(Resource):
    """``/api/v11/bulk/etf/``."""

    def flows(
        self,
        *,
        from_date: DateLike,
        region: str | None = None,
        to_date: DateLike | None = None,
        group: Literal["asset_class", "geography", "sector", "size", "strategy"] | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """ETF flows.

        The ETF money-flow aggregate: for every day in the window, the inflow, outflow, net flow, assets under
        management and fund count of each category within a classification group (asset class, geography,
        sector, size or strategy), for a region. This is the series the ORTEX money-flow page charts, served
        as rows.

        One call returns a whole window, and every figure is in USD, so groups and regions compare directly.
        Rows describe groups of funds, not one fund or stock, so they carry no ORTEX identifiers.

        A fund's daily flow is its NAV times the change in its shares outstanding, converted to USD on the
        day. Flows are summed per category over the share classes that carry the label; share-class assets are
        counted once, never alongside their parent fund. A day is written the morning after, and
        late-reporting funds keep landing for a day or two, so the most recent dates can still be filling in.

        ``GET /api/v11/bulk/etf/flows/``. Charged per page. Plans: trader, quant, developer.

        Args:
            from_date: Inclusive start of the returned date window. Format: YYYY-MM-DD.
            region: Which instruments to return: a region name, a two-character ISO-2 country code, or "ALL"
                for the whole covered universe. Defaults to "US". An unrecognized value returns 400
                invalidRegion.
            to_date: Inclusive end of the returned date window (defaults to today). Format: YYYY-MM-DD.
            group: The classification dimension to return: one of asset_class, geography, sector, size or
                strategy. Omit it for every group at once (each row names its group). A value outside the list
                returns 400 invalidGroup.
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
            An ``OrtexResponse`` whose rows carry ``aum``, ``category``, ``date``, ``fundCount``, ``group``,
            ``inflow``, ``netFlow``, ``outflow``.
        """
        return self._call(
            "GET",
            "flows/",
            params={
                "from_date": date_param(from_date),
                "region": region,
                "to_date": date_param(to_date),
                "group": group,
                "page": page,
                "page_size": page_size,
            },
        )

    def implied_demand(
        self,
        *,
        index: str | None = None,
        universe: str | None = None,
        date: DateLike | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """ETF implied demand.

        Flow-implied passive demand: the buying or selling of a stock that ETF creations and redemptions
        implied on each date. When an ETF creates units it buys its basket and when it redeems it sells it, so
        each fund's daily flow (NAV times the change in units, in USD) times the stock's weight in that fund,
        summed over every ETF holding the stock, is the passive demand for it that day, in USD, in shares, and
        as a share of average daily volume and of shares outstanding.

        This endpoint returns one row per constituent of the requested index or universe that had ETF flows on
        the date. A date with no stored figures (a weekend, a holiday, a date ahead of the latest run)
        resolves back to the most recent date that has them.

        This API returns data for multiple stocks - every constituent of a market index, or of one of your own
        universes - for the specified date.

        ``GET /api/v11/bulk/etf/implied_demand/``. Charged per page. Plans: quant, developer.

        Args:
            index: The ORTEX index identifier used by this endpoint. Return one row per constituent of this
                market index, as of the requested date. Pick one from the examples, or type another ORTEX
                index identifier; the full list, with each index's name, country and constituent count, is GET
                /api/v11/reference/indices/list/. Matching ignores case, so `us500` and `US500` are the same
                index. Supply exactly one of 'index' or 'universe' - sending both, or neither, returns 400
                invalidSelection. An unrecognized index identifier returns 404 indexNotFound. Membership is
                point-in-time: a date before the index's membership history starts returns an empty page with
                emptyReason requestedRangeOutsideAvailableData, never today's constituents. Examples:
                ``ASIA``, ``DE40``, ``DK25``, ``EU50``, ``EU600``, ``EUROPE``, ``FI25``, ``FR40``, ``JP225``,
                ``LATINAMERICA``, ``NORTHAMERICA``, ``SH50``, ``STOXX600``, ``UK100``, ``US100``, ``US1000``,
                ``US2000``, ``US30``, ``US3000``, ``US500``, ``WORLD``.
            universe: Return one row per constituent of one of your own universes, matched case-insensitively
                by name. Supply exactly one of 'index' or 'universe' - sending both, or neither, returns 400
                invalidSelection. A name you do not own, or that does not exist, returns 404 universeNotFound.
                On a Quant key, a universe holding more than 250 constituents returns 409
                universeSizeExceeded; nothing in it is changed. Manage your universes at /api/v11/universes/.
            date: The single date to return data for (defaults to the latest available). Format: YYYY-MM-DD.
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
            An ``OrtexResponse`` whose rows carry ``advShares``, ``avgHoldingsAgeDays``, ``companyName``,
            ``date``, ``exchangeCountry``, ``exchangeSymbol``, ``figi``, ``fundCount``, ``impliedBuyUsd``,
            ``impliedNetShares``, ``impliedNetUsd``, ``impliedSellUsd``, ``isin``, ``mainTid``,
            ``maxHoldingsAgeDays``, ``mic``, ``operatingMic``, ``ortexCid``, ``ortexSid``, ``ortexTid``,
            ``pctAdv``, ``pctSharesOutstanding``, ``priceUsd``, ``shareBasedFundCount``, ``shareClassFigi``,
            ``sharesOutstanding``, ``staleFundCount``, ``ticker``, ``tidCurrency``.
        """
        return self._call(
            "GET",
            "implied_demand/",
            params={
                "index": index,
                "universe": universe,
                "date": date_param(date),
                "page": page,
                "page_size": page_size,
            },
        )


class BulkEvents(Resource):
    """``/api/v11/bulk/events/``."""

    def earnings(
        self,
        *,
        from_date: DateLike | None = None,
        to_date: DateLike | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """Earnings Calendar.

        Upcoming and recent earnings announcements across the ORTEX US earnings universe, with the
        announcement time where the company has published one.

        Use it as an earnings calendar: the default window runs from a week ago to a month ahead, so one call
        answers both what has just reported and what reports next.

        ``GET /api/v11/bulk/events/earnings/``. Charged per page. Plans: trader, quant, developer.

        Args:
            from_date: Inclusive earliest announcement date. Format: YYYY-MM-DD. Defaults to seven days before
                today.
            to_date: Inclusive latest announcement date. Format: YYYY-MM-DD. Defaults to 30 days after
                from_date, so the default window reaches into upcoming announcements. The window may span at
                most 31 days.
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
            An ``OrtexResponse`` whose rows carry ``company``, ``datetime``, ``description``,
            ``estimatedDate``, ``eventTypeName``, ``exchange``, ``ortexCid``, ``ticker``, ``title``.
        """
        return self._call(
            "GET",
            "earnings/",
            params={
                "from_date": date_param(from_date),
                "to_date": date_param(to_date),
                "page": page,
                "page_size": page_size,
            },
        )

    def government_trades(
        self,
        *,
        from_date: DateLike | None = None,
        to_date: DateLike | None = None,
        party: str | None = None,
        chamber: str | None = None,
        branch: str | None = None,
        transaction_type: str | None = None,
        filer_name: str | None = None,
        committees: str | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """US Government Trades.

        Public securities transactions disclosed by members of the US government: congressional STOCK Act
        filings by members of the House and Senate, executive-branch OGE Form 278-T periodic transaction
        reports filed by senior officials (cabinet members, agency heads and other presidential appointees),
        and federal judges' and justices' periodic transaction reports from the JEFS database.

        Each row identifies the stock, the official who filed, their party, chamber and branch, the committees
        they sit on, the transaction type and its disclosed dollar band, and when the transaction happened,
        was reported and became public.

        ``GET /api/v11/bulk/events/government_trades/``. Charged per page. Plans: trader, quant, developer.

        Args:
            from_date: Inclusive earliest report (filing) date. Format: YYYY-MM-DD. Defaults to one year
                before to_date.
            to_date: Inclusive latest report (filing) date (defaults to today). Format: YYYY-MM-DD. The window
                may span at most one year.
            party: The filer's political party (case-insensitive exact match). Executive-branch and judicial
                filers carry no party.
            chamber: The filer's chamber (case-insensitive exact match). 'Executive' covers executive-branch
                officials (OGE 278-T filings); 'Judicial' covers federal judges and justices.
            branch: Branch of government (case-insensitive exact match): 'Legislative' covers House and
                Senate, 'Executive' executive-branch officials, 'Judicial' federal judges and justices.
            transaction_type: Transaction type as disclosed (case-insensitive exact match).
            filer_name: Name of the official who filed (case-insensitive substring match).
            committees: Comma-separated committee names; a trade matches when its filer sits on any of them
                (case-insensitive). For executive-branch filers this field holds the agency, for judicial
                filers the court.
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
            An ``OrtexResponse`` whose rows carry ``branch``, ``chamber``, ``committees``, ``company``,
            ``exchange``, ``filerName``, ``filerPhoto``, ``filerWebsite``, ``isin``, ``ortexCid``,
            ``ortexSid``, ``ortexTid``, ``party``, ``publishedAt``, ``reportDate``, ``ticker``,
            ``transactionDate``, ``transactionType``, ``usdValue``.
        """
        return self._call(
            "GET",
            "government_trades/",
            params={
                "from_date": date_param(from_date),
                "to_date": date_param(to_date),
                "party": party,
                "chamber": chamber,
                "branch": branch,
                "transaction_type": transaction_type,
                "filer_name": filer_name,
                "committees": committees,
                "page": page,
                "page_size": page_size,
            },
        )


class BulkInsiders(Resource):
    """``/api/v11/bulk/insiders/``."""

    def form144(
        self,
        *,
        from_date: DateLike | None = None,
        to_date: DateLike | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """Form 144 Proposed Sales.

        SEC Form 144 notices of proposed sales by insiders and other affiliates, newest filing first.

        Each row is one notice: the issuer, the seller and their relationship to it, the number of shares to
        be sold with their market value and share of the class outstanding, the approximate sale date, the
        broker, the seller's sales in the past three months and a link to the filing on sec.gov.

        ``GET /api/v11/bulk/insiders/form144/``. Charged per page. Plans: trader, quant, developer.

        Args:
            from_date: Inclusive earliest filed date. Format: YYYY-MM-DD. Defaults to 30 days before to_date.
            to_date: Inclusive latest filed date (defaults to today). Format: YYYY-MM-DD. The window may span
                at most 92 days.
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
            An ``OrtexResponse`` whose rows carry ``aggregateMarketValue``, ``approxSaleDate``,
            ``brokerName``, ``company``, ``exchangeSymbol``, ``filedDate``, ``formType``, ``ortexCid``,
            ``ortexSid``, ``ortexTid``, ``pctOfSharesOutstanding``, ``proceedsPast3Months``, ``relationship``,
            ``saleExchange``, ``secUrl``, ``securityClass``, ``sellerName``, ``sharesOutstanding``,
            ``sharesSoldPast3Months``, ``sharesToSell``, ``ticker``.
        """
        return self._call(
            "GET",
            "form144/",
            params={
                "from_date": date_param(from_date),
                "to_date": date_param(to_date),
                "page": page,
                "page_size": page_size,
            },
        )

    def global_transactions(
        self,
        *,
        country: str | None = None,
        from_date: DateLike | None = None,
        to_date: DateLike | None = None,
        insider_name: str | None = None,
        transaction_type: str | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """Global Insider Transactions.

        Insider transactions from official registers and exchanges in 35+ markets outside the United States
        and Canada, read by ORTEX directly from each venue (Finansinspektionen, BaFin, the FCA's NSM, the AMF,
        Open DART, HKEX, NSE, IDX, the CMF and the rest) and normalized onto one shape.

        Each row is one notification or execution line as the venue published it. The US Form 3/4/5 stream is
        served by the transactions endpoint and Canada's SEDI is separate; this feed covers everything else.

        It also carries ORTEX's 2iQ insider history: about two decades of vendor-compiled insider dealings in
        these markets and in some no venue feed covers (Japan, Saudi Arabia, Egypt, Mexico and others, plus
        Canada before SEDI). That history ends in September 2026. Its rows carry source_code 2iq_<country>;
        where a venue's own filing of the same trade exists, only the venue's row is served.

        ``GET /api/v11/bulk/insiders/global_transactions/``. Charged per page. Plans: trader, quant,
        developer.

        Args:
            country: Limit the result to one country, as an ISO 3166-1 alpha-2 code (case-insensitive). Omit
                it for every country covered. A code that is not covered returns 400 invalidCountry, whose
                message lists the codes that are valid.
            from_date: Inclusive earliest date. Format: YYYY-MM-DD. Defaults to 30 days before to_date. A row
                is dated by its transaction date where the venue publishes one, otherwise by its publication
                date.
            to_date: Inclusive latest date (defaults to today). Format: YYYY-MM-DD. The window may span at
                most 92 days with a country or insider_name filter, and at most 31 days without one.
            insider_name: Insider name (case-insensitive substring match; EDGAR names read SURNAME FIRSTNAME).
            transaction_type: Normalized transaction type, the same vocabulary in every market: buy, sell,
                grant, exercise, withhold, subscribe, transfer, other.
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
            An ``OrtexResponse`` whose rows carry ``closelyAssociated``, ``company``, ``country``,
            ``currency``, ``date``, ``evidence``, ``exchangeSymbol``, ``granularity``, ``insiderName``,
            ``insiderRole``, ``instrumentType``, ``isAmendment``, ``isin``, ``issuerLei``, ``natureCode``,
            ``natureDescription``, ``ortexCid``, ``ortexSid``, ``ortexTid``, ``publishedAt``,
            ``significance``, ``sourceCode``, ``ticker``, ``totalValue``, ``transactionDate``,
            ``transactionType``, ``unitPrice``, ``venue``, ``volume``.
        """
        return self._call(
            "GET",
            "global_transactions/",
            params={
                "country": country,
                "from_date": date_param(from_date),
                "to_date": date_param(to_date),
                "insider_name": insider_name,
                "transaction_type": transaction_type,
                "page": page,
                "page_size": page_size,
            },
        )

    def holdings(
        self,
        *,
        country: str | None = None,
        date: DateLike | None = None,
        insider_name: str | None = None,
        history: bool | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """Insider Holdings.

        Insider positions - what a director, officer or major holder holds in an issuer on a date - from the
        same official venues as the global transactions feed.

        A position is a level, not a trade. It comes from a venue that publishes the position itself (Taiwan's
        month-end register), from a transaction notice that states the holding after the trade (Singapore,
        Indonesia, Korea, New Zealand), or from a roll-forward; the basis field says which. By default each
        insider's latest position on or before date is returned.

        ``GET /api/v11/bulk/insiders/holdings/``. Charged per page. Plans: trader, quant, developer.

        Args:
            country: Limit the result to one country, as an ISO 3166-1 alpha-2 code (case-insensitive). Omit
                it for every country covered. A code that is not covered returns 400 invalidCountry, whose
                message lists the codes that are valid.
            date: Returns the most recent snapshot on or before this date (format `yyyy-mm-dd`; defaults to
                the latest available). On a stock path, a ticker resolves to the listing that held it on this
                date, so a renamed or reused ticker names the company it named then.
            insider_name: Insider name (case-insensitive substring match; EDGAR names read SURNAME FIRSTNAME).
            history: true returns every stated position on or before date rather than only the latest one per
                insider. Default false.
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
            An ``OrtexResponse`` whose rows carry ``asOfDate``, ``basis``, ``closelyAssociated``, ``company``,
            ``country``, ``exchangeSymbol``, ``insiderName``, ``insiderRole``, ``instrumentType``, ``isin``,
            ``ortexCid``, ``ortexSid``, ``ortexTid``, ``percentHeld``, ``publishedAt``, ``sharesBefore``,
            ``sharesHeld``, ``sharesPledged``, ``sourceCode``, ``ticker``.
        """
        return self._call(
            "GET",
            "holdings/",
            params={
                "country": country,
                "date": date_param(date),
                "insider_name": insider_name,
                "history": history,
                "page": page,
                "page_size": page_size,
            },
        )

    def insider_history(
        self,
        *,
        insider_cik: str | None = None,
        insider_name: str | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """Insider History.

        The full transaction history of one insider, newest first, across every company they are an insider
        of.

        Address the insider by their SEC CIK (exact - as returned by the insider transactions feed) or by
        name, in which case the most active matching insider is selected. EDGAR names read SURNAME FIRSTNAME
        (e.g. HUANG JEN HSUN).

        ``GET /api/v11/bulk/insiders/insider_history/``. Charged per page. Plans: trader, quant, developer.

        Args:
            insider_cik: The insider's SEC CIK, as returned by the insider transactions feed. Takes precedence
                over insider_name.
            insider_name: Insider name (case-insensitive substring; the most active matching insider is
                chosen). Provide either insider_cik or insider_name.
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
            An ``OrtexResponse`` whose rows carry ``acquiredDisposed``, ``company``, ``directOrIndirect``,
            ``exchangeSymbol``, ``filedDate``, ``formType``, ``insiderCik``, ``insiderName``, ``is10b51Plan``,
            ``isDerivative``, ``isDirector``, ``isOfficer``, ``isTenPercentOwner``, ``officerTitle``,
            ``ortexCid``, ``ortexSid``, ``ortexTid``, ``pricePerShare``, ``secUrl``, ``securityTitle``,
            ``shares``, ``sharesOwnedAfter``, ``significance``, ``ticker``, ``transactionCode``,
            ``transactionDate``, ``value``.
        """
        return self._call(
            "GET",
            "insider_history/",
            params={
                "insider_cik": insider_cik,
                "insider_name": insider_name,
                "page": page,
                "page_size": page_size,
            },
        )

    def transactions(
        self,
        *,
        from_date: DateLike | None = None,
        to_date: DateLike | None = None,
        transaction_code: str | None = None,
        insider_name: str | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """Insider Transactions.

        US insider transactions read directly from SEC Form 3, 4 and 5 filings by ORTEX, typically within
        minutes of the filing hitting EDGAR.

        Each row is one reported transaction line, carrying the issuer, the insider with their roles, the SEC
        transaction code, shares, price and computed USD value, post-transaction holdings, the 10b5-1 plan
        flag, and a link to the filing on sec.gov.

        ``GET /api/v11/bulk/insiders/transactions/``. Charged per page. Plans: trader, quant, developer.

        Args:
            from_date: Inclusive earliest filed date. Format: YYYY-MM-DD. Defaults to 30 days before to_date.
            to_date: Inclusive latest filed date (defaults to today). Format: YYYY-MM-DD. The window may span
                at most 92 days.
            transaction_code: SEC transaction code. P = open-market purchase, S = open-market sale, A =
                grant/award, M = option exercise, F = tax withholding, G = gift.
            insider_name: Insider name (case-insensitive substring match; EDGAR names read SURNAME FIRSTNAME).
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
            An ``OrtexResponse`` whose rows carry ``acquiredDisposed``, ``company``, ``directOrIndirect``,
            ``exchangeSymbol``, ``filedDate``, ``formType``, ``insiderCik``, ``insiderName``, ``is10b51Plan``,
            ``isDerivative``, ``isDirector``, ``isOfficer``, ``isTenPercentOwner``, ``officerTitle``,
            ``ortexCid``, ``ortexSid``, ``ortexTid``, ``pricePerShare``, ``secUrl``, ``securityTitle``,
            ``shares``, ``sharesOwnedAfter``, ``significance``, ``ticker``, ``transactionCode``,
            ``transactionDate``, ``value``.
        """
        return self._call(
            "GET",
            "transactions/",
            params={
                "from_date": date_param(from_date),
                "to_date": date_param(to_date),
                "transaction_code": transaction_code,
                "insider_name": insider_name,
                "page": page,
                "page_size": page_size,
            },
        )


class BulkMarketIntelligence(Resource):
    """``/api/v11/bulk/market_intelligence/``."""

    def content(
        self,
        *,
        since: DateTimeLike | None = None,
        id: int | None = None,
        content_type: str | None = None,
        pulse_type: str | None = None,
        content_theme: str | None = None,
        severity: str | None = None,
        topics: str | None = None,
        q: str | None = None,
        include: str | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """Content.

        ORTEX Market Intelligence content - pulses, weekly digests, trader notes, earnings previews,
        convergence reports and market commentary - as one paginated feed, newest first.

        Every row carries the same shape whatever its type, so a client learns one format and filters down to
        what it wants.

        ``GET /api/v11/bulk/market_intelligence/content/``. Not charged. Plans: trader, quant, developer.

        Args:
            since: Return only rows whose own timestamp is **after** this instant, for incremental pulls:
                `updatedAt` on snapshot endpoints, `publishedAt` on content feeds. ISO 8601; a value with no
                timezone offset is read as UTC. Feed back the largest such timestamp you have already stored.
                On a snapshot endpoint, when `since` is supplied and `date` is not, the response spans every
                date rather than the default day, so a restated figure for an earlier date reaches you. A
                value that is not a timestamp returns 400 invalidSince.
            id: Return the single content row with this identifier. Replaces v1's
                `/market_intelligence/content/{id}` route - the response is the standard envelope with one row
                in `data`, and an unknown identifier is an empty result, not a 404.
            content_type: Return only content of this type. The set of types grows over time, so this is an
                open vocabulary rather than a fixed list - an unrecognized value returns an empty result
                rather than an error.
            pulse_type: Return only pulses of this sub-type. Applies to `content_type=pulse` rows.
            content_theme: Return only content carrying this theme (a row's `theme` value, such as `overall`
                or `short_interest`). Applies to digests and market commentary. These are Market
                Intelligence's own themes, not the business themes of `reference/themes/catalog/`. Named
                `content_theme` so it can't be mistaken for the Alt Data catalog's `theme` filter, which takes
                business theme names.
            severity: Return only content at this internal priority level. The value is not published on the
                row itself, so check the `request` block of the response to confirm the filter ORTEX applied.
            topics: Comma-separated topic slugs. Rows matching **any** requested topic are returned, so
                `topics=short_interest,options` reads as 'short interest or options'. A value naming no known
                topic returns an empty result rather than silently widening the response.
            q: Free-text search across the headline and body. Supports quoted phrases and `-exclusion` the way
                a search engine does. Capped at 100 characters; anything longer is truncated rather than
                rejected.
            include: Comma-separated list of optional fields to add to each row. Valid values: `headline`,
                `body`, `provenance`, `pulse_type`, `theme`, `identifiers`. Omitted by default because each
                costs a query or a Markdown render per row, and most callers listing content are building an
                index rather than reading the articles. Unrecognized names are ignored.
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
            An ``OrtexResponse`` whose rows carry ``contentType``, ``exchange``, ``id``, ``isin``,
            ``ortexCid``, ``ortexSid``, ``ortexTid``, ``publishedAt``, ``ticker``, ``topics``.
        """
        return self._call(
            "GET",
            "content/",
            params={
                "since": datetime_param(since),
                "id": id,
                "content_type": content_type,
                "pulse_type": pulse_type,
                "content_theme": content_theme,
                "severity": severity,
                "topics": topics,
                "q": q,
                "include": include,
                "page": page,
                "page_size": page_size,
            },
            metered=False,
        )


class BulkOptions(Resource):
    """``/api/v11/bulk/options/``."""

    def pcr_ts(
        self,
        *,
        index: str | None = None,
        universe: str | None = None,
        date: DateLike | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """Put/Call Ratio Timeseries.

        Daily put/call ratios for a group of stocks on a single date.

        This API returns data for multiple stocks - every constituent of a market index, or of one of your own
        universes - for the specified date.

        One row is returned per optionable US-listed stock in the selection, carrying its identifiers
        alongside its most recent reading on or before the requested date (today when date is omitted),
        looking back at most ten days; the row's date is that reading's date. Coverage is US-listed options
        only: a selection with no US listings is a 400 invalidSelection, and constituents with no listed
        options in the lookback do not appear.

        ``GET /api/v11/bulk/options/pcr_ts/``. Charged per page. Plans: quant, developer. Requires the options
        add-on.

        Args:
            index: The ORTEX index identifier used by this endpoint. Return one row per constituent of this
                market index, as of the requested date. Pick one from the examples, or type another ORTEX
                index identifier; the full list, with each index's name, country and constituent count, is GET
                /api/v11/reference/indices/list/. Matching ignores case, so `us500` and `US500` are the same
                index. Supply exactly one of 'index' or 'universe' - sending both, or neither, returns 400
                invalidSelection. An unrecognized index identifier returns 404 indexNotFound. Membership is
                point-in-time: a date before the index's membership history starts returns an empty page with
                emptyReason requestedRangeOutsideAvailableData, never today's constituents. Examples:
                ``ASIA``, ``DE40``, ``DK25``, ``EU50``, ``EU600``, ``EUROPE``, ``FI25``, ``FR40``, ``JP225``,
                ``LATINAMERICA``, ``NORTHAMERICA``, ``SH50``, ``STOXX600``, ``UK100``, ``US100``, ``US1000``,
                ``US2000``, ``US30``, ``US3000``, ``US500``, ``WORLD``.
            universe: Return one row per constituent of one of your own universes, matched case-insensitively
                by name. Supply exactly one of 'index' or 'universe' - sending both, or neither, returns 400
                invalidSelection. A name you do not own, or that does not exist, returns 404 universeNotFound.
                On a Quant key, a universe holding more than 250 constituents returns 409
                universeSizeExceeded; nothing in it is changed. Manage your universes at /api/v11/universes/.
            date: The single date to return data for (defaults to the latest available). Format: YYYY-MM-DD.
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
            An ``OrtexResponse`` whose rows carry ``companyName``, ``date``, ``exchangeCountry``,
            ``exchangeSymbol``, ``figi``, ``isin``, ``mainTid``, ``mic``, ``operatingMic``, ``ortexCid``,
            ``ortexSid``, ``ortexTid``, ``pcr``, ``pcrVolume``, ``shareClassFigi``, ``ticker``,
            ``tidCurrency``.
        """
        return self._call(
            "GET",
            "pcr_ts/",
            params={
                "index": index,
                "universe": universe,
                "date": date_param(date),
                "page": page,
                "page_size": page_size,
            },
        )


class BulkReference(Resource):
    """``/api/v11/bulk/reference/``."""

    def closing_prices(
        self,
        *,
        index: str | None = None,
        universe: str | None = None,
        date: DateLike | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """Closing Prices.

        Open, high, low, close and volume for a group of stocks on a single date.

        This API returns data for multiple stocks - every constituent of a market index, or of one of your own
        universes - for the specified date.

        Each stock reports its last trading day on or before the requested date (today when date is omitted),
        looking back up to a week, and the row's date says which day that was: a stock that did not trade on
        the date (a local holiday, a halt) is still present, and visibly so. Prices and volume are restated
        into today's terms, as on the other bulk endpoints, and volume is each listing's own.

        ``GET /api/v11/bulk/reference/closing_prices/``. Charged per page. Plans: quant, developer.

        Args:
            index: The ORTEX index identifier used by this endpoint. Return one row per constituent of this
                market index, as of the requested date. Pick one from the examples, or type another ORTEX
                index identifier; the full list, with each index's name, country and constituent count, is GET
                /api/v11/reference/indices/list/. Matching ignores case, so `us500` and `US500` are the same
                index. Supply exactly one of 'index' or 'universe' - sending both, or neither, returns 400
                invalidSelection. An unrecognized index identifier returns 404 indexNotFound. Membership is
                point-in-time: a date before the index's membership history starts returns an empty page with
                emptyReason requestedRangeOutsideAvailableData, never today's constituents. Examples:
                ``ASIA``, ``DE40``, ``DK25``, ``EU50``, ``EU600``, ``EUROPE``, ``FI25``, ``FR40``, ``JP225``,
                ``LATINAMERICA``, ``NORTHAMERICA``, ``SH50``, ``STOXX600``, ``UK100``, ``US100``, ``US1000``,
                ``US2000``, ``US30``, ``US3000``, ``US500``, ``WORLD``.
            universe: Return one row per constituent of one of your own universes, matched case-insensitively
                by name. Supply exactly one of 'index' or 'universe' - sending both, or neither, returns 400
                invalidSelection. A name you do not own, or that does not exist, returns 404 universeNotFound.
                On a Quant key, a universe holding more than 250 constituents returns 409
                universeSizeExceeded; nothing in it is changed. Manage your universes at /api/v11/universes/.
            date: The single date to return data for (defaults to the latest available). Format: YYYY-MM-DD.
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
            An ``OrtexResponse`` whose rows carry ``close``, ``companyName``, ``currency``, ``date``,
            ``exchangeCountry``, ``exchangeSymbol``, ``figi``, ``high``, ``isin``, ``low``, ``mainTid``,
            ``mic``, ``open``, ``operatingMic``, ``ortexCid``, ``ortexSid``, ``ortexTid``, ``shareClassFigi``,
            ``ticker``, ``tidCurrency``, ``volume``.
        """
        return self._call(
            "GET",
            "closing_prices/",
            params={
                "index": index,
                "universe": universe,
                "date": date_param(date),
                "page": page,
                "page_size": page_size,
            },
        )

    def constituents(
        self,
        *,
        index: str | None = None,
        universe: str | None = None,
        date: DateLike | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """Constituents.

        The listings in a stock set on a single date: every constituent of a market index, or of one of your
        own universes.

        This API returns data for multiple stocks - every constituent of a market index, or of one of your own
        universes - for the specified date.

        Use it to read back what a bulk request covers before you make it, or to keep your own copy of an
        index's membership. The indices you can name are listed at /api/v11/reference/indices/list/.

        ``GET /api/v11/bulk/reference/constituents/``. Charged per page. Plans: quant, developer.

        Args:
            index: The ORTEX index identifier used by this endpoint. Return one row per constituent of this
                market index, as of the requested date. Pick one from the examples, or type another ORTEX
                index identifier; the full list, with each index's name, country and constituent count, is GET
                /api/v11/reference/indices/list/. Matching ignores case, so `us500` and `US500` are the same
                index. Supply exactly one of 'index' or 'universe' - sending both, or neither, returns 400
                invalidSelection. An unrecognized index identifier returns 404 indexNotFound. Membership is
                point-in-time: a date before the index's membership history starts returns an empty page with
                emptyReason requestedRangeOutsideAvailableData, never today's constituents. Examples:
                ``ASIA``, ``DE40``, ``DK25``, ``EU50``, ``EU600``, ``EUROPE``, ``FI25``, ``FR40``, ``JP225``,
                ``LATINAMERICA``, ``NORTHAMERICA``, ``SH50``, ``STOXX600``, ``UK100``, ``US100``, ``US1000``,
                ``US2000``, ``US30``, ``US3000``, ``US500``, ``WORLD``.
            universe: Return one row per constituent of one of your own universes, matched case-insensitively
                by name. Supply exactly one of 'index' or 'universe' - sending both, or neither, returns 400
                invalidSelection. A name you do not own, or that does not exist, returns 404 universeNotFound.
                On a Quant key, a universe holding more than 250 constituents returns 409
                universeSizeExceeded; nothing in it is changed. Manage your universes at /api/v11/universes/.
            date: The single date to return data for (defaults to the latest available). Format: YYYY-MM-DD.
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
            An ``OrtexResponse`` whose rows carry ``companyName``, ``date``, ``exchangeCountry``,
            ``exchangeSymbol``, ``figi``, ``isin``, ``mainTid``, ``mic``, ``operatingMic``, ``ortexCid``,
            ``ortexSid``, ``ortexTid``, ``shareClassFigi``, ``ticker``, ``tidCurrency``.
        """
        return self._call(
            "GET",
            "constituents/",
            params={
                "index": index,
                "universe": universe,
                "date": date_param(date),
                "page": page,
                "page_size": page_size,
            },
        )

    def free_float(
        self,
        *,
        index: str | None = None,
        universe: str | None = None,
        date: DateLike | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """Free Float.

        Shares outstanding and free float for a group of stocks on a single date.

        This API returns data for multiple stocks - every constituent of a market index, or of one of your own
        universes - for the specified date.

        One row is returned per stock, carrying its identifiers alongside the share counts in force on the
        requested date (today's when date is omitted). Counts are restated into today's capital structure, as
        on the short-interest bulk endpoints.

        ``GET /api/v11/bulk/reference/free_float/``. Charged per page. Plans: quant, developer.

        Args:
            index: The ORTEX index identifier used by this endpoint. Return one row per constituent of this
                market index, as of the requested date. Pick one from the examples, or type another ORTEX
                index identifier; the full list, with each index's name, country and constituent count, is GET
                /api/v11/reference/indices/list/. Matching ignores case, so `us500` and `US500` are the same
                index. Supply exactly one of 'index' or 'universe' - sending both, or neither, returns 400
                invalidSelection. An unrecognized index identifier returns 404 indexNotFound. Membership is
                point-in-time: a date before the index's membership history starts returns an empty page with
                emptyReason requestedRangeOutsideAvailableData, never today's constituents. Examples:
                ``ASIA``, ``DE40``, ``DK25``, ``EU50``, ``EU600``, ``EUROPE``, ``FI25``, ``FR40``, ``JP225``,
                ``LATINAMERICA``, ``NORTHAMERICA``, ``SH50``, ``STOXX600``, ``UK100``, ``US100``, ``US1000``,
                ``US2000``, ``US30``, ``US3000``, ``US500``, ``WORLD``.
            universe: Return one row per constituent of one of your own universes, matched case-insensitively
                by name. Supply exactly one of 'index' or 'universe' - sending both, or neither, returns 400
                invalidSelection. A name you do not own, or that does not exist, returns 404 universeNotFound.
                On a Quant key, a universe holding more than 250 constituents returns 409
                universeSizeExceeded; nothing in it is changed. Manage your universes at /api/v11/universes/.
            date: The single date to return data for (defaults to the latest available). Format: YYYY-MM-DD.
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
            An ``OrtexResponse`` whose rows carry ``companyName``, ``date``, ``exchangeCountry``,
            ``exchangeSymbol``, ``figi``, ``freeFloatPct``, ``freeFloatShares``, ``isin``, ``mainTid``,
            ``mic``, ``operatingMic``, ``ortexCid``, ``ortexSid``, ``ortexTid``, ``shareClassFigi``,
            ``sharesOutstanding``, ``ticker``, ``tidCurrency``.
        """
        return self._call(
            "GET",
            "free_float/",
            params={
                "index": index,
                "universe": universe,
                "date": date_param(date),
                "page": page,
                "page_size": page_size,
            },
        )

    def market_cap(
        self,
        *,
        index: str | None = None,
        universe: str | None = None,
        date: DateLike | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """Market Cap.

        Market capitalization for a group of stocks on a single date.

        This API returns data for multiple stocks - every constituent of a market index, or of one of your own
        universes - for the specified date.

        One row is returned per stock, carrying its identifiers alongside its latest market cap on or before
        the requested date (the latest available when date is omitted), in the local trading currency and in
        US dollars.

        Market cap needs no split adjustment. A split multiplies the share count and divides the price by the
        same factor, so the value they multiply out to is unchanged and a figure from before a split is
        already comparable with a current one.

        ``GET /api/v11/bulk/reference/market_cap/``. Charged per page. Plans: quant, developer.

        Args:
            index: The ORTEX index identifier used by this endpoint. Return one row per constituent of this
                market index, as of the requested date. Pick one from the examples, or type another ORTEX
                index identifier; the full list, with each index's name, country and constituent count, is GET
                /api/v11/reference/indices/list/. Matching ignores case, so `us500` and `US500` are the same
                index. Supply exactly one of 'index' or 'universe' - sending both, or neither, returns 400
                invalidSelection. An unrecognized index identifier returns 404 indexNotFound. Membership is
                point-in-time: a date before the index's membership history starts returns an empty page with
                emptyReason requestedRangeOutsideAvailableData, never today's constituents. Examples:
                ``ASIA``, ``DE40``, ``DK25``, ``EU50``, ``EU600``, ``EUROPE``, ``FI25``, ``FR40``, ``JP225``,
                ``LATINAMERICA``, ``NORTHAMERICA``, ``SH50``, ``STOXX600``, ``UK100``, ``US100``, ``US1000``,
                ``US2000``, ``US30``, ``US3000``, ``US500``, ``WORLD``.
            universe: Return one row per constituent of one of your own universes, matched case-insensitively
                by name. Supply exactly one of 'index' or 'universe' - sending both, or neither, returns 400
                invalidSelection. A name you do not own, or that does not exist, returns 404 universeNotFound.
                On a Quant key, a universe holding more than 250 constituents returns 409
                universeSizeExceeded; nothing in it is changed. Manage your universes at /api/v11/universes/.
            date: The single date to return data for (defaults to the latest available). Format: YYYY-MM-DD.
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
            An ``OrtexResponse`` whose rows carry ``companyName``, ``currency``, ``date``,
            ``exchangeCountry``, ``exchangeSymbol``, ``figi``, ``isin``, ``mainTid``, ``marketCap``,
            ``marketCapUsd``, ``mic``, ``operatingMic``, ``ortexCid``, ``ortexSid``, ``ortexTid``,
            ``shareClassFigi``, ``ticker``, ``tidCurrency``.
        """
        return self._call(
            "GET",
            "market_cap/",
            params={
                "index": index,
                "universe": universe,
                "date": date_param(date),
                "page": page,
                "page_size": page_size,
            },
        )


class BulkScores(Resource):
    """``/api/v11/bulk/scores/``."""

    def stock_scores(
        self,
        *,
        index: str | None = None,
        universe: str | None = None,
        date: DateLike | None = None,
        weights: str | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """Stock Scores.

        ORTEX Stock Scores for a group of stocks on a single date.

        This API returns data for multiple stocks - every constituent of a market index, or of one of your own
        universes - for the specified date.

        One row is returned per stock, carrying its identifiers alongside the five scores from the computation
        in effect on the requested date (today's when date is omitted); the row's date is that computation's
        date. Scores describe a company, so two listings of one company carry the same values.

        ORTEX Stock Scores condense a wide set of fundamental and market indicators into five scores from 0 to
        100, so you can see at a glance how a stock stands on quality, value, momentum and growth, and
        overall. Each score is built from factor percentiles (a stock's rank on each underlying metric against
        the rest of the covered universe), weighted within its family and normalized so that 100 is the best.

        Scores are computed each weekday, around 14:00 UTC. Each row carries the most recent computation on or
        before its date, so values hold steady until the next computation lands. Because a computation dated D
        is published during D's US session, a backtest should treat the scores dated D as usable from about
        14:00 UTC on D, not from D's open.

        By default the scores use ORTEX's standard weight set. Pass weights to score with your own: a
        comma-separated list of metric:weight pairs (for example quality:50,momentum:65,roa:100); metric names
        are case-sensitive and lower case. Any component metric you leave out is weighted 0, so a custom
        weight set scores only on what you name; a family key (quality, growth, momentum, value) you leave out
        keeps its standard weight. At least one component must be weighted above 0: family keys scale a family
        and cannot be used alone.

        ``GET /api/v11/bulk/scores/stock_scores/``. Charged per page. Plans: quant, developer.

        Args:
            index: The ORTEX index identifier used by this endpoint. Return one row per constituent of this
                market index, as of the requested date. Pick one from the examples, or type another ORTEX
                index identifier; the full list, with each index's name, country and constituent count, is GET
                /api/v11/reference/indices/list/. Matching ignores case, so `us500` and `US500` are the same
                index. Supply exactly one of 'index' or 'universe' - sending both, or neither, returns 400
                invalidSelection. An unrecognized index identifier returns 404 indexNotFound. Membership is
                point-in-time: a date before the index's membership history starts returns an empty page with
                emptyReason requestedRangeOutsideAvailableData, never today's constituents. Examples:
                ``ASIA``, ``DE40``, ``DK25``, ``EU50``, ``EU600``, ``EUROPE``, ``FI25``, ``FR40``, ``JP225``,
                ``LATINAMERICA``, ``NORTHAMERICA``, ``SH50``, ``STOXX600``, ``UK100``, ``US100``, ``US1000``,
                ``US2000``, ``US30``, ``US3000``, ``US500``, ``WORLD``.
            universe: Return one row per constituent of one of your own universes, matched case-insensitively
                by name. Supply exactly one of 'index' or 'universe' - sending both, or neither, returns 400
                invalidSelection. A name you do not own, or that does not exist, returns 404 universeNotFound.
                On a Quant key, a universe holding more than 250 constituents returns 409
                universeSizeExceeded; nothing in it is changed. Manage your universes at /api/v11/universes/.
            date: The single date to return data for (defaults to the latest available). Format: YYYY-MM-DD.
            weights: Custom weights, replacing ORTEX's standard weight set: a comma-separated list of
                metric:weight pairs, each weight an integer from 0 to 100, metric names case-sensitive (lower
                case, as listed). Any component metric you leave out is weighted 0; a family key (quality,
                growth, momentum, value) scales its family and one you leave out keeps its standard weight. At
                least one component must be weighted above 0. At most 75 pairs. Omit to score with the
                standard weights. An unknown or retired metric, a weight outside 0-100, a repeated metric, or
                no component above 0 returns 400 invalidWeights.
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
            An ``OrtexResponse`` whose rows carry ``companyName``, ``date``, ``exchangeCountry``,
            ``exchangeSymbol``, ``figi``, ``growth``, ``isin``, ``mainTid``, ``mic``, ``momentum``,
            ``operatingMic``, ``ortexCid``, ``ortexSid``, ``ortexTid``, ``quality``, ``shareClassFigi``,
            ``ticker``, ``tidCurrency``, ``total``, ``value``.
        """
        return self._call(
            "GET",
            "stock_scores/",
            params={
                "index": index,
                "universe": universe,
                "date": date_param(date),
                "weights": weights,
                "page": page,
                "page_size": page_size,
            },
        )


class BulkShort(Resource):
    """``/api/v11/bulk/short/``."""

    def availability(
        self,
        *,
        index: str | None = None,
        universe: str | None = None,
        date: DateLike | None = None,
        split_adjusted: bool | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """Availability.

        Unlock a detailed view of short availability. This endpoint provides rich and actionable insights into
        how many shares are still available to borrow for short selling (shares already on loan are excluded),
        helping assess market liquidity and borrowing pressure.

        This API returns data for multiple stocks - every constituent of a market index, or of one of your own
        universes - for the specified date.

        ``GET /api/v11/bulk/short/availability/``. Charged per page. Plans: quant, developer.

        Args:
            index: The ORTEX index identifier used by this endpoint. Return one row per constituent of this
                market index, as of the requested date. Pick one from the examples, or type another ORTEX
                index identifier; the full list, with each index's name, country and constituent count, is GET
                /api/v11/reference/indices/list/. Matching ignores case, so `us500` and `US500` are the same
                index. Supply exactly one of 'index' or 'universe' - sending both, or neither, returns 400
                invalidSelection. An unrecognized index identifier returns 404 indexNotFound. Membership is
                point-in-time: a date before the index's membership history starts returns an empty page with
                emptyReason requestedRangeOutsideAvailableData, never today's constituents. Examples:
                ``ASIA``, ``DE40``, ``DK25``, ``EU50``, ``EU600``, ``EUROPE``, ``FI25``, ``FR40``, ``JP225``,
                ``LATINAMERICA``, ``NORTHAMERICA``, ``SH50``, ``STOXX600``, ``UK100``, ``US100``, ``US1000``,
                ``US2000``, ``US30``, ``US3000``, ``US500``, ``WORLD``.
            universe: Return one row per constituent of one of your own universes, matched case-insensitively
                by name. Supply exactly one of 'index' or 'universe' - sending both, or neither, returns 400
                invalidSelection. A name you do not own, or that does not exist, returns 404 universeNotFound.
                On a Quant key, a universe holding more than 250 constituents returns 409
                universeSizeExceeded; nothing in it is changed. Manage your universes at /api/v11/universes/.
            date: The single date to return data for (defaults to the latest available). Format: YYYY-MM-DD.
            split_adjusted: Whether share counts - and, on the closing-prices endpoints, prices and volumes -
                are adjusted to today's terms (default) or returned as-was on the data date. Pass false for
                unadjusted (as-was) values.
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
            An ``OrtexResponse`` whose rows carry ``companyName``, ``date``, ``exchangeCountry``,
            ``exchangeSymbol``, ``figi``, ``isin``, ``mainTid``, ``mic``, ``operatingMic``, ``ortexCid``,
            ``ortexSid``, ``ortexTid``, ``shareClassFigi``, ``shortAvailabilityPct``,
            ``shortAvailabilityShares``, ``ticker``, ``tidCurrency``.
        """
        return self._call(
            "GET",
            "availability/",
            params={
                "index": index,
                "universe": universe,
                "date": date_param(date),
                "split_adjusted": split_adjusted,
                "page": page,
                "page_size": page_size,
            },
        )

    def ctb(
        self,
        *,
        index: str | None = None,
        universe: str | None = None,
        date: DateLike | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """Cost To Borrow.

        Unlock a detailed view of the cost to borrow securities. This endpoint provides rich and actionable
        insights into the security lending fees associated with short selling and offers you a clear
        perspective on market behavior.

        This API returns data for multiple stocks - every constituent of a market index, or of one of your own
        universes - for the specified date.

        Either rate (``costToBorrowAll``, ``costToBorrowNew``) can be ``null`` on a date the other is
        available for.

        ``GET /api/v11/bulk/short/ctb/``. Charged per page. Plans: quant, developer.

        Args:
            index: The ORTEX index identifier used by this endpoint. Return one row per constituent of this
                market index, as of the requested date. Pick one from the examples, or type another ORTEX
                index identifier; the full list, with each index's name, country and constituent count, is GET
                /api/v11/reference/indices/list/. Matching ignores case, so `us500` and `US500` are the same
                index. Supply exactly one of 'index' or 'universe' - sending both, or neither, returns 400
                invalidSelection. An unrecognized index identifier returns 404 indexNotFound. Membership is
                point-in-time: a date before the index's membership history starts returns an empty page with
                emptyReason requestedRangeOutsideAvailableData, never today's constituents. Examples:
                ``ASIA``, ``DE40``, ``DK25``, ``EU50``, ``EU600``, ``EUROPE``, ``FI25``, ``FR40``, ``JP225``,
                ``LATINAMERICA``, ``NORTHAMERICA``, ``SH50``, ``STOXX600``, ``UK100``, ``US100``, ``US1000``,
                ``US2000``, ``US30``, ``US3000``, ``US500``, ``WORLD``.
            universe: Return one row per constituent of one of your own universes, matched case-insensitively
                by name. Supply exactly one of 'index' or 'universe' - sending both, or neither, returns 400
                invalidSelection. A name you do not own, or that does not exist, returns 404 universeNotFound.
                On a Quant key, a universe holding more than 250 constituents returns 409
                universeSizeExceeded; nothing in it is changed. Manage your universes at /api/v11/universes/.
            date: The single date to return data for (defaults to the latest available). Format: YYYY-MM-DD.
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
            An ``OrtexResponse`` whose rows carry ``companyName``, ``costToBorrowAll``, ``costToBorrowNew``,
            ``date``, ``exchangeCountry``, ``exchangeSymbol``, ``figi``, ``isin``, ``mainTid``, ``mic``,
            ``operatingMic``, ``ortexCid``, ``ortexSid``, ``ortexTid``, ``shareClassFigi``, ``ticker``,
            ``tidCurrency``.
        """
        return self._call(
            "GET",
            "ctb/",
            params={
                "index": index,
                "universe": universe,
                "date": date_param(date),
                "page": page,
                "page_size": page_size,
            },
        )

    def dtc(
        self,
        *,
        index: str | None = None,
        universe: str | None = None,
        date: DateLike | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """Days to Cover.

        Access a key metric used to evaluate short interest pressure on a security. Days to Cover (DTC)
        provides an estimate of how many trading days it would take, based on average daily volume, for all
        short positions to be covered (i.e., bought back).

        This API returns data for multiple stocks - every constituent of a market index, or of one of your own
        universes - for the specified date.

        ``GET /api/v11/bulk/short/dtc/``. Charged per page. Plans: quant, developer.

        Args:
            index: The ORTEX index identifier used by this endpoint. Return one row per constituent of this
                market index, as of the requested date. Pick one from the examples, or type another ORTEX
                index identifier; the full list, with each index's name, country and constituent count, is GET
                /api/v11/reference/indices/list/. Matching ignores case, so `us500` and `US500` are the same
                index. Supply exactly one of 'index' or 'universe' - sending both, or neither, returns 400
                invalidSelection. An unrecognized index identifier returns 404 indexNotFound. Membership is
                point-in-time: a date before the index's membership history starts returns an empty page with
                emptyReason requestedRangeOutsideAvailableData, never today's constituents. Examples:
                ``ASIA``, ``DE40``, ``DK25``, ``EU50``, ``EU600``, ``EUROPE``, ``FI25``, ``FR40``, ``JP225``,
                ``LATINAMERICA``, ``NORTHAMERICA``, ``SH50``, ``STOXX600``, ``UK100``, ``US100``, ``US1000``,
                ``US2000``, ``US30``, ``US3000``, ``US500``, ``WORLD``.
            universe: Return one row per constituent of one of your own universes, matched case-insensitively
                by name. Supply exactly one of 'index' or 'universe' - sending both, or neither, returns 400
                invalidSelection. A name you do not own, or that does not exist, returns 404 universeNotFound.
                On a Quant key, a universe holding more than 250 constituents returns 409
                universeSizeExceeded; nothing in it is changed. Manage your universes at /api/v11/universes/.
            date: The single date to return data for (defaults to the latest available). Format: YYYY-MM-DD.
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
            An ``OrtexResponse`` whose rows carry ``companyName``, ``date``, ``daysToCover``,
            ``exchangeCountry``, ``exchangeSymbol``, ``figi``, ``isin``, ``mainTid``, ``mic``,
            ``operatingMic``, ``ortexCid``, ``ortexSid``, ``ortexTid``, ``shareClassFigi``, ``ticker``,
            ``tidCurrency``.
        """
        return self._call(
            "GET",
            "dtc/",
            params={
                "index": index,
                "universe": universe,
                "date": date_param(date),
                "page": page,
                "page_size": page_size,
            },
        )

    def esma_positions(
        self,
        *,
        index: str | None = None,
        universe: str | None = None,
        date: DateLike | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """ESMA Positions.

        This API returns data for multiple stocks - every constituent of a market index, or of one of your own
        universes - for the specified date.

        Every publicly disclosed short position open on the date in the selected listings, one row per holder
        per listing.

        Under the European short-selling regime, a holder whose net short position in a company reaches 0.5%
        of its issued share capital must disclose it publicly, and disclose again at every 0.1% step until it
        falls back below 0.5%. These are those public disclosures, one row per holder per position - disclosed
        figures, not a model, and not the ORTEX short-interest estimate.

        Positions below the 0.5% threshold are never disclosed, so the sum of these positions is a floor on
        the short interest in a stock, not the total.

        Since 13 July 2026 the UK regulator publishes a single aggregated net short position per issuer
        instead of per-holder positions; UK listings therefore show one "All Holders (Aggregate)" position.

        ``GET /api/v11/bulk/short/esma_positions/``. Charged per page. Plans: quant, developer.

        Args:
            index: The ORTEX index identifier used by this endpoint. Return one row per constituent of this
                market index, as of the requested date. Pick one from the examples, or type another ORTEX
                index identifier; the full list, with each index's name, country and constituent count, is GET
                /api/v11/reference/indices/list/. Matching ignores case, so `us500` and `US500` are the same
                index. Supply exactly one of 'index' or 'universe' - sending both, or neither, returns 400
                invalidSelection. An unrecognized index identifier returns 404 indexNotFound. Membership is
                point-in-time: a date before the index's membership history starts returns an empty page with
                emptyReason requestedRangeOutsideAvailableData, never today's constituents. Examples:
                ``ASIA``, ``DE40``, ``DK25``, ``EU50``, ``EU600``, ``EUROPE``, ``FI25``, ``FR40``, ``JP225``,
                ``LATINAMERICA``, ``NORTHAMERICA``, ``SH50``, ``STOXX600``, ``UK100``, ``US100``, ``US1000``,
                ``US2000``, ``US30``, ``US3000``, ``US500``, ``WORLD``.
            universe: Return one row per constituent of one of your own universes, matched case-insensitively
                by name. Supply exactly one of 'index' or 'universe' - sending both, or neither, returns 400
                invalidSelection. A name you do not own, or that does not exist, returns 404 universeNotFound.
                On a Quant key, a universe holding more than 250 constituents returns 409
                universeSizeExceeded; nothing in it is changed. Manage your universes at /api/v11/universes/.
            date: The single date to return data for (defaults to the latest available). Format: YYYY-MM-DD.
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
            An ``OrtexResponse`` whose rows carry ``companyName``, ``date``, ``exchangeCountry``,
            ``exchangeSymbol``, ``figi``, ``holder``, ``isin``, ``mainTid``, ``mic``, ``operatingMic``,
            ``ortexCid``, ``ortexSid``, ``ortexTid``, ``positionEndDate``, ``positionStartDate``,
            ``publishedDate``, ``shareClassFigi``, ``shortInterestPc``, ``ticker``, ``tidCurrency``.
        """
        return self._call(
            "GET",
            "esma_positions/",
            params={
                "index": index,
                "universe": universe,
                "date": date_param(date),
                "page": page,
                "page_size": page_size,
            },
        )

    def ftd(
        self,
        *,
        index: str | None = None,
        universe: str | None = None,
        date: DateLike | None = None,
        split_adjusted: bool | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """Fails to Deliver.

        Fails to deliver (FTDs) are shares sold that the seller did not deliver to the buyer by the settlement
        date. The SEC publishes them for US-listed securities twice a month, roughly two weeks after each
        half-month closes, back to 2004. Persistent or rising fails can point to settlement stress,
        hard-to-borrow stock or aggressive short selling.

        This API returns data for multiple stocks - every constituent of a market index, or of one of your own
        universes - for the specified date.

        A snapshot reports the latest settlement date that was published on or before the requested date
        (today if omitted), and every row's date says which settlement date that is. Shares and price are
        split-adjusted to today's terms by default; pass split_adjusted=false for them as reported.

        Inside the period the SEC files cover, a trading day with no reported fails is returned as zero,
        because the files list every security with reportable fails. Outside that period nothing is returned.
        Before 16 September 2008 the SEC reported only fails of 10,000 shares or more, so a zero before then
        means below that threshold.

        US listings only: an index or universe that mixes US and non-US listings returns its US listings, and
        one with no US listings is rejected with a message saying so.

        ``GET /api/v11/bulk/short/ftd/``. Not charged. Plans: quant, developer.

        Args:
            index: The ORTEX index identifier used by this endpoint. Return one row per constituent of this
                market index, as of the requested date. Pick one from the examples, or type another ORTEX
                index identifier; the full list, with each index's name, country and constituent count, is GET
                /api/v11/reference/indices/list/. Matching ignores case, so `us500` and `US500` are the same
                index. Supply exactly one of 'index' or 'universe' - sending both, or neither, returns 400
                invalidSelection. An unrecognized index identifier returns 404 indexNotFound. Membership is
                point-in-time: a date before the index's membership history starts returns an empty page with
                emptyReason requestedRangeOutsideAvailableData, never today's constituents. Examples:
                ``ASIA``, ``DE40``, ``DK25``, ``EU50``, ``EU600``, ``EUROPE``, ``FI25``, ``FR40``, ``JP225``,
                ``LATINAMERICA``, ``NORTHAMERICA``, ``SH50``, ``STOXX600``, ``UK100``, ``US100``, ``US1000``,
                ``US2000``, ``US30``, ``US3000``, ``US500``, ``WORLD``.
            universe: Return one row per constituent of one of your own universes, matched case-insensitively
                by name. Supply exactly one of 'index' or 'universe' - sending both, or neither, returns 400
                invalidSelection. A name you do not own, or that does not exist, returns 404 universeNotFound.
                On a Quant key, a universe holding more than 250 constituents returns 409
                universeSizeExceeded; nothing in it is changed. Manage your universes at /api/v11/universes/.
            date: The single date to return data for (defaults to the latest available). Format: YYYY-MM-DD.
            split_adjusted: Whether share counts - and, on the closing-prices endpoints, prices and volumes -
                are adjusted to today's terms (default) or returned as-was on the data date. Pass false for
                unadjusted (as-was) values.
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
            An ``OrtexResponse`` whose rows carry ``companyName``, ``date``, ``exchangeCountry``,
            ``exchangeSymbol``, ``figi``, ``ftdPctFreeFloat``, ``ftdShares``, ``ftdValueUsd``, ``isin``,
            ``mainTid``, ``mic``, ``operatingMic``, ``ortexCid``, ``ortexSid``, ``ortexTid``, ``price``,
            ``publishedDate``, ``shareClassFigi``, ``ticker``, ``tidCurrency``.
        """
        return self._call(
            "GET",
            "ftd/",
            params={
                "index": index,
                "universe": universe,
                "date": date_param(date),
                "split_adjusted": split_adjusted,
                "page": page,
                "page_size": page_size,
            },
            metered=False,
        )

    def official_short_interest(
        self,
        *,
        index: str | None = None,
        universe: str | None = None,
        date: DateLike | None = None,
        split_adjusted: bool | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """Official Short Interest.

        This API returns data for multiple stocks - every constituent of a market index, or of one of your own
        universes - for the specified date.

        The official short-interest figure in force on the date for every constituent, across every reporting
        market at once.

        Official short interest is the short position reported by the exchange or regulator for a settlement
        date - FINRA in the United States, and the equivalent official feeds for Canada, Australia and Hong
        Kong. It is a disclosed figure, not a model.

        It is not the ORTEX short-interest estimate served by the Short Interest endpoint. The estimate is
        daily and current; the official figure is published only on the market's reporting schedule (twice a
        month in the United States and Canada) and reaches the public roughly a week or more after the
        settlement date it describes. The two routinely differ, and a gap between them is information, not an
        error.

        ``GET /api/v11/bulk/short/official_short_interest/``. Charged per page. Plans: quant, developer.

        Args:
            index: The ORTEX index identifier used by this endpoint. Return one row per constituent of this
                market index, as of the requested date. Pick one from the examples, or type another ORTEX
                index identifier; the full list, with each index's name, country and constituent count, is GET
                /api/v11/reference/indices/list/. Matching ignores case, so `us500` and `US500` are the same
                index. Supply exactly one of 'index' or 'universe' - sending both, or neither, returns 400
                invalidSelection. An unrecognized index identifier returns 404 indexNotFound. Membership is
                point-in-time: a date before the index's membership history starts returns an empty page with
                emptyReason requestedRangeOutsideAvailableData, never today's constituents. Examples:
                ``ASIA``, ``DE40``, ``DK25``, ``EU50``, ``EU600``, ``EUROPE``, ``FI25``, ``FR40``, ``JP225``,
                ``LATINAMERICA``, ``NORTHAMERICA``, ``SH50``, ``STOXX600``, ``UK100``, ``US100``, ``US1000``,
                ``US2000``, ``US30``, ``US3000``, ``US500``, ``WORLD``.
            universe: Return one row per constituent of one of your own universes, matched case-insensitively
                by name. Supply exactly one of 'index' or 'universe' - sending both, or neither, returns 400
                invalidSelection. A name you do not own, or that does not exist, returns 404 universeNotFound.
                On a Quant key, a universe holding more than 250 constituents returns 409
                universeSizeExceeded; nothing in it is changed. Manage your universes at /api/v11/universes/.
            date: The single date to return data for (defaults to the latest available). Format: YYYY-MM-DD.
            split_adjusted: Whether share counts - and, on the closing-prices endpoints, prices and volumes -
                are adjusted to today's terms (default) or returned as-was on the data date. Pass false for
                unadjusted (as-was) values.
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
            An ``OrtexResponse`` whose rows carry ``companyName``, ``date``, ``exchangeCountry``,
            ``exchangeSymbol``, ``figi``, ``isin``, ``mainTid``, ``mic``, ``officialAvgDailyVolume``,
            ``officialDaysToCover``, ``officialSiShares``, ``operatingMic``, ``ortexCid``, ``ortexSid``,
            ``ortexTid``, ``publishedDate``, ``settlementDate``, ``shareClassFigi``, ``ticker``,
            ``tidCurrency``.
        """
        return self._call(
            "GET",
            "official_short_interest/",
            params={
                "index": index,
                "universe": universe,
                "date": date_param(date),
                "split_adjusted": split_adjusted,
                "page": page,
                "page_size": page_size,
            },
        )

    def short_interest(
        self,
        *,
        index: str | None = None,
        universe: str | None = None,
        date: DateLike | None = None,
        split_adjusted: bool | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """Short Interest.

        API to retrieve short interest for a group of stocks on a single date.

        This API returns data for multiple stocks - every constituent of a market index, or of one of your own
        universes - for the specified date.

        One row is returned per stock, carrying its identifiers alongside the short-interest measures - the
        raw number of shares estimated to be shorted, the short-interest percentage of free float, and the USD
        value of the estimated short position. The ORTEX Short Score has its own bulk endpoint.

        ``GET /api/v11/bulk/short/short_interest/``. Charged per page. Plans: quant, developer.

        Args:
            index: The ORTEX index identifier used by this endpoint. Return one row per constituent of this
                market index, as of the requested date. Pick one from the examples, or type another ORTEX
                index identifier; the full list, with each index's name, country and constituent count, is GET
                /api/v11/reference/indices/list/. Matching ignores case, so `us500` and `US500` are the same
                index. Supply exactly one of 'index' or 'universe' - sending both, or neither, returns 400
                invalidSelection. An unrecognized index identifier returns 404 indexNotFound. Membership is
                point-in-time: a date before the index's membership history starts returns an empty page with
                emptyReason requestedRangeOutsideAvailableData, never today's constituents. Examples:
                ``ASIA``, ``DE40``, ``DK25``, ``EU50``, ``EU600``, ``EUROPE``, ``FI25``, ``FR40``, ``JP225``,
                ``LATINAMERICA``, ``NORTHAMERICA``, ``SH50``, ``STOXX600``, ``UK100``, ``US100``, ``US1000``,
                ``US2000``, ``US30``, ``US3000``, ``US500``, ``WORLD``.
            universe: Return one row per constituent of one of your own universes, matched case-insensitively
                by name. Supply exactly one of 'index' or 'universe' - sending both, or neither, returns 400
                invalidSelection. A name you do not own, or that does not exist, returns 404 universeNotFound.
                On a Quant key, a universe holding more than 250 constituents returns 409
                universeSizeExceeded; nothing in it is changed. Manage your universes at /api/v11/universes/.
            date: The single date to return data for (defaults to the latest available). Format: YYYY-MM-DD.
            split_adjusted: Whether share counts - and, on the closing-prices endpoints, prices and volumes -
                are adjusted to today's terms (default) or returned as-was on the data date. Pass false for
                unadjusted (as-was) values.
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
            An ``OrtexResponse`` whose rows carry ``companyName``, ``date``, ``exchangeCountry``,
            ``exchangeSymbol``, ``figi``, ``isin``, ``mainTid``, ``mic``, ``operatingMic``, ``ortexCid``,
            ``ortexSid``, ``ortexTid``, ``shareClassFigi``, ``siPctFreeFloat``, ``siShares``, ``siValueUsd``,
            ``ticker``, ``tidCurrency``.
        """
        return self._call(
            "GET",
            "short_interest/",
            params={
                "index": index,
                "universe": universe,
                "date": date_param(date),
                "split_adjusted": split_adjusted,
                "page": page,
                "page_size": page_size,
            },
        )

    def short_score(
        self,
        *,
        index: str | None = None,
        universe: str | None = None,
        date: DateLike | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """Short Score.

        Unlock a detailed view of the short score for securities. This endpoint provides ORTEX's proprietary
        composite score (0-100), offering rich and actionable insights into relative short-selling pressure
        and a clear perspective on market dynamics and investor positioning.

        This API returns data for multiple stocks - every constituent of a market index, or of one of your own
        universes - for the specified date.

        ``GET /api/v11/bulk/short/short_score/``. Charged per page. Plans: quant, developer.

        Args:
            index: The ORTEX index identifier used by this endpoint. Return one row per constituent of this
                market index, as of the requested date. Pick one from the examples, or type another ORTEX
                index identifier; the full list, with each index's name, country and constituent count, is GET
                /api/v11/reference/indices/list/. Matching ignores case, so `us500` and `US500` are the same
                index. Supply exactly one of 'index' or 'universe' - sending both, or neither, returns 400
                invalidSelection. An unrecognized index identifier returns 404 indexNotFound. Membership is
                point-in-time: a date before the index's membership history starts returns an empty page with
                emptyReason requestedRangeOutsideAvailableData, never today's constituents. Examples:
                ``ASIA``, ``DE40``, ``DK25``, ``EU50``, ``EU600``, ``EUROPE``, ``FI25``, ``FR40``, ``JP225``,
                ``LATINAMERICA``, ``NORTHAMERICA``, ``SH50``, ``STOXX600``, ``UK100``, ``US100``, ``US1000``,
                ``US2000``, ``US30``, ``US3000``, ``US500``, ``WORLD``.
            universe: Return one row per constituent of one of your own universes, matched case-insensitively
                by name. Supply exactly one of 'index' or 'universe' - sending both, or neither, returns 400
                invalidSelection. A name you do not own, or that does not exist, returns 404 universeNotFound.
                On a Quant key, a universe holding more than 250 constituents returns 409
                universeSizeExceeded; nothing in it is changed. Manage your universes at /api/v11/universes/.
            date: The single date to return data for (defaults to the latest available). Format: YYYY-MM-DD.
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
            An ``OrtexResponse`` whose rows carry ``companyName``, ``date``, ``exchangeCountry``,
            ``exchangeSymbol``, ``figi``, ``isin``, ``mainTid``, ``mic``, ``operatingMic``, ``ortexCid``,
            ``ortexSid``, ``ortexTid``, ``shareClassFigi``, ``shortScore``, ``ticker``, ``tidCurrency``.
        """
        return self._call(
            "GET",
            "short_score/",
            params={
                "index": index,
                "universe": universe,
                "date": date_param(date),
                "page": page,
                "page_size": page_size,
            },
        )

    def threshold_list(
        self,
        *,
        index: str | None = None,
        universe: str | None = None,
        date: DateLike | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """Reg SHO Threshold List.

        A security goes on a Reg SHO threshold list when fails to deliver in it stay large (at least 10,000
        shares and 0.5% of shares outstanding) for five consecutive settlement days. US venues publish their
        lists every trading evening. A long stay on the list signals persistent settlement stress, and after
        13 consecutive settlement days Reg SHO requires brokers to close out the fails.

        This API returns data for multiple stocks - every constituent of a market index, or of one of your own
        universes - for the specified date.

        A snapshot reports the latest list dated on or before the requested date (today if omitted), and every
        row's date says which list that is.

        Consecutive days counts the list dates in a row, up to and including this one, that the listing was on
        the list, including days before your window. It is zero when the listing is off the list.

        US listings only: an index or universe that mixes US and non-US listings returns its US listings, and
        one with no US listings is rejected with a message saying so.

        ``GET /api/v11/bulk/short/threshold_list/``. Not charged. Plans: quant, developer.

        Args:
            index: The ORTEX index identifier used by this endpoint. Return one row per constituent of this
                market index, as of the requested date. Pick one from the examples, or type another ORTEX
                index identifier; the full list, with each index's name, country and constituent count, is GET
                /api/v11/reference/indices/list/. Matching ignores case, so `us500` and `US500` are the same
                index. Supply exactly one of 'index' or 'universe' - sending both, or neither, returns 400
                invalidSelection. An unrecognized index identifier returns 404 indexNotFound. Membership is
                point-in-time: a date before the index's membership history starts returns an empty page with
                emptyReason requestedRangeOutsideAvailableData, never today's constituents. Examples:
                ``ASIA``, ``DE40``, ``DK25``, ``EU50``, ``EU600``, ``EUROPE``, ``FI25``, ``FR40``, ``JP225``,
                ``LATINAMERICA``, ``NORTHAMERICA``, ``SH50``, ``STOXX600``, ``UK100``, ``US100``, ``US1000``,
                ``US2000``, ``US30``, ``US3000``, ``US500``, ``WORLD``.
            universe: Return one row per constituent of one of your own universes, matched case-insensitively
                by name. Supply exactly one of 'index' or 'universe' - sending both, or neither, returns 400
                invalidSelection. A name you do not own, or that does not exist, returns 404 universeNotFound.
                On a Quant key, a universe holding more than 250 constituents returns 409
                universeSizeExceeded; nothing in it is changed. Manage your universes at /api/v11/universes/.
            date: The single date to return data for (defaults to the latest available). Format: YYYY-MM-DD.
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
            An ``OrtexResponse`` whose rows carry ``companyName``, ``consecutiveDaysOnList``, ``date``,
            ``exchangeCountry``, ``exchangeSymbol``, ``figi``, ``isin``, ``mainTid``, ``mic``,
            ``onThresholdList``, ``operatingMic``, ``ortexCid``, ``ortexSid``, ``ortexTid``,
            ``publishedDate``, ``shareClassFigi``, ``ticker``, ``tidCurrency``.
        """
        return self._call(
            "GET",
            "threshold_list/",
            params={
                "index": index,
                "universe": universe,
                "date": date_param(date),
                "page": page,
                "page_size": page_size,
            },
            metered=False,
        )


class BulkVolatility(Resource):
    """``/api/v11/bulk/volatility/``."""

    def historic(
        self,
        *,
        index: str | None = None,
        universe: str | None = None,
        date: DateLike | None = None,
        adjust_for_split: bool | None = None,
        adjust_for_dividend: bool | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """Historic Volatility.

        Historic volatility for a group of stocks on a single date.

        This API returns data for multiple stocks - every constituent of a market index, or of one of your own
        universes - for the specified date.

        One row is returned per stock, carrying its identifiers alongside its six volatility windows as of the
        latest stored reading on or before the requested date (today when date is omitted); the row's date is
        that reading's date.

        Track how much a stock has actually been moving, day by day. Historic volatility - also called
        realized volatility - is the annualized standard deviation of daily logarithmic returns over a
        trailing window of trading days, quoted in percent.

        Six windows are returned on every row, from 5 trading days out to 90. The short windows react within
        days of a move and are the ones to compare against short-dated implied volatility; the long windows
        say whether that reading is unusual for the stock. Because a 5-day window holds only five returns it
        is expected to be spiky - that responsiveness is the point of it, not noise in the data.

        ``GET /api/v11/bulk/volatility/historic/``. Charged per page. Plans: quant, developer.

        Args:
            index: The ORTEX index identifier used by this endpoint. Return one row per constituent of this
                market index, as of the requested date. Pick one from the examples, or type another ORTEX
                index identifier; the full list, with each index's name, country and constituent count, is GET
                /api/v11/reference/indices/list/. Matching ignores case, so `us500` and `US500` are the same
                index. Supply exactly one of 'index' or 'universe' - sending both, or neither, returns 400
                invalidSelection. An unrecognized index identifier returns 404 indexNotFound. Membership is
                point-in-time: a date before the index's membership history starts returns an empty page with
                emptyReason requestedRangeOutsideAvailableData, never today's constituents. Examples:
                ``ASIA``, ``DE40``, ``DK25``, ``EU50``, ``EU600``, ``EUROPE``, ``FI25``, ``FR40``, ``JP225``,
                ``LATINAMERICA``, ``NORTHAMERICA``, ``SH50``, ``STOXX600``, ``UK100``, ``US100``, ``US1000``,
                ``US2000``, ``US30``, ``US3000``, ``US500``, ``WORLD``.
            universe: Return one row per constituent of one of your own universes, matched case-insensitively
                by name. Supply exactly one of 'index' or 'universe' - sending both, or neither, returns 400
                invalidSelection. A name you do not own, or that does not exist, returns 404 universeNotFound.
                On a Quant key, a universe holding more than 250 constituents returns 409
                universeSizeExceeded; nothing in it is changed. Manage your universes at /api/v11/universes/.
            date: The single date to return data for (defaults to the latest available). Format: YYYY-MM-DD.
            adjust_for_split: Whether prices are adjusted for share splits before the volatility is measured.
                Defaults to true, and should normally stay there: on an unadjusted series a 1:10 split is a
                -90% one-day return, which inside a 5-day window prints a volatility in the hundreds of
                percent for a week. Pass false only if you specifically want volatility as the prices actually
                traded.
            adjust_for_dividend: Whether prices are adjusted for dividends before the volatility is measured,
                giving total-return volatility. Defaults to false, which is what every volatility vendor
                quotes and the basis that lines up with implied volatility, because options are struck on
                price rather than total return. Affects only windows containing an ex-dividend date.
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
            An ``OrtexResponse`` whose rows carry ``companyName``, ``date``, ``exchangeCountry``,
            ``exchangeSymbol``, ``figi``, ``hv10d``, ``hv20d``, ``hv30d``, ``hv5d``, ``hv60d``, ``hv90d``,
            ``isin``, ``mainTid``, ``mic``, ``operatingMic``, ``ortexCid``, ``ortexSid``, ``ortexTid``,
            ``shareClassFigi``, ``ticker``, ``tidCurrency``.
        """
        return self._call(
            "GET",
            "historic/",
            params={
                "index": index,
                "universe": universe,
                "date": date_param(date),
                "adjust_for_split": adjust_for_split,
                "adjust_for_dividend": adjust_for_dividend,
                "page": page,
                "page_size": page_size,
            },
        )

    def implied(
        self,
        *,
        index: str | None = None,
        universe: str | None = None,
        date: DateLike | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """Implied Volatility.

        Implied volatility and skew for a group of stocks on a single date.

        This API returns data for multiple stocks - every constituent of a market index, or of one of your own
        universes - for the specified date.

        One row is returned per US-listed stock with listed options, carrying its identifiers alongside its
        readings as of the latest processed trading day on or before the requested date (today when date is
        omitted); the row's date is that trading day.

        Track what the options market expects a stock to do. Implied volatility is the volatility that, put
        into an option pricing model, reproduces the market price of the stock's listed options. It is
        annualized and quoted in percent, so it compares directly with historic (realized) volatility.

        Every row carries at-the-money implied volatility at three constant maturities (30, 60 and 90 calendar
        days) and four readings of the 30-day smile: the 25-delta put and call volatilities, their difference
        (the 25-delta skew), and the volatility at strikes of 90% and 110% of the stock price.

        ``GET /api/v11/bulk/volatility/implied/``. Charged per page. Plans: quant, developer. Requires the
        options add-on.

        Args:
            index: The ORTEX index identifier used by this endpoint. Return one row per constituent of this
                market index, as of the requested date. Pick one from the examples, or type another ORTEX
                index identifier; the full list, with each index's name, country and constituent count, is GET
                /api/v11/reference/indices/list/. Matching ignores case, so `us500` and `US500` are the same
                index. Supply exactly one of 'index' or 'universe' - sending both, or neither, returns 400
                invalidSelection. An unrecognized index identifier returns 404 indexNotFound. Membership is
                point-in-time: a date before the index's membership history starts returns an empty page with
                emptyReason requestedRangeOutsideAvailableData, never today's constituents. Examples:
                ``ASIA``, ``DE40``, ``DK25``, ``EU50``, ``EU600``, ``EUROPE``, ``FI25``, ``FR40``, ``JP225``,
                ``LATINAMERICA``, ``NORTHAMERICA``, ``SH50``, ``STOXX600``, ``UK100``, ``US100``, ``US1000``,
                ``US2000``, ``US30``, ``US3000``, ``US500``, ``WORLD``.
            universe: Return one row per constituent of one of your own universes, matched case-insensitively
                by name. Supply exactly one of 'index' or 'universe' - sending both, or neither, returns 400
                invalidSelection. A name you do not own, or that does not exist, returns 404 universeNotFound.
                On a Quant key, a universe holding more than 250 constituents returns 409
                universeSizeExceeded; nothing in it is changed. Manage your universes at /api/v11/universes/.
            date: The single date to return data for (defaults to the latest available). Format: YYYY-MM-DD.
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
            An ``OrtexResponse`` whose rows carry ``companyName``, ``date``, ``exchangeCountry``,
            ``exchangeSymbol``, ``figi``, ``isin``, ``iv110Moneyness30d``, ``iv30d``, ``iv60d``,
            ``iv90Moneyness30d``, ``iv90d``, ``ivCall25d30d``, ``ivPut25d30d``, ``mainTid``, ``mic``,
            ``operatingMic``, ``ortexCid``, ``ortexSid``, ``ortexTid``, ``shareClassFigi``, ``skew25d30d``,
            ``ticker``, ``tidCurrency``.
        """
        return self._call(
            "GET",
            "implied/",
            params={
                "index": index,
                "universe": universe,
                "date": date_param(date),
                "page": page,
                "page_size": page_size,
            },
        )


class BulkVolume(Resource):
    """``/api/v11/bulk/volume/``."""

    def average(
        self,
        *,
        index: str | None = None,
        universe: str | None = None,
        date: DateLike | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """Average Volume.

        Average traded volume for a whole stock set on a single date: for every constituent of the requested
        index or universe, the volume traded on that date and the trailing average daily volume over two short
        windows.

        This API returns data for multiple stocks - every constituent of a market index, or of one of your own
        universes - for the specified date.

        The windows count trading sessions, not calendar days. A 5-day average is the mean of the last five
        sessions the instrument actually traded, so a week containing a market holiday still averages five
        real sessions rather than four sessions and a gap. This is the convention volume vendors quote average
        daily volume on, and it is what makes the figure comparable across markets whose holiday calendars
        differ.

        A weekend, a market holiday, or a date ahead of the latest fill resolves back to the most recent date
        that carries data, so a request never returns an empty response merely because the market was shut.

        ``GET /api/v11/bulk/volume/average/``. Charged per page. Plans: quant, developer.

        Args:
            index: The ORTEX index identifier used by this endpoint. Return one row per constituent of this
                market index, as of the requested date. Pick one from the examples, or type another ORTEX
                index identifier; the full list, with each index's name, country and constituent count, is GET
                /api/v11/reference/indices/list/. Matching ignores case, so `us500` and `US500` are the same
                index. Supply exactly one of 'index' or 'universe' - sending both, or neither, returns 400
                invalidSelection. An unrecognized index identifier returns 404 indexNotFound. Membership is
                point-in-time: a date before the index's membership history starts returns an empty page with
                emptyReason requestedRangeOutsideAvailableData, never today's constituents. Examples:
                ``ASIA``, ``DE40``, ``DK25``, ``EU50``, ``EU600``, ``EUROPE``, ``FI25``, ``FR40``, ``JP225``,
                ``LATINAMERICA``, ``NORTHAMERICA``, ``SH50``, ``STOXX600``, ``UK100``, ``US100``, ``US1000``,
                ``US2000``, ``US30``, ``US3000``, ``US500``, ``WORLD``.
            universe: Return one row per constituent of one of your own universes, matched case-insensitively
                by name. Supply exactly one of 'index' or 'universe' - sending both, or neither, returns 400
                invalidSelection. A name you do not own, or that does not exist, returns 404 universeNotFound.
                On a Quant key, a universe holding more than 250 constituents returns 409
                universeSizeExceeded; nothing in it is changed. Manage your universes at /api/v11/universes/.
            date: The single date to return data for (defaults to the latest available). Format: YYYY-MM-DD.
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
            An ``OrtexResponse`` whose rows carry ``avgVolume10d``, ``avgVolume5d``, ``companyName``,
            ``date``, ``exchangeCountry``, ``exchangeSymbol``, ``figi``, ``isin``, ``mainTid``, ``mic``,
            ``operatingMic``, ``ortexCid``, ``ortexSid``, ``ortexTid``, ``shareClassFigi``, ``ticker``,
            ``tidCurrency``, ``volume``.
        """
        return self._call(
            "GET",
            "average/",
            params={
                "index": index,
                "universe": universe,
                "date": date_param(date),
                "page": page,
                "page_size": page_size,
            },
        )
