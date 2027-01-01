"""Generated from the vendored v11 specs by tools/generate.py. Do not edit; regenerate instead."""

from __future__ import annotations

from typing import TYPE_CHECKING, Literal

from ortex._core.params import DateLike, DateTimeLike, date_param, datetime_param
from ortex._core.resource import Resource

if TYPE_CHECKING:
    from ortex._core.client import Ortex
    from ortex._core.response import OrtexResponse


class Bulk(Resource):
    """``/api/v11/enterprise/bulk/``."""

    def __init__(self, client: Ortex) -> None:
        super().__init__(client, "enterprise/bulk/")

    @property
    def activist(self) -> BulkActivist:
        """The ``activist`` endpoints.

        ``/api/v11/enterprise/bulk/activist/``.
        """
        return BulkActivist(self._client, self._path + "activist/")

    @property
    def altdata(self) -> BulkAltdata:
        """The ``altdata`` endpoints.

        ``/api/v11/enterprise/bulk/altdata/``.
        """
        return BulkAltdata(self._client, self._path + "altdata/")

    @property
    def bonds(self) -> BulkBonds:
        """The ``bonds`` endpoints.

        ``/api/v11/enterprise/bulk/bonds/``.
        """
        return BulkBonds(self._client, self._path + "bonds/")

    @property
    def buybacks(self) -> BulkBuybacks:
        """The ``buybacks`` endpoints.

        ``/api/v11/enterprise/bulk/buybacks/``.
        """
        return BulkBuybacks(self._client, self._path + "buybacks/")

    @property
    def corporate_actions(self) -> BulkCorporateActions:
        """The ``corporate_actions`` endpoints.

        ``/api/v11/enterprise/bulk/corporate_actions/``.
        """
        return BulkCorporateActions(self._client, self._path + "corporate_actions/")

    @property
    def dividends(self) -> BulkDividends:
        """The ``dividends`` endpoints.

        ``/api/v11/enterprise/bulk/dividends/``.
        """
        return BulkDividends(self._client, self._path + "dividends/")

    @property
    def estimates(self) -> BulkEstimates:
        """The ``estimates`` endpoints.

        ``/api/v11/enterprise/bulk/estimates/``.
        """
        return BulkEstimates(self._client, self._path + "estimates/")

    @property
    def etf(self) -> BulkEtf:
        """The ``etf`` endpoints.

        ``/api/v11/enterprise/bulk/etf/``.
        """
        return BulkEtf(self._client, self._path + "etf/")

    @property
    def events(self) -> BulkEvents:
        """The ``events`` endpoints.

        ``/api/v11/enterprise/bulk/events/``.
        """
        return BulkEvents(self._client, self._path + "events/")

    @property
    def index_rebalance(self) -> BulkIndexRebalance:
        """The ``index_rebalance`` endpoints.

        ``/api/v11/enterprise/bulk/index_rebalance/``.
        """
        return BulkIndexRebalance(self._client, self._path + "index_rebalance/")

    @property
    def indices(self) -> BulkIndices:
        """The ``indices`` endpoints.

        ``/api/v11/enterprise/bulk/indices/``.
        """
        return BulkIndices(self._client, self._path + "indices/")

    @property
    def insiders(self) -> BulkInsiders:
        """The ``insiders`` endpoints.

        ``/api/v11/enterprise/bulk/insiders/``.
        """
        return BulkInsiders(self._client, self._path + "insiders/")

    @property
    def market_intelligence(self) -> BulkMarketIntelligence:
        """The ``market_intelligence`` endpoints.

        ``/api/v11/enterprise/bulk/market_intelligence/``.
        """
        return BulkMarketIntelligence(self._client, self._path + "market_intelligence/")

    @property
    def options(self) -> BulkOptions:
        """The ``options`` endpoints.

        ``/api/v11/enterprise/bulk/options/``.
        """
        return BulkOptions(self._client, self._path + "options/")

    @property
    def reference(self) -> BulkReference:
        """The ``reference`` endpoints.

        ``/api/v11/enterprise/bulk/reference/``.
        """
        return BulkReference(self._client, self._path + "reference/")

    @property
    def scores(self) -> BulkScores:
        """The ``scores`` endpoints.

        ``/api/v11/enterprise/bulk/scores/``.
        """
        return BulkScores(self._client, self._path + "scores/")

    @property
    def short(self) -> BulkShort:
        """The ``short`` endpoints.

        ``/api/v11/enterprise/bulk/short/``.
        """
        return BulkShort(self._client, self._path + "short/")

    @property
    def volatility(self) -> BulkVolatility:
        """The ``volatility`` endpoints.

        ``/api/v11/enterprise/bulk/volatility/``.
        """
        return BulkVolatility(self._client, self._path + "volatility/")

    @property
    def volume(self) -> BulkVolume:
        """The ``volume`` endpoints.

        ``/api/v11/enterprise/bulk/volume/``.
        """
        return BulkVolume(self._client, self._path + "volume/")


class BulkActivist(Resource):
    """``/api/v11/enterprise/bulk/activist/``."""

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

        Built for enterprise consumers: the response is uncharged (no credits). Every row carries the public
        ORTEX ids of the subject company's listing, for joining onto every other ORTEX dataset.

        ``GET /api/v11/enterprise/bulk/activist/filer_history/``. Not charged. Plans: enterprise.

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
            metered=False,
        )

    def filings(
        self,
        *,
        from_date: DateLike,
        region: str | None = None,
        to_date: DateLike | None = None,
        filing_type: str | None = None,
        filer_kind: str | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """Activist filings.

        Region-wide SEC Schedule 13D and 13G ownership filings over a filed-date window - the same rows as the
        activist filings feed, restricted to the subject companies listed in the requested region.

        Built for enterprise consumers: the response is uncharged (no credits), and every row carries the full
        instrument-identity block for the subject company's listing, so it can be joined straight onto your
        own security master.

        ``GET /api/v11/enterprise/bulk/activist/filings/``. Not charged. Plans: enterprise.

        Args:
            from_date: Inclusive start of the returned date window. Format: YYYY-MM-DD.
            region: Which instruments to return: a region name, a two-character ISO-2 country code, or "ALL"
                for the whole covered universe. Defaults to "US". An unrecognized value returns 400
                invalidRegion.
            to_date: Inclusive end of the returned date window (defaults to today). Format: YYYY-MM-DD.
            filing_type: Schedule type. Amendments carry the /A suffix. A 13G-to-13D conversion is 13G>13D;
                rows show it as 13G→13D, and either spelling is accepted. Case-insensitive, and a leading
                "Schedule " is accepted (Schedule 13D matches 13D).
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
            An ``OrtexResponse`` whose rows carry ``company``, ``eventDate``, ``exchange``,
            ``exchangeCountry``, ``figi``, ``filedDate``, ``filerCik``, ``filerImageUrl``, ``filerKind``,
            ``filerName``, ``filingType``, ``isin``, ``mainTid``, ``mic``, ``operatingMic``, ``ortexCid``,
            ``ortexSid``, ``ortexTid``, ``percentChange``, ``percentOfClass``, ``secUrl``, ``shareClassFigi``,
            ``sharesOwned``, ``ticker``, ``tidCurrency``.
        """
        return self._call(
            "GET",
            "filings/",
            params={
                "from_date": date_param(from_date),
                "region": region,
                "to_date": date_param(to_date),
                "filing_type": filing_type,
                "filer_kind": filer_kind,
                "page": page,
                "page_size": page_size,
            },
            metered=False,
        )


class BulkAltdata(Resource):
    """``/api/v11/enterprise/bulk/altdata/``."""

    def ai_compute_capacity(
        self,
        *,
        region: str | None = None,
        market: str | None = None,
        date: DateLike | None = None,
        series: str | None = None,
        source: str | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """AI compute capacity: GPU clusters, chip sales and data centers: snapshot.

        AI compute capacity: GPU clusters, chip sales and data centers, for every covered company in a region,
        as it was known on one date. One request replaces a per-ticker fan-out over the AI Compute Capacity
        dataset: each row is one company's latest published reading of one series for one entity it is
        reported under (a marque, a trial, a plant - named in ``entityRef``), with its ORTEX company id beside
        it. A company reported under several entities has one row per entity.

        Built for enterprise consumers: uncharged, and every row joins onto the rest of ORTEX on ``ortexCid``.

        ``GET /api/v11/enterprise/bulk/altdata/ai_compute_capacity/``. Not charged. Plans: enterprise.

        Args:
            region: Which instruments to return: a region name, a two-character ISO-2 country code, or "ALL"
                for the whole covered universe. Defaults to "US". An unrecognized value returns 400
                invalidRegion.
            market: Restrict the response to one market. Case-insensitive. This endpoint covers: `GLOBAL`.
                Omit it to receive every market at once - the rows carry their own `market`, so one request is
                enough to chart all of them. An unrecognized value returns `400 invalidMarket` naming the
                accepted set.
            date: The single date to return data for (defaults to the latest available). Format: YYYY-MM-DD.
            series: Restrict the response to one measure within this dataset. Case-insensitive. Carried here:
                `chip_sales_h100_equivalents`, `chip_sales_units`, `chip_sales_value`,
                `chip_stock_h100_equivalents`, `chip_stock_units`, `cluster_h100_equivalents`,
                `cluster_count`, `data_center_power`, `data_center_h100_equivalents`,
                `data_center_capital_cost`. Omit it to receive every measure. A slug is unique within a
                publisher rather than globally, so where several publishers in this dataset use the same one,
                pair it with `market` or `source` - an ambiguous slug returns `400 invalidSeries` naming the
                alternatives rather than guessing which country you meant.
            source: Restrict the response to one publisher. Case-insensitive. Feeding this endpoint:
                `epoch_ai_compute_by_company`. Most useful as the disambiguator for a series slug more than
                one publisher uses. An unrecognized value returns `400 invalidSource` naming the accepted set.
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
            An ``OrtexResponse`` whose rows carry ``company``, ``date``, ``entityRef``, ``frequency``,
            ``market``, ``ortexCid``, ``periodDate``, ``publishedAt``, ``publisher``, ``retrievedAt``,
            ``seriesName``, ``seriesSlug``, ``sourceName``, ``sourceOrganization``, ``sourceReportUrl``,
            ``sourceSlug``, ``sourceUrl``, ``unit``, ``value``, ``valueText``, ``valueType``.
        """
        return self._call(
            "GET",
            "ai_compute_capacity/",
            params={
                "region": region,
                "market": market,
                "date": date_param(date),
                "series": series,
                "source": source,
                "page": page,
                "page_size": page_size,
            },
            metered=False,
        )

    def ai_compute_capacity_published(
        self,
        *,
        from_date: DateLike,
        region: str | None = None,
        market: str | None = None,
        to_date: DateLike | None = None,
        series: str | None = None,
        source: str | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """AI compute capacity: GPU clusters, chip sales and data centers: releases.

        AI compute capacity: GPU clusters, chip sales and data centers, as a feed: every reading in the AI
        Compute Capacity dataset published in a date window, for every covered company in a region. Each row
        is one reading of one series for one entity a company is reported under (named in ``entityRef``), with
        its ORTEX company id beside it.

        Built for enterprise consumers who keep their own copy: uncharged, windowed on the publication date so
        an incremental pull is complete, and joinable onto the rest of ORTEX on ``ortexCid``.

        ``GET /api/v11/enterprise/bulk/altdata/ai_compute_capacity_published/``. Not charged. Plans:
        enterprise.

        Args:
            from_date: Inclusive start of the returned date window. Format: YYYY-MM-DD.
            region: Which instruments to return: a region name, a two-character ISO-2 country code, or "ALL"
                for the whole covered universe. Defaults to "US". An unrecognized value returns 400
                invalidRegion.
            market: Restrict the response to one market. Case-insensitive. This endpoint covers: `GLOBAL`.
                Omit it to receive every market at once - the rows carry their own `market`, so one request is
                enough to chart all of them. An unrecognized value returns `400 invalidMarket` naming the
                accepted set.
            to_date: Inclusive end of the returned date window (defaults to today). Format: YYYY-MM-DD.
            series: Restrict the response to one measure within this dataset. Case-insensitive. Carried here:
                `chip_sales_h100_equivalents`, `chip_sales_units`, `chip_sales_value`,
                `chip_stock_h100_equivalents`, `chip_stock_units`, `cluster_h100_equivalents`,
                `cluster_count`, `data_center_power`, `data_center_h100_equivalents`,
                `data_center_capital_cost`. Omit it to receive every measure. A slug is unique within a
                publisher rather than globally, so where several publishers in this dataset use the same one,
                pair it with `market` or `source` - an ambiguous slug returns `400 invalidSeries` naming the
                alternatives rather than guessing which country you meant.
            source: Restrict the response to one publisher. Case-insensitive. Feeding this endpoint:
                `epoch_ai_compute_by_company`. Most useful as the disambiguator for a series slug more than
                one publisher uses. An unrecognized value returns `400 invalidSource` naming the accepted set.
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
            An ``OrtexResponse`` whose rows carry ``company``, ``entityRef``, ``frequency``, ``market``,
            ``ortexCid``, ``periodDate``, ``publishedAt``, ``publisher``, ``retrievedAt``, ``seriesName``,
            ``seriesSlug``, ``sourceName``, ``sourceOrganization``, ``sourceReportUrl``, ``sourceSlug``,
            ``sourceUrl``, ``unit``, ``value``, ``valueText``, ``valueType``.
        """
        return self._call(
            "GET",
            "ai_compute_capacity_published/",
            params={
                "from_date": date_param(from_date),
                "region": region,
                "market": market,
                "to_date": date_param(to_date),
                "series": series,
                "source": source,
                "page": page,
                "page_size": page_size,
            },
            metered=False,
        )

    def air_traffic(
        self,
        *,
        region: str | None = None,
        market: str | None = None,
        date: DateLike | None = None,
        series: str | None = None,
        source: str | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """Airline and airport traffic: snapshot.

        Airline and airport traffic, for every covered company in a region, as it was known on one date. One
        request replaces a per-ticker fan-out over the Air Traffic dataset: each row is one company's latest
        published reading of one series for one entity it is reported under (a marque, a trial, a plant -
        named in ``entityRef``), with its ORTEX company id beside it. A company reported under several
        entities has one row per entity.

        Built for enterprise consumers: uncharged, and every row joins onto the rest of ORTEX on ``ortexCid``.

        ``GET /api/v11/enterprise/bulk/altdata/air_traffic/``. Not charged. Plans: enterprise.

        Args:
            region: Which instruments to return: a region name, a two-character ISO-2 country code, or "ALL"
                for the whole covered universe. Defaults to "US". An unrecognized value returns 400
                invalidRegion.
            market: Restrict the response to one market. Case-insensitive. This endpoint covers: `AT`, `AU`,
                `BR`, `CA`, `CH`, `ES`, `EUROPE`, `FR`, `GB`, `IE`, `IN`, `KR`, `MX`, `NL`, `NO`, `PE`, `SE`,
                `TR`, `TW`, `US`. Omit it to receive every market at once - the rows carry their own `market`,
                so one request is enough to chart all of them. An unrecognized value returns `400
                invalidMarket` naming the accepted set.
            date: The single date to return data for (defaults to the latest available). Format: YYYY-MM-DD.
            series: Restrict the response to one measure within this dataset. Case-insensitive. Carried here:
                `airline_passengers_uplifted`, `airline_seat_km_available`, `airline_passenger_load_factor`,
                `airline_cargo_tonnes_uplifted`, `airport_terminal_passengers`,
                `airport_air_transport_movements`, `airport_freight_tonnes`,
                `punctuality_airport_on_time_pct`, `punctuality_airport_cancelled_pct`,
                `punctuality_airline_on_time_pct`, `punctuality_airline_cancelled_pct`, `airport_passengers`
                (and 68 more - see the Alt Data catalog). Omit it to receive every measure. A slug is unique
                within a publisher rather than globally, so where several publishers in this dataset use the
                same one, pair it with `market` or `source` - an ambiguous slug returns `400 invalidSeries`
                naming the alternatives rather than guessing which country you meant.
            source: Restrict the response to one publisher. Case-insensitive. Feeding this endpoint:
                `uk_caa_aviation`, `aena_traffic`, `dgac_air_traffic`, `dhmi_airport_traffic`,
                `eurostat_air_passengers`, `eurostat_air_movements`, `nsi_airport_movements`,
                `bts_air_traffic`, `bts_db1b`, `statcan_air_traffic`, `afac_mexico_air`, `anac_brazil_air`,
                `dgca_india_air`, `bitre_australia_air`, `taiwan_caa_air`, `peru_mtc_air`,
                `korea_airportal_air`. Most useful as the disambiguator for a series slug more than one
                publisher uses. An unrecognized value returns `400 invalidSource` naming the accepted set.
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
            An ``OrtexResponse`` whose rows carry ``company``, ``date``, ``entityRef``, ``frequency``,
            ``market``, ``ortexCid``, ``periodDate``, ``publishedAt``, ``publisher``, ``retrievedAt``,
            ``seriesName``, ``seriesSlug``, ``sourceName``, ``sourceOrganization``, ``sourceReportUrl``,
            ``sourceSlug``, ``sourceUrl``, ``unit``, ``value``, ``valueText``, ``valueType``.
        """
        return self._call(
            "GET",
            "air_traffic/",
            params={
                "region": region,
                "market": market,
                "date": date_param(date),
                "series": series,
                "source": source,
                "page": page,
                "page_size": page_size,
            },
            metered=False,
        )

    def air_traffic_published(
        self,
        *,
        from_date: DateLike,
        region: str | None = None,
        market: str | None = None,
        to_date: DateLike | None = None,
        series: str | None = None,
        source: str | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """Airline and airport traffic: releases.

        Airline and airport traffic, as a feed: every reading in the Air Traffic dataset published in a date
        window, for every covered company in a region. Each row is one reading of one series for one entity a
        company is reported under (named in ``entityRef``), with its ORTEX company id beside it.

        Built for enterprise consumers who keep their own copy: uncharged, windowed on the publication date so
        an incremental pull is complete, and joinable onto the rest of ORTEX on ``ortexCid``.

        ``GET /api/v11/enterprise/bulk/altdata/air_traffic_published/``. Not charged. Plans: enterprise.

        Args:
            from_date: Inclusive start of the returned date window. Format: YYYY-MM-DD.
            region: Which instruments to return: a region name, a two-character ISO-2 country code, or "ALL"
                for the whole covered universe. Defaults to "US". An unrecognized value returns 400
                invalidRegion.
            market: Restrict the response to one market. Case-insensitive. This endpoint covers: `AT`, `AU`,
                `BR`, `CA`, `CH`, `ES`, `EUROPE`, `FR`, `GB`, `IE`, `IN`, `KR`, `MX`, `NL`, `NO`, `PE`, `SE`,
                `TR`, `TW`, `US`. Omit it to receive every market at once - the rows carry their own `market`,
                so one request is enough to chart all of them. An unrecognized value returns `400
                invalidMarket` naming the accepted set.
            to_date: Inclusive end of the returned date window (defaults to today). Format: YYYY-MM-DD.
            series: Restrict the response to one measure within this dataset. Case-insensitive. Carried here:
                `airline_passengers_uplifted`, `airline_seat_km_available`, `airline_passenger_load_factor`,
                `airline_cargo_tonnes_uplifted`, `airport_terminal_passengers`,
                `airport_air_transport_movements`, `airport_freight_tonnes`,
                `punctuality_airport_on_time_pct`, `punctuality_airport_cancelled_pct`,
                `punctuality_airline_on_time_pct`, `punctuality_airline_cancelled_pct`, `airport_passengers`
                (and 68 more - see the Alt Data catalog). Omit it to receive every measure. A slug is unique
                within a publisher rather than globally, so where several publishers in this dataset use the
                same one, pair it with `market` or `source` - an ambiguous slug returns `400 invalidSeries`
                naming the alternatives rather than guessing which country you meant.
            source: Restrict the response to one publisher. Case-insensitive. Feeding this endpoint:
                `uk_caa_aviation`, `aena_traffic`, `dgac_air_traffic`, `dhmi_airport_traffic`,
                `eurostat_air_passengers`, `eurostat_air_movements`, `nsi_airport_movements`,
                `bts_air_traffic`, `bts_db1b`, `statcan_air_traffic`, `afac_mexico_air`, `anac_brazil_air`,
                `dgca_india_air`, `bitre_australia_air`, `taiwan_caa_air`, `peru_mtc_air`,
                `korea_airportal_air`. Most useful as the disambiguator for a series slug more than one
                publisher uses. An unrecognized value returns `400 invalidSource` naming the accepted set.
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
            An ``OrtexResponse`` whose rows carry ``company``, ``entityRef``, ``frequency``, ``market``,
            ``ortexCid``, ``periodDate``, ``publishedAt``, ``publisher``, ``retrievedAt``, ``seriesName``,
            ``seriesSlug``, ``sourceName``, ``sourceOrganization``, ``sourceReportUrl``, ``sourceSlug``,
            ``sourceUrl``, ``unit``, ``value``, ``valueText``, ``valueType``.
        """
        return self._call(
            "GET",
            "air_traffic_published/",
            params={
                "from_date": date_param(from_date),
                "region": region,
                "market": market,
                "to_date": date_param(to_date),
                "series": series,
                "source": source,
                "page": page,
                "page_size": page_size,
            },
            metered=False,
        )

    def alcohol_sales(
        self,
        *,
        region: str | None = None,
        market: str | None = None,
        date: DateLike | None = None,
        series: str | None = None,
        source: str | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """Restaurant and bar alcohol sales: snapshot.

        Restaurant and bar alcohol sales, for every covered company in a region, as it was known on one date.
        One request replaces a per-ticker fan-out over the Alcohol Sales dataset: each row is one company's
        latest published reading of one series for one entity it is reported under (a marque, a trial, a
        plant - named in ``entityRef``), with its ORTEX company id beside it. A company reported under several
        entities has one row per entity.

        Built for enterprise consumers: uncharged, and every row joins onto the rest of ORTEX on ``ortexCid``.

        ``GET /api/v11/enterprise/bulk/altdata/alcohol_sales/``. Not charged. Plans: enterprise.

        Args:
            region: Which instruments to return: a region name, a two-character ISO-2 country code, or "ALL"
                for the whole covered universe. Defaults to "US". An unrecognized value returns 400
                invalidRegion.
            market: Restrict the response to one market. Case-insensitive. This endpoint covers: `US-TX`. Omit
                it to receive every market at once - the rows carry their own `market`, so one request is
                enough to chart all of them. An unrecognized value returns `400 invalidMarket` naming the
                accepted set.
            date: The single date to return data for (defaults to the latest available). Format: YYYY-MM-DD.
            series: Restrict the response to one measure within this dataset. Case-insensitive. Carried here:
                `total_receipts`, `reporting_locations`, `receipts_per_location`,
                `same_location_receipts_growth_pct`, `same_location_count`, `taxpayer_entities`,
                `liquor_receipts`, `wine_receipts`, `beer_receipts`. Omit it to receive every measure. A slug
                is unique within a publisher rather than globally, so where several publishers in this dataset
                use the same one, pair it with `market` or `source` - an ambiguous slug returns `400
                invalidSeries` naming the alternatives rather than guessing which country you meant.
            source: Restrict the response to one publisher. Case-insensitive. Feeding this endpoint:
                `ortex_texas_chain_alcohol_sales`, `texas_mixed_beverage`. Most useful as the disambiguator
                for a series slug more than one publisher uses. An unrecognized value returns `400
                invalidSource` naming the accepted set.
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
            An ``OrtexResponse`` whose rows carry ``company``, ``date``, ``entityRef``, ``frequency``,
            ``market``, ``ortexCid``, ``periodDate``, ``publishedAt``, ``publisher``, ``retrievedAt``,
            ``seriesName``, ``seriesSlug``, ``sourceName``, ``sourceOrganization``, ``sourceReportUrl``,
            ``sourceSlug``, ``sourceUrl``, ``unit``, ``value``, ``valueText``, ``valueType``.
        """
        return self._call(
            "GET",
            "alcohol_sales/",
            params={
                "region": region,
                "market": market,
                "date": date_param(date),
                "series": series,
                "source": source,
                "page": page,
                "page_size": page_size,
            },
            metered=False,
        )

    def alcohol_sales_published(
        self,
        *,
        from_date: DateLike,
        region: str | None = None,
        market: str | None = None,
        to_date: DateLike | None = None,
        series: str | None = None,
        source: str | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """Restaurant and bar alcohol sales: releases.

        Restaurant and bar alcohol sales, as a feed: every reading in the Alcohol Sales dataset published in a
        date window, for every covered company in a region. Each row is one reading of one series for one
        entity a company is reported under (named in ``entityRef``), with its ORTEX company id beside it.

        Built for enterprise consumers who keep their own copy: uncharged, windowed on the publication date so
        an incremental pull is complete, and joinable onto the rest of ORTEX on ``ortexCid``.

        ``GET /api/v11/enterprise/bulk/altdata/alcohol_sales_published/``. Not charged. Plans: enterprise.

        Args:
            from_date: Inclusive start of the returned date window. Format: YYYY-MM-DD.
            region: Which instruments to return: a region name, a two-character ISO-2 country code, or "ALL"
                for the whole covered universe. Defaults to "US". An unrecognized value returns 400
                invalidRegion.
            market: Restrict the response to one market. Case-insensitive. This endpoint covers: `US-TX`. Omit
                it to receive every market at once - the rows carry their own `market`, so one request is
                enough to chart all of them. An unrecognized value returns `400 invalidMarket` naming the
                accepted set.
            to_date: Inclusive end of the returned date window (defaults to today). Format: YYYY-MM-DD.
            series: Restrict the response to one measure within this dataset. Case-insensitive. Carried here:
                `total_receipts`, `reporting_locations`, `receipts_per_location`,
                `same_location_receipts_growth_pct`, `same_location_count`, `taxpayer_entities`,
                `liquor_receipts`, `wine_receipts`, `beer_receipts`. Omit it to receive every measure. A slug
                is unique within a publisher rather than globally, so where several publishers in this dataset
                use the same one, pair it with `market` or `source` - an ambiguous slug returns `400
                invalidSeries` naming the alternatives rather than guessing which country you meant.
            source: Restrict the response to one publisher. Case-insensitive. Feeding this endpoint:
                `ortex_texas_chain_alcohol_sales`, `texas_mixed_beverage`. Most useful as the disambiguator
                for a series slug more than one publisher uses. An unrecognized value returns `400
                invalidSource` naming the accepted set.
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
            An ``OrtexResponse`` whose rows carry ``company``, ``entityRef``, ``frequency``, ``market``,
            ``ortexCid``, ``periodDate``, ``publishedAt``, ``publisher``, ``retrievedAt``, ``seriesName``,
            ``seriesSlug``, ``sourceName``, ``sourceOrganization``, ``sourceReportUrl``, ``sourceSlug``,
            ``sourceUrl``, ``unit``, ``value``, ``valueText``, ``valueType``.
        """
        return self._call(
            "GET",
            "alcohol_sales_published/",
            params={
                "from_date": date_param(from_date),
                "region": region,
                "market": market,
                "to_date": date_param(to_date),
                "series": series,
                "source": source,
                "page": page,
                "page_size": page_size,
            },
            metered=False,
        )

    def autonomous_vehicles(
        self,
        *,
        region: str | None = None,
        market: str | None = None,
        date: DateLike | None = None,
        series: str | None = None,
        source: str | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """Autonomous-vehicle crash reports and driverless trips by company: snapshot.

        Autonomous-vehicle crash reports and driverless trips by company, for every covered company in a
        region, as it was known on one date. One request replaces a per-ticker fan-out over the Autonomous
        Vehicles dataset: each row is one company's latest published reading of one series for one entity it
        is reported under (a marque, a trial, a plant - named in ``entityRef``), with its ORTEX company id
        beside it. A company reported under several entities has one row per entity.

        Built for enterprise consumers: uncharged, and every row joins onto the rest of ORTEX on ``ortexCid``.

        ``GET /api/v11/enterprise/bulk/altdata/autonomous_vehicles/``. Not charged. Plans: enterprise.

        Args:
            region: Which instruments to return: a region name, a two-character ISO-2 country code, or "ALL"
                for the whole covered universe. Defaults to "US". An unrecognized value returns 400
                invalidRegion.
            market: Restrict the response to one market. Case-insensitive. This endpoint covers: `US`,
                `US-CA`. Omit it to receive every market at once - the rows carry their own `market`, so one
                request is enough to chart all of them. An unrecognized value returns `400 invalidMarket`
                naming the accepted set.
            date: The single date to return data for (defaults to the latest available). Format: YYYY-MM-DD.
            series: Restrict the response to one measure within this dataset. Case-insensitive. Carried here:
                `ads_crashes`, `ads_driverless_crashes`, `ads_injury_crashes`, `adas_crashes`,
                `adas_fatal_crashes`, `cpuc_deployment_driverless_trips`,
                `cpuc_deployment_driverless_passengers`, `cpuc_deployment_driverless_vehicle_miles`,
                `cpuc_deployment_driverless_passenger_miles`, `cpuc_deployment_drivered_trips`,
                `cpuc_deployment_drivered_passengers`, `cpuc_deployment_drivered_vehicle_miles` (and 16 more -
                see the Alt Data catalog). Omit it to receive every measure. A slug is unique within a
                publisher rather than globally, so where several publishers in this dataset use the same one,
                pair it with `market` or `source` - an ambiguous slug returns `400 invalidSeries` naming the
                alternatives rather than guessing which country you meant.
            source: Restrict the response to one publisher. Case-insensitive. Feeding this endpoint:
                `av_safety_reports`, `ortex_robotaxi_safety`. Most useful as the disambiguator for a series
                slug more than one publisher uses. An unrecognized value returns `400 invalidSource` naming
                the accepted set.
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
            An ``OrtexResponse`` whose rows carry ``company``, ``date``, ``entityRef``, ``frequency``,
            ``market``, ``ortexCid``, ``periodDate``, ``publishedAt``, ``publisher``, ``retrievedAt``,
            ``seriesName``, ``seriesSlug``, ``sourceName``, ``sourceOrganization``, ``sourceReportUrl``,
            ``sourceSlug``, ``sourceUrl``, ``unit``, ``value``, ``valueText``, ``valueType``.
        """
        return self._call(
            "GET",
            "autonomous_vehicles/",
            params={
                "region": region,
                "market": market,
                "date": date_param(date),
                "series": series,
                "source": source,
                "page": page,
                "page_size": page_size,
            },
            metered=False,
        )

    def autonomous_vehicles_published(
        self,
        *,
        from_date: DateLike,
        region: str | None = None,
        market: str | None = None,
        to_date: DateLike | None = None,
        series: str | None = None,
        source: str | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """Autonomous-vehicle crash reports and driverless trips by company: releases.

        Autonomous-vehicle crash reports and driverless trips by company, as a feed: every reading in the
        Autonomous Vehicles dataset published in a date window, for every covered company in a region. Each
        row is one reading of one series for one entity a company is reported under (named in ``entityRef``),
        with its ORTEX company id beside it.

        Built for enterprise consumers who keep their own copy: uncharged, windowed on the publication date so
        an incremental pull is complete, and joinable onto the rest of ORTEX on ``ortexCid``.

        ``GET /api/v11/enterprise/bulk/altdata/autonomous_vehicles_published/``. Not charged. Plans:
        enterprise.

        Args:
            from_date: Inclusive start of the returned date window. Format: YYYY-MM-DD.
            region: Which instruments to return: a region name, a two-character ISO-2 country code, or "ALL"
                for the whole covered universe. Defaults to "US". An unrecognized value returns 400
                invalidRegion.
            market: Restrict the response to one market. Case-insensitive. This endpoint covers: `US`,
                `US-CA`. Omit it to receive every market at once - the rows carry their own `market`, so one
                request is enough to chart all of them. An unrecognized value returns `400 invalidMarket`
                naming the accepted set.
            to_date: Inclusive end of the returned date window (defaults to today). Format: YYYY-MM-DD.
            series: Restrict the response to one measure within this dataset. Case-insensitive. Carried here:
                `ads_crashes`, `ads_driverless_crashes`, `ads_injury_crashes`, `adas_crashes`,
                `adas_fatal_crashes`, `cpuc_deployment_driverless_trips`,
                `cpuc_deployment_driverless_passengers`, `cpuc_deployment_driverless_vehicle_miles`,
                `cpuc_deployment_driverless_passenger_miles`, `cpuc_deployment_drivered_trips`,
                `cpuc_deployment_drivered_passengers`, `cpuc_deployment_drivered_vehicle_miles` (and 16 more -
                see the Alt Data catalog). Omit it to receive every measure. A slug is unique within a
                publisher rather than globally, so where several publishers in this dataset use the same one,
                pair it with `market` or `source` - an ambiguous slug returns `400 invalidSeries` naming the
                alternatives rather than guessing which country you meant.
            source: Restrict the response to one publisher. Case-insensitive. Feeding this endpoint:
                `av_safety_reports`, `ortex_robotaxi_safety`. Most useful as the disambiguator for a series
                slug more than one publisher uses. An unrecognized value returns `400 invalidSource` naming
                the accepted set.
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
            An ``OrtexResponse`` whose rows carry ``company``, ``entityRef``, ``frequency``, ``market``,
            ``ortexCid``, ``periodDate``, ``publishedAt``, ``publisher``, ``retrievedAt``, ``seriesName``,
            ``seriesSlug``, ``sourceName``, ``sourceOrganization``, ``sourceReportUrl``, ``sourceSlug``,
            ``sourceUrl``, ``unit``, ``value``, ``valueText``, ``valueType``.
        """
        return self._call(
            "GET",
            "autonomous_vehicles_published/",
            params={
                "from_date": date_param(from_date),
                "region": region,
                "market": market,
                "to_date": date_param(to_date),
                "series": series,
                "source": source,
                "page": page,
                "page_size": page_size,
            },
            metered=False,
        )

    def bank_fundamentals(
        self,
        *,
        region: str | None = None,
        market: str | None = None,
        date: DateLike | None = None,
        series: str | None = None,
        source: str | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """Bank balance sheets, fundamentals and enforcement actions: snapshot.

        Bank balance sheets, fundamentals and enforcement actions, for every covered company in a region, as
        it was known on one date. One request replaces a per-ticker fan-out over the Bank Fundamentals
        dataset: each row is one company's latest published reading of one series for one entity it is
        reported under (a marque, a trial, a plant - named in ``entityRef``), with its ORTEX company id beside
        it. A company reported under several entities has one row per entity.

        Built for enterprise consumers: uncharged, and every row joins onto the rest of ORTEX on ``ortexCid``.

        ``GET /api/v11/enterprise/bulk/altdata/bank_fundamentals/``. Not charged. Plans: enterprise.

        Args:
            region: Which instruments to return: a region name, a two-character ISO-2 country code, or "ALL"
                for the whole covered universe. Defaults to "US". An unrecognized value returns 400
                invalidRegion.
            market: Restrict the response to one market. Case-insensitive. This endpoint covers: `AU`, `CA`,
                `US`. Omit it to receive every market at once - the rows carry their own `market`, so one
                request is enough to chart all of them. An unrecognized value returns `400 invalidMarket`
                naming the accepted set.
            date: The single date to return data for (defaults to the latest available). Format: YYYY-MM-DD.
            series: Restrict the response to one measure within this dataset. Case-insensitive. Carried here:
                `total_assets`, `total_deposits`, `net_loans_and_leases`, `net_income`, `return_on_assets`,
                `return_on_equity`, `housing_loans_owner_occupied`, `housing_loans_investor`,
                `credit_card_loans`, `total_resident_loans`, `household_deposits`, `total_resident_assets`
                (and 11 more - see the Alt Data catalog). Omit it to receive every measure. A slug is unique
                within a publisher rather than globally, so where several publishers in this dataset use the
                same one, pair it with `market` or `source` - an ambiguous slug returns `400 invalidSeries`
                naming the alternatives rather than guessing which country you meant.
            source: Restrict the response to one publisher. Case-insensitive. Feeding this endpoint:
                `fdic_call_reports`, `apra_adi_monthly`, `osfi_banks_monthly`, `bank_enforcement_actions`.
                Most useful as the disambiguator for a series slug more than one publisher uses. An
                unrecognized value returns `400 invalidSource` naming the accepted set.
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
            An ``OrtexResponse`` whose rows carry ``company``, ``date``, ``entityRef``, ``frequency``,
            ``market``, ``ortexCid``, ``periodDate``, ``publishedAt``, ``publisher``, ``retrievedAt``,
            ``seriesName``, ``seriesSlug``, ``sourceName``, ``sourceOrganization``, ``sourceReportUrl``,
            ``sourceSlug``, ``sourceUrl``, ``unit``, ``value``, ``valueText``, ``valueType``.
        """
        return self._call(
            "GET",
            "bank_fundamentals/",
            params={
                "region": region,
                "market": market,
                "date": date_param(date),
                "series": series,
                "source": source,
                "page": page,
                "page_size": page_size,
            },
            metered=False,
        )

    def bank_fundamentals_published(
        self,
        *,
        from_date: DateLike,
        region: str | None = None,
        market: str | None = None,
        to_date: DateLike | None = None,
        series: str | None = None,
        source: str | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """Bank balance sheets, fundamentals and enforcement actions: releases.

        Bank balance sheets, fundamentals and enforcement actions, as a feed: every reading in the Bank
        Fundamentals dataset published in a date window, for every covered company in a region. Each row is
        one reading of one series for one entity a company is reported under (named in ``entityRef``), with
        its ORTEX company id beside it.

        Built for enterprise consumers who keep their own copy: uncharged, windowed on the publication date so
        an incremental pull is complete, and joinable onto the rest of ORTEX on ``ortexCid``.

        ``GET /api/v11/enterprise/bulk/altdata/bank_fundamentals_published/``. Not charged. Plans: enterprise.

        Args:
            from_date: Inclusive start of the returned date window. Format: YYYY-MM-DD.
            region: Which instruments to return: a region name, a two-character ISO-2 country code, or "ALL"
                for the whole covered universe. Defaults to "US". An unrecognized value returns 400
                invalidRegion.
            market: Restrict the response to one market. Case-insensitive. This endpoint covers: `AU`, `CA`,
                `US`. Omit it to receive every market at once - the rows carry their own `market`, so one
                request is enough to chart all of them. An unrecognized value returns `400 invalidMarket`
                naming the accepted set.
            to_date: Inclusive end of the returned date window (defaults to today). Format: YYYY-MM-DD.
            series: Restrict the response to one measure within this dataset. Case-insensitive. Carried here:
                `total_assets`, `total_deposits`, `net_loans_and_leases`, `net_income`, `return_on_assets`,
                `return_on_equity`, `housing_loans_owner_occupied`, `housing_loans_investor`,
                `credit_card_loans`, `total_resident_loans`, `household_deposits`, `total_resident_assets`
                (and 11 more - see the Alt Data catalog). Omit it to receive every measure. A slug is unique
                within a publisher rather than globally, so where several publishers in this dataset use the
                same one, pair it with `market` or `source` - an ambiguous slug returns `400 invalidSeries`
                naming the alternatives rather than guessing which country you meant.
            source: Restrict the response to one publisher. Case-insensitive. Feeding this endpoint:
                `fdic_call_reports`, `apra_adi_monthly`, `osfi_banks_monthly`, `bank_enforcement_actions`.
                Most useful as the disambiguator for a series slug more than one publisher uses. An
                unrecognized value returns `400 invalidSource` naming the accepted set.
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
            An ``OrtexResponse`` whose rows carry ``company``, ``entityRef``, ``frequency``, ``market``,
            ``ortexCid``, ``periodDate``, ``publishedAt``, ``publisher``, ``retrievedAt``, ``seriesName``,
            ``seriesSlug``, ``sourceName``, ``sourceOrganization``, ``sourceReportUrl``, ``sourceSlug``,
            ``sourceUrl``, ``unit``, ``value``, ``valueText``, ``valueType``.
        """
        return self._call(
            "GET",
            "bank_fundamentals_published/",
            params={
                "from_date": date_param(from_date),
                "region": region,
                "market": market,
                "to_date": date_param(to_date),
                "series": series,
                "source": source,
                "page": page,
                "page_size": page_size,
            },
            metered=False,
        )

    def capital_expenditure(
        self,
        *,
        region: str | None = None,
        market: str | None = None,
        date: DateLike | None = None,
        series: str | None = None,
        source: str | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """Capital expenditure of AI build-out companies: snapshot.

        Capital expenditure of AI build-out companies, for every covered company in a region, as it was known
        on one date. One request replaces a per-ticker fan-out over the Capital Expenditure dataset: each row
        is one company's latest published reading of one series for one entity it is reported under (a marque,
        a trial, a plant - named in ``entityRef``), with its ORTEX company id beside it. A company reported
        under several entities has one row per entity.

        Built for enterprise consumers: uncharged, and every row joins onto the rest of ORTEX on ``ortexCid``.

        ``GET /api/v11/enterprise/bulk/altdata/capital_expenditure/``. Not charged. Plans: enterprise.

        Args:
            region: Which instruments to return: a region name, a two-character ISO-2 country code, or "ALL"
                for the whole covered universe. Defaults to "US". An unrecognized value returns 400
                invalidRegion.
            market: Restrict the response to one market. Case-insensitive. This endpoint covers: `US`. Omit it
                to receive every market at once - the rows carry their own `market`, so one request is enough
                to chart all of them. An unrecognized value returns `400 invalidMarket` naming the accepted
                set.
            date: The single date to return data for (defaults to the latest available). Format: YYYY-MM-DD.
            series: Restrict the response to one measure within this dataset. Case-insensitive. Carried here:
                `capital_expenditure`, `capital_expenditure_incl_finance_leases`, `finance_lease_additions`,
                `finance_lease_payments`. Omit it to receive every measure. A slug is unique within a
                publisher rather than globally, so where several publishers in this dataset use the same one,
                pair it with `market` or `source` - an ambiguous slug returns `400 invalidSeries` naming the
                alternatives rather than guessing which country you meant.
            source: Restrict the response to one publisher. Case-insensitive. Feeding this endpoint:
                `xbrl_capex`. Most useful as the disambiguator for a series slug more than one publisher uses.
                An unrecognized value returns `400 invalidSource` naming the accepted set.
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
            An ``OrtexResponse`` whose rows carry ``company``, ``date``, ``entityRef``, ``frequency``,
            ``market``, ``ortexCid``, ``periodDate``, ``publishedAt``, ``publisher``, ``retrievedAt``,
            ``seriesName``, ``seriesSlug``, ``sourceName``, ``sourceOrganization``, ``sourceReportUrl``,
            ``sourceSlug``, ``sourceUrl``, ``unit``, ``value``, ``valueText``, ``valueType``.
        """
        return self._call(
            "GET",
            "capital_expenditure/",
            params={
                "region": region,
                "market": market,
                "date": date_param(date),
                "series": series,
                "source": source,
                "page": page,
                "page_size": page_size,
            },
            metered=False,
        )

    def capital_expenditure_published(
        self,
        *,
        from_date: DateLike,
        region: str | None = None,
        market: str | None = None,
        to_date: DateLike | None = None,
        series: str | None = None,
        source: str | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """Capital expenditure of AI build-out companies: releases.

        Capital expenditure of AI build-out companies, as a feed: every reading in the Capital Expenditure
        dataset published in a date window, for every covered company in a region. Each row is one reading of
        one series for one entity a company is reported under (named in ``entityRef``), with its ORTEX company
        id beside it.

        Built for enterprise consumers who keep their own copy: uncharged, windowed on the publication date so
        an incremental pull is complete, and joinable onto the rest of ORTEX on ``ortexCid``.

        ``GET /api/v11/enterprise/bulk/altdata/capital_expenditure_published/``. Not charged. Plans:
        enterprise.

        Args:
            from_date: Inclusive start of the returned date window. Format: YYYY-MM-DD.
            region: Which instruments to return: a region name, a two-character ISO-2 country code, or "ALL"
                for the whole covered universe. Defaults to "US". An unrecognized value returns 400
                invalidRegion.
            market: Restrict the response to one market. Case-insensitive. This endpoint covers: `US`. Omit it
                to receive every market at once - the rows carry their own `market`, so one request is enough
                to chart all of them. An unrecognized value returns `400 invalidMarket` naming the accepted
                set.
            to_date: Inclusive end of the returned date window (defaults to today). Format: YYYY-MM-DD.
            series: Restrict the response to one measure within this dataset. Case-insensitive. Carried here:
                `capital_expenditure`, `capital_expenditure_incl_finance_leases`, `finance_lease_additions`,
                `finance_lease_payments`. Omit it to receive every measure. A slug is unique within a
                publisher rather than globally, so where several publishers in this dataset use the same one,
                pair it with `market` or `source` - an ambiguous slug returns `400 invalidSeries` naming the
                alternatives rather than guessing which country you meant.
            source: Restrict the response to one publisher. Case-insensitive. Feeding this endpoint:
                `xbrl_capex`. Most useful as the disambiguator for a series slug more than one publisher uses.
                An unrecognized value returns `400 invalidSource` naming the accepted set.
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
            An ``OrtexResponse`` whose rows carry ``company``, ``entityRef``, ``frequency``, ``market``,
            ``ortexCid``, ``periodDate``, ``publishedAt``, ``publisher``, ``retrievedAt``, ``seriesName``,
            ``seriesSlug``, ``sourceName``, ``sourceOrganization``, ``sourceReportUrl``, ``sourceSlug``,
            ``sourceUrl``, ``unit``, ``value``, ``valueText``, ``valueType``.
        """
        return self._call(
            "GET",
            "capital_expenditure_published/",
            params={
                "from_date": date_param(from_date),
                "region": region,
                "market": market,
                "to_date": date_param(to_date),
                "series": series,
                "source": source,
                "page": page,
                "page_size": page_size,
            },
            metered=False,
        )

    def captive_finance(
        self,
        *,
        region: str | None = None,
        market: str | None = None,
        date: DateLike | None = None,
        series: str | None = None,
        source: str | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """Captive finance loan books: snapshot.

        Captive finance loan books, for every covered company in a region, as it was known on one date. One
        request replaces a per-ticker fan-out over the Captive Finance dataset: each row is one company's
        latest published reading of one series for one entity it is reported under (a marque, a trial, a
        plant - named in ``entityRef``), with its ORTEX company id beside it. A company reported under several
        entities has one row per entity.

        Built for enterprise consumers: uncharged, and every row joins onto the rest of ORTEX on ``ortexCid``.

        ``GET /api/v11/enterprise/bulk/altdata/captive_finance/``. Not charged. Plans: enterprise.

        Args:
            region: Which instruments to return: a region name, a two-character ISO-2 country code, or "ALL"
                for the whole covered universe. Defaults to "US". An unrecognized value returns 400
                invalidRegion.
            market: Restrict the response to one market. Case-insensitive. This endpoint covers: `US`. Omit it
                to receive every market at once - the rows carry their own `market`, so one request is enough
                to chart all of them. An unrecognized value returns `400 invalidMarket` naming the accepted
                set.
            date: The single date to return data for (defaults to the latest available). Format: YYYY-MM-DD.
            series: Restrict the response to one measure within this dataset. Case-insensitive. Carried here:
                `finance_receivables_net`, `finance_receivables_gross`, `allowance_for_credit_losses`,
                `gross_charge_offs`, `recoveries`, `net_charge_offs`, `provision_for_credit_losses`,
                `receivables_purchased`, `leased_assets_net`, `leases_purchased`, `lease_residual_value`,
                `past_due_90_plus_accruing` (and 5 more - see the Alt Data catalog). Omit it to receive every
                measure. A slug is unique within a publisher rather than globally, so where several publishers
                in this dataset use the same one, pair it with `market` or `source` - an ambiguous slug
                returns `400 invalidSeries` naming the alternatives rather than guessing which country you
                meant.
            source: Restrict the response to one publisher. Case-insensitive. Feeding this endpoint:
                `captive_finance_filings`. Most useful as the disambiguator for a series slug more than one
                publisher uses. An unrecognized value returns `400 invalidSource` naming the accepted set.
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
            An ``OrtexResponse`` whose rows carry ``company``, ``date``, ``entityRef``, ``frequency``,
            ``market``, ``ortexCid``, ``periodDate``, ``publishedAt``, ``publisher``, ``retrievedAt``,
            ``seriesName``, ``seriesSlug``, ``sourceName``, ``sourceOrganization``, ``sourceReportUrl``,
            ``sourceSlug``, ``sourceUrl``, ``unit``, ``value``, ``valueText``, ``valueType``.
        """
        return self._call(
            "GET",
            "captive_finance/",
            params={
                "region": region,
                "market": market,
                "date": date_param(date),
                "series": series,
                "source": source,
                "page": page,
                "page_size": page_size,
            },
            metered=False,
        )

    def captive_finance_published(
        self,
        *,
        from_date: DateLike,
        region: str | None = None,
        market: str | None = None,
        to_date: DateLike | None = None,
        series: str | None = None,
        source: str | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """Captive finance loan books: releases.

        Captive finance loan books, as a feed: every reading in the Captive Finance dataset published in a
        date window, for every covered company in a region. Each row is one reading of one series for one
        entity a company is reported under (named in ``entityRef``), with its ORTEX company id beside it.

        Built for enterprise consumers who keep their own copy: uncharged, windowed on the publication date so
        an incremental pull is complete, and joinable onto the rest of ORTEX on ``ortexCid``.

        ``GET /api/v11/enterprise/bulk/altdata/captive_finance_published/``. Not charged. Plans: enterprise.

        Args:
            from_date: Inclusive start of the returned date window. Format: YYYY-MM-DD.
            region: Which instruments to return: a region name, a two-character ISO-2 country code, or "ALL"
                for the whole covered universe. Defaults to "US". An unrecognized value returns 400
                invalidRegion.
            market: Restrict the response to one market. Case-insensitive. This endpoint covers: `US`. Omit it
                to receive every market at once - the rows carry their own `market`, so one request is enough
                to chart all of them. An unrecognized value returns `400 invalidMarket` naming the accepted
                set.
            to_date: Inclusive end of the returned date window (defaults to today). Format: YYYY-MM-DD.
            series: Restrict the response to one measure within this dataset. Case-insensitive. Carried here:
                `finance_receivables_net`, `finance_receivables_gross`, `allowance_for_credit_losses`,
                `gross_charge_offs`, `recoveries`, `net_charge_offs`, `provision_for_credit_losses`,
                `receivables_purchased`, `leased_assets_net`, `leases_purchased`, `lease_residual_value`,
                `past_due_90_plus_accruing` (and 5 more - see the Alt Data catalog). Omit it to receive every
                measure. A slug is unique within a publisher rather than globally, so where several publishers
                in this dataset use the same one, pair it with `market` or `source` - an ambiguous slug
                returns `400 invalidSeries` naming the alternatives rather than guessing which country you
                meant.
            source: Restrict the response to one publisher. Case-insensitive. Feeding this endpoint:
                `captive_finance_filings`. Most useful as the disambiguator for a series slug more than one
                publisher uses. An unrecognized value returns `400 invalidSource` naming the accepted set.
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
            An ``OrtexResponse`` whose rows carry ``company``, ``entityRef``, ``frequency``, ``market``,
            ``ortexCid``, ``periodDate``, ``publishedAt``, ``publisher``, ``retrievedAt``, ``seriesName``,
            ``seriesSlug``, ``sourceName``, ``sourceOrganization``, ``sourceReportUrl``, ``sourceSlug``,
            ``sourceUrl``, ``unit``, ``value``, ``valueText``, ``valueType``.
        """
        return self._call(
            "GET",
            "captive_finance_published/",
            params={
                "from_date": date_param(from_date),
                "region": region,
                "market": market,
                "to_date": date_param(to_date),
                "series": series,
                "source": source,
                "page": page,
                "page_size": page_size,
            },
            metered=False,
        )

    def clinical_trials(
        self,
        *,
        region: str | None = None,
        market: str | None = None,
        date: DateLike | None = None,
        series: str | None = None,
        source: str | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """Clinical trial progress: snapshot.

        Clinical trial progress, for every covered company in a region, as it was known on one date. One
        request replaces a per-ticker fan-out over the Clinical Trials dataset: each row is one company's
        latest published reading of one series for one entity it is reported under (a marque, a trial, a
        plant - named in ``entityRef``), with its ORTEX company id beside it. A company reported under several
        entities has one row per entity.

        Built for enterprise consumers: uncharged, and every row joins onto the rest of ORTEX on ``ortexCid``.

        ``GET /api/v11/enterprise/bulk/altdata/clinical_trials/``. Not charged. Plans: enterprise.

        Args:
            region: Which instruments to return: a region name, a two-character ISO-2 country code, or "ALL"
                for the whole covered universe. Defaults to "US". An unrecognized value returns 400
                invalidRegion.
            market: Restrict the response to one market. Case-insensitive. This endpoint covers: `GLOBAL`.
                Omit it to receive every market at once - the rows carry their own `market`, so one request is
                enough to chart all of them. An unrecognized value returns `400 invalidMarket` naming the
                accepted set.
            date: The single date to return data for (defaults to the latest available). Format: YYYY-MM-DD.
            series: Restrict the response to one measure within this dataset. Case-insensitive. Carried here:
                `trial_overall_status`, `trial_primary_completion_days`, `trial_enrolment_count`,
                `trial_phase`, `active_trials`, `active_trials_phase_3`, `active_trials_late_stage`. Omit it
                to receive every measure. A slug is unique within a publisher rather than globally, so where
                several publishers in this dataset use the same one, pair it with `market` or `source` - an
                ambiguous slug returns `400 invalidSeries` naming the alternatives rather than guessing which
                country you meant.
            source: Restrict the response to one publisher. Case-insensitive. Feeding this endpoint:
                `clinicaltrials_status`. Most useful as the disambiguator for a series slug more than one
                publisher uses. An unrecognized value returns `400 invalidSource` naming the accepted set.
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
            An ``OrtexResponse`` whose rows carry ``company``, ``date``, ``entityRef``, ``frequency``,
            ``market``, ``ortexCid``, ``periodDate``, ``publishedAt``, ``publisher``, ``retrievedAt``,
            ``seriesName``, ``seriesSlug``, ``sourceName``, ``sourceOrganization``, ``sourceReportUrl``,
            ``sourceSlug``, ``sourceUrl``, ``unit``, ``value``, ``valueText``, ``valueType``.
        """
        return self._call(
            "GET",
            "clinical_trials/",
            params={
                "region": region,
                "market": market,
                "date": date_param(date),
                "series": series,
                "source": source,
                "page": page,
                "page_size": page_size,
            },
            metered=False,
        )

    def clinical_trials_published(
        self,
        *,
        from_date: DateLike,
        region: str | None = None,
        market: str | None = None,
        to_date: DateLike | None = None,
        series: str | None = None,
        source: str | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """Clinical trial progress: releases.

        Clinical trial progress, as a feed: every reading in the Clinical Trials dataset published in a date
        window, for every covered company in a region. Each row is one reading of one series for one entity a
        company is reported under (named in ``entityRef``), with its ORTEX company id beside it.

        Built for enterprise consumers who keep their own copy: uncharged, windowed on the publication date so
        an incremental pull is complete, and joinable onto the rest of ORTEX on ``ortexCid``.

        ``GET /api/v11/enterprise/bulk/altdata/clinical_trials_published/``. Not charged. Plans: enterprise.

        Args:
            from_date: Inclusive start of the returned date window. Format: YYYY-MM-DD.
            region: Which instruments to return: a region name, a two-character ISO-2 country code, or "ALL"
                for the whole covered universe. Defaults to "US". An unrecognized value returns 400
                invalidRegion.
            market: Restrict the response to one market. Case-insensitive. This endpoint covers: `GLOBAL`.
                Omit it to receive every market at once - the rows carry their own `market`, so one request is
                enough to chart all of them. An unrecognized value returns `400 invalidMarket` naming the
                accepted set.
            to_date: Inclusive end of the returned date window (defaults to today). Format: YYYY-MM-DD.
            series: Restrict the response to one measure within this dataset. Case-insensitive. Carried here:
                `trial_overall_status`, `trial_primary_completion_days`, `trial_enrolment_count`,
                `trial_phase`, `active_trials`, `active_trials_phase_3`, `active_trials_late_stage`. Omit it
                to receive every measure. A slug is unique within a publisher rather than globally, so where
                several publishers in this dataset use the same one, pair it with `market` or `source` - an
                ambiguous slug returns `400 invalidSeries` naming the alternatives rather than guessing which
                country you meant.
            source: Restrict the response to one publisher. Case-insensitive. Feeding this endpoint:
                `clinicaltrials_status`. Most useful as the disambiguator for a series slug more than one
                publisher uses. An unrecognized value returns `400 invalidSource` naming the accepted set.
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
            An ``OrtexResponse`` whose rows carry ``company``, ``entityRef``, ``frequency``, ``market``,
            ``ortexCid``, ``periodDate``, ``publishedAt``, ``publisher``, ``retrievedAt``, ``seriesName``,
            ``seriesSlug``, ``sourceName``, ``sourceOrganization``, ``sourceReportUrl``, ``sourceSlug``,
            ``sourceUrl``, ``unit``, ``value``, ``valueText``, ``valueType``.
        """
        return self._call(
            "GET",
            "clinical_trials_published/",
            params={
                "from_date": date_param(from_date),
                "region": region,
                "market": market,
                "to_date": date_param(to_date),
                "series": series,
                "source": source,
                "page": page,
                "page_size": page_size,
            },
            metered=False,
        )

    def consumer_complaints(
        self,
        *,
        region: str | None = None,
        market: str | None = None,
        date: DateLike | None = None,
        series: str | None = None,
        source: str | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """Consumer financial complaints: snapshot.

        Consumer financial complaints, for every covered company in a region, as it was known on one date. One
        request replaces a per-ticker fan-out over the Consumer Complaints dataset: each row is one company's
        latest published reading of one series for one entity it is reported under (a marque, a trial, a
        plant - named in ``entityRef``), with its ORTEX company id beside it. A company reported under several
        entities has one row per entity.

        Built for enterprise consumers: uncharged, and every row joins onto the rest of ORTEX on ``ortexCid``.

        ``GET /api/v11/enterprise/bulk/altdata/consumer_complaints/``. Not charged. Plans: enterprise.

        Args:
            region: Which instruments to return: a region name, a two-character ISO-2 country code, or "ALL"
                for the whole covered universe. Defaults to "US". An unrecognized value returns 400
                invalidRegion.
            market: Restrict the response to one market. Case-insensitive. This endpoint covers: `US`. Omit it
                to receive every market at once - the rows carry their own `market`, so one request is enough
                to chart all of them. An unrecognized value returns `400 invalidMarket` naming the accepted
                set.
            date: The single date to return data for (defaults to the latest available). Format: YYYY-MM-DD.
            series: Restrict the response to one measure within this dataset. Case-insensitive. Carried here:
                `complaints`, `complaints_credit_card`, `complaints_mortgage`, `complaints_debt_collection`,
                `complaints_credit_reporting`, `complaints_vehicle_loan`, `complaints_student_loan`,
                `complaints_checking_savings`, `timely_response_rate`, `in_progress_share`. Omit it to receive
                every measure. A slug is unique within a publisher rather than globally, so where several
                publishers in this dataset use the same one, pair it with `market` or `source` - an ambiguous
                slug returns `400 invalidSeries` naming the alternatives rather than guessing which country
                you meant.
            source: Restrict the response to one publisher. Case-insensitive. Feeding this endpoint:
                `cfpb_complaints`. Most useful as the disambiguator for a series slug more than one publisher
                uses. An unrecognized value returns `400 invalidSource` naming the accepted set.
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
            An ``OrtexResponse`` whose rows carry ``company``, ``date``, ``entityRef``, ``frequency``,
            ``market``, ``ortexCid``, ``periodDate``, ``publishedAt``, ``publisher``, ``retrievedAt``,
            ``seriesName``, ``seriesSlug``, ``sourceName``, ``sourceOrganization``, ``sourceReportUrl``,
            ``sourceSlug``, ``sourceUrl``, ``unit``, ``value``, ``valueText``, ``valueType``.
        """
        return self._call(
            "GET",
            "consumer_complaints/",
            params={
                "region": region,
                "market": market,
                "date": date_param(date),
                "series": series,
                "source": source,
                "page": page,
                "page_size": page_size,
            },
            metered=False,
        )

    def consumer_complaints_published(
        self,
        *,
        from_date: DateLike,
        region: str | None = None,
        market: str | None = None,
        to_date: DateLike | None = None,
        series: str | None = None,
        source: str | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """Consumer financial complaints: releases.

        Consumer financial complaints, as a feed: every reading in the Consumer Complaints dataset published
        in a date window, for every covered company in a region. Each row is one reading of one series for one
        entity a company is reported under (named in ``entityRef``), with its ORTEX company id beside it.

        Built for enterprise consumers who keep their own copy: uncharged, windowed on the publication date so
        an incremental pull is complete, and joinable onto the rest of ORTEX on ``ortexCid``.

        ``GET /api/v11/enterprise/bulk/altdata/consumer_complaints_published/``. Not charged. Plans:
        enterprise.

        Args:
            from_date: Inclusive start of the returned date window. Format: YYYY-MM-DD.
            region: Which instruments to return: a region name, a two-character ISO-2 country code, or "ALL"
                for the whole covered universe. Defaults to "US". An unrecognized value returns 400
                invalidRegion.
            market: Restrict the response to one market. Case-insensitive. This endpoint covers: `US`. Omit it
                to receive every market at once - the rows carry their own `market`, so one request is enough
                to chart all of them. An unrecognized value returns `400 invalidMarket` naming the accepted
                set.
            to_date: Inclusive end of the returned date window (defaults to today). Format: YYYY-MM-DD.
            series: Restrict the response to one measure within this dataset. Case-insensitive. Carried here:
                `complaints`, `complaints_credit_card`, `complaints_mortgage`, `complaints_debt_collection`,
                `complaints_credit_reporting`, `complaints_vehicle_loan`, `complaints_student_loan`,
                `complaints_checking_savings`, `timely_response_rate`, `in_progress_share`. Omit it to receive
                every measure. A slug is unique within a publisher rather than globally, so where several
                publishers in this dataset use the same one, pair it with `market` or `source` - an ambiguous
                slug returns `400 invalidSeries` naming the alternatives rather than guessing which country
                you meant.
            source: Restrict the response to one publisher. Case-insensitive. Feeding this endpoint:
                `cfpb_complaints`. Most useful as the disambiguator for a series slug more than one publisher
                uses. An unrecognized value returns `400 invalidSource` naming the accepted set.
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
            An ``OrtexResponse`` whose rows carry ``company``, ``entityRef``, ``frequency``, ``market``,
            ``ortexCid``, ``periodDate``, ``publishedAt``, ``publisher``, ``retrievedAt``, ``seriesName``,
            ``seriesSlug``, ``sourceName``, ``sourceOrganization``, ``sourceReportUrl``, ``sourceSlug``,
            ``sourceUrl``, ``unit``, ``value``, ``valueText``, ``valueType``.
        """
        return self._call(
            "GET",
            "consumer_complaints_published/",
            params={
                "from_date": date_param(from_date),
                "region": region,
                "market": market,
                "to_date": date_param(to_date),
                "series": series,
                "source": source,
                "page": page,
                "page_size": page_size,
            },
            metered=False,
        )

    def consumer_credit(
        self,
        *,
        region: str | None = None,
        market: str | None = None,
        date: DateLike | None = None,
        series: str | None = None,
        source: str | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """Consumer credit performance: snapshot.

        Consumer credit performance, for every covered company in a region, as it was known on one date. One
        request replaces a per-ticker fan-out over the Consumer Credit dataset: each row is one company's
        latest published reading of one series for one entity it is reported under (a marque, a trial, a
        plant - named in ``entityRef``), with its ORTEX company id beside it. A company reported under several
        entities has one row per entity.

        Built for enterprise consumers: uncharged, and every row joins onto the rest of ORTEX on ``ortexCid``.

        ``GET /api/v11/enterprise/bulk/altdata/consumer_credit/``. Not charged. Plans: enterprise.

        Args:
            region: Which instruments to return: a region name, a two-character ISO-2 country code, or "ALL"
                for the whole covered universe. Defaults to "US". An unrecognized value returns 400
                invalidRegion.
            market: Restrict the response to one market. Case-insensitive. This endpoint covers: `US`. Omit it
                to receive every market at once - the rows carry their own `market`, so one request is enough
                to chart all of them. An unrecognized value returns `400 invalidMarket` naming the accepted
                set.
            date: The single date to return data for (defaults to the latest available). Format: YYYY-MM-DD.
            series: Restrict the response to one measure within this dataset. Case-insensitive. Carried here:
                `charge_off_rate_gross`, `charge_off_rate_net`, `base_rate`, `payment_rate`,
                `portfolio_yield`, `excess_spread`, `delinquency_30_plus`, `principal_receivables`. Omit it to
                receive every measure. A slug is unique within a publisher rather than globally, so where
                several publishers in this dataset use the same one, pair it with `market` or `source` - an
                ambiguous slug returns `400 invalidSeries` naming the alternatives rather than guessing which
                country you meant.
            source: Restrict the response to one publisher. Case-insensitive. Feeding this endpoint:
                `edgar_abs_trustee`. Most useful as the disambiguator for a series slug more than one
                publisher uses. An unrecognized value returns `400 invalidSource` naming the accepted set.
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
            An ``OrtexResponse`` whose rows carry ``company``, ``date``, ``entityRef``, ``frequency``,
            ``market``, ``ortexCid``, ``periodDate``, ``publishedAt``, ``publisher``, ``retrievedAt``,
            ``seriesName``, ``seriesSlug``, ``sourceName``, ``sourceOrganization``, ``sourceReportUrl``,
            ``sourceSlug``, ``sourceUrl``, ``unit``, ``value``, ``valueText``, ``valueType``.
        """
        return self._call(
            "GET",
            "consumer_credit/",
            params={
                "region": region,
                "market": market,
                "date": date_param(date),
                "series": series,
                "source": source,
                "page": page,
                "page_size": page_size,
            },
            metered=False,
        )

    def consumer_credit_published(
        self,
        *,
        from_date: DateLike,
        region: str | None = None,
        market: str | None = None,
        to_date: DateLike | None = None,
        series: str | None = None,
        source: str | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """Consumer credit performance: releases.

        Consumer credit performance, as a feed: every reading in the Consumer Credit dataset published in a
        date window, for every covered company in a region. Each row is one reading of one series for one
        entity a company is reported under (named in ``entityRef``), with its ORTEX company id beside it.

        Built for enterprise consumers who keep their own copy: uncharged, windowed on the publication date so
        an incremental pull is complete, and joinable onto the rest of ORTEX on ``ortexCid``.

        ``GET /api/v11/enterprise/bulk/altdata/consumer_credit_published/``. Not charged. Plans: enterprise.

        Args:
            from_date: Inclusive start of the returned date window. Format: YYYY-MM-DD.
            region: Which instruments to return: a region name, a two-character ISO-2 country code, or "ALL"
                for the whole covered universe. Defaults to "US". An unrecognized value returns 400
                invalidRegion.
            market: Restrict the response to one market. Case-insensitive. This endpoint covers: `US`. Omit it
                to receive every market at once - the rows carry their own `market`, so one request is enough
                to chart all of them. An unrecognized value returns `400 invalidMarket` naming the accepted
                set.
            to_date: Inclusive end of the returned date window (defaults to today). Format: YYYY-MM-DD.
            series: Restrict the response to one measure within this dataset. Case-insensitive. Carried here:
                `charge_off_rate_gross`, `charge_off_rate_net`, `base_rate`, `payment_rate`,
                `portfolio_yield`, `excess_spread`, `delinquency_30_plus`, `principal_receivables`. Omit it to
                receive every measure. A slug is unique within a publisher rather than globally, so where
                several publishers in this dataset use the same one, pair it with `market` or `source` - an
                ambiguous slug returns `400 invalidSeries` naming the alternatives rather than guessing which
                country you meant.
            source: Restrict the response to one publisher. Case-insensitive. Feeding this endpoint:
                `edgar_abs_trustee`. Most useful as the disambiguator for a series slug more than one
                publisher uses. An unrecognized value returns `400 invalidSource` naming the accepted set.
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
            An ``OrtexResponse`` whose rows carry ``company``, ``entityRef``, ``frequency``, ``market``,
            ``ortexCid``, ``periodDate``, ``publishedAt``, ``publisher``, ``retrievedAt``, ``seriesName``,
            ``seriesSlug``, ``sourceName``, ``sourceOrganization``, ``sourceReportUrl``, ``sourceSlug``,
            ``sourceUrl``, ``unit``, ``value``, ``valueText``, ``valueType``.
        """
        return self._call(
            "GET",
            "consumer_credit_published/",
            params={
                "from_date": date_param(from_date),
                "region": region,
                "market": market,
                "to_date": date_param(to_date),
                "series": series,
                "source": source,
                "page": page,
                "page_size": page_size,
            },
            metered=False,
        )

    def defense_awards(
        self,
        *,
        region: str | None = None,
        market: str | None = None,
        date: DateLike | None = None,
        series: str | None = None,
        source: str | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """US defense contract announcements and arms sale notifications: snapshot.

        US defense contract announcements and arms sale notifications, for every covered company in a region,
        as it was known on one date. One request replaces a per-ticker fan-out over the Defense Awards
        dataset: each row is one company's latest published reading of one series for one entity it is
        reported under (a marque, a trial, a plant - named in ``entityRef``), with its ORTEX company id beside
        it. A company reported under several entities has one row per entity.

        Built for enterprise consumers: uncharged, and every row joins onto the rest of ORTEX on ``ortexCid``.

        ``GET /api/v11/enterprise/bulk/altdata/defense_awards/``. Not charged. Plans: enterprise.

        Args:
            region: Which instruments to return: a region name, a two-character ISO-2 country code, or "ALL"
                for the whole covered universe. Defaults to "US". An unrecognized value returns 400
                invalidRegion.
            market: Restrict the response to one market. Case-insensitive. This endpoint covers: `US`. Omit it
                to receive every market at once - the rows carry their own `market`, so one request is enough
                to chart all of them. An unrecognized value returns `400 invalidMarket` naming the accepted
                set.
            date: The single date to return data for (defaults to the latest available). Format: YYYY-MM-DD.
            series: Restrict the response to one measure within this dataset. Case-insensitive. Carried here:
                `announced_value`, `announced_awards`, `multiple_award_ceiling`, `obligated_at_award`,
                `notified_sale_value`, `notifications`, `notified_sale`, `award_flow`, `award_flow_settled`,
                `award_flow_estimate`, `obligation_to_announcement_ratio`. Omit it to receive every measure. A
                slug is unique within a publisher rather than globally, so where several publishers in this
                dataset use the same one, pair it with `market` or `source` - an ambiguous slug returns `400
                invalidSeries` naming the alternatives rather than guessing which country you meant.
            source: Restrict the response to one publisher. Case-insensitive. Feeding this endpoint:
                `dod_contract_announcements`, `dsca_arms_sales`, `ortex_defense_award_flow`. Most useful as
                the disambiguator for a series slug more than one publisher uses. An unrecognized value
                returns `400 invalidSource` naming the accepted set.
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
            An ``OrtexResponse`` whose rows carry ``company``, ``date``, ``entityRef``, ``frequency``,
            ``market``, ``ortexCid``, ``periodDate``, ``publishedAt``, ``publisher``, ``retrievedAt``,
            ``seriesName``, ``seriesSlug``, ``sourceName``, ``sourceOrganization``, ``sourceReportUrl``,
            ``sourceSlug``, ``sourceUrl``, ``unit``, ``value``, ``valueText``, ``valueType``.
        """
        return self._call(
            "GET",
            "defense_awards/",
            params={
                "region": region,
                "market": market,
                "date": date_param(date),
                "series": series,
                "source": source,
                "page": page,
                "page_size": page_size,
            },
            metered=False,
        )

    def defense_awards_published(
        self,
        *,
        from_date: DateLike,
        region: str | None = None,
        market: str | None = None,
        to_date: DateLike | None = None,
        series: str | None = None,
        source: str | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """US defense contract announcements and arms sale notifications: releases.

        US defense contract announcements and arms sale notifications, as a feed: every reading in the Defense
        Awards dataset published in a date window, for every covered company in a region. Each row is one
        reading of one series for one entity a company is reported under (named in ``entityRef``), with its
        ORTEX company id beside it.

        Built for enterprise consumers who keep their own copy: uncharged, windowed on the publication date so
        an incremental pull is complete, and joinable onto the rest of ORTEX on ``ortexCid``.

        ``GET /api/v11/enterprise/bulk/altdata/defense_awards_published/``. Not charged. Plans: enterprise.

        Args:
            from_date: Inclusive start of the returned date window. Format: YYYY-MM-DD.
            region: Which instruments to return: a region name, a two-character ISO-2 country code, or "ALL"
                for the whole covered universe. Defaults to "US". An unrecognized value returns 400
                invalidRegion.
            market: Restrict the response to one market. Case-insensitive. This endpoint covers: `US`. Omit it
                to receive every market at once - the rows carry their own `market`, so one request is enough
                to chart all of them. An unrecognized value returns `400 invalidMarket` naming the accepted
                set.
            to_date: Inclusive end of the returned date window (defaults to today). Format: YYYY-MM-DD.
            series: Restrict the response to one measure within this dataset. Case-insensitive. Carried here:
                `announced_value`, `announced_awards`, `multiple_award_ceiling`, `obligated_at_award`,
                `notified_sale_value`, `notifications`, `notified_sale`, `award_flow`, `award_flow_settled`,
                `award_flow_estimate`, `obligation_to_announcement_ratio`. Omit it to receive every measure. A
                slug is unique within a publisher rather than globally, so where several publishers in this
                dataset use the same one, pair it with `market` or `source` - an ambiguous slug returns `400
                invalidSeries` naming the alternatives rather than guessing which country you meant.
            source: Restrict the response to one publisher. Case-insensitive. Feeding this endpoint:
                `dod_contract_announcements`, `dsca_arms_sales`, `ortex_defense_award_flow`. Most useful as
                the disambiguator for a series slug more than one publisher uses. An unrecognized value
                returns `400 invalidSource` naming the accepted set.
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
            An ``OrtexResponse`` whose rows carry ``company``, ``entityRef``, ``frequency``, ``market``,
            ``ortexCid``, ``periodDate``, ``publishedAt``, ``publisher``, ``retrievedAt``, ``seriesName``,
            ``seriesSlug``, ``sourceName``, ``sourceOrganization``, ``sourceReportUrl``, ``sourceSlug``,
            ``sourceUrl``, ``unit``, ``value``, ``valueText``, ``valueType``.
        """
        return self._call(
            "GET",
            "defense_awards_published/",
            params={
                "from_date": date_param(from_date),
                "region": region,
                "market": market,
                "to_date": date_param(to_date),
                "series": series,
                "source": source,
                "page": page,
                "page_size": page_size,
            },
            metered=False,
        )

    def dilution_filings(
        self,
        *,
        region: str | None = None,
        market: str | None = None,
        date: DateLike | None = None,
        series: str | None = None,
        source: str | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """Shelf registrations, prospectus supplements and at-the-market programs: snapshot.

        Shelf registrations, prospectus supplements and at-the-market programs, for every covered company in a
        region, as it was known on one date. One request replaces a per-ticker fan-out over the Dilution
        Filings dataset: each row is one company's latest published reading of one series for one entity it is
        reported under (a marque, a trial, a plant - named in ``entityRef``), with its ORTEX company id beside
        it. A company reported under several entities has one row per entity.

        Built for enterprise consumers: uncharged, and every row joins onto the rest of ORTEX on ``ortexCid``.

        ``GET /api/v11/enterprise/bulk/altdata/dilution_filings/``. Not charged. Plans: enterprise.

        Args:
            region: Which instruments to return: a region name, a two-character ISO-2 country code, or "ALL"
                for the whole covered universe. Defaults to "US". An unrecognized value returns 400
                invalidRegion.
            market: Restrict the response to one market. Case-insensitive. This endpoint covers: `US`. Omit it
                to receive every market at once - the rows carry their own `market`, so one request is enough
                to chart all of them. An unrecognized value returns `400 invalidMarket` naming the accepted
                set.
            date: The single date to return data for (defaults to the latest available). Format: YYYY-MM-DD.
            series: Restrict the response to one measure within this dataset. Case-insensitive. Carried here:
                `shelf_open`, `atm_prospectus_on_file`, `shelf_registration_filed`, `automatic_shelf_filed`,
                `resale_registration_filed`, `shelf_declared_effective`, `shelf_max_offering_amount`,
                `prospectus_supplement_filed`, `atm_prospectus_filed`, `atm_prospectus_suspended`,
                `atm_agreement_8k`, `atm_program_amount` (and 1 more - see the Alt Data catalog). Omit it to
                receive every measure. A slug is unique within a publisher rather than globally, so where
                several publishers in this dataset use the same one, pair it with `market` or `source` - an
                ambiguous slug returns `400 invalidSeries` naming the alternatives rather than guessing which
                country you meant.
            source: Restrict the response to one publisher. Case-insensitive. Feeding this endpoint:
                `edgar_dilution_filings`. Most useful as the disambiguator for a series slug more than one
                publisher uses. An unrecognized value returns `400 invalidSource` naming the accepted set.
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
            An ``OrtexResponse`` whose rows carry ``company``, ``date``, ``entityRef``, ``frequency``,
            ``market``, ``ortexCid``, ``periodDate``, ``publishedAt``, ``publisher``, ``retrievedAt``,
            ``seriesName``, ``seriesSlug``, ``sourceName``, ``sourceOrganization``, ``sourceReportUrl``,
            ``sourceSlug``, ``sourceUrl``, ``unit``, ``value``, ``valueText``, ``valueType``.
        """
        return self._call(
            "GET",
            "dilution_filings/",
            params={
                "region": region,
                "market": market,
                "date": date_param(date),
                "series": series,
                "source": source,
                "page": page,
                "page_size": page_size,
            },
            metered=False,
        )

    def dilution_filings_published(
        self,
        *,
        from_date: DateLike,
        region: str | None = None,
        market: str | None = None,
        to_date: DateLike | None = None,
        series: str | None = None,
        source: str | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """Shelf registrations, prospectus supplements and at-the-market programs: releases.

        Shelf registrations, prospectus supplements and at-the-market programs, as a feed: every reading in
        the Dilution Filings dataset published in a date window, for every covered company in a region. Each
        row is one reading of one series for one entity a company is reported under (named in ``entityRef``),
        with its ORTEX company id beside it.

        Built for enterprise consumers who keep their own copy: uncharged, windowed on the publication date so
        an incremental pull is complete, and joinable onto the rest of ORTEX on ``ortexCid``.

        ``GET /api/v11/enterprise/bulk/altdata/dilution_filings_published/``. Not charged. Plans: enterprise.

        Args:
            from_date: Inclusive start of the returned date window. Format: YYYY-MM-DD.
            region: Which instruments to return: a region name, a two-character ISO-2 country code, or "ALL"
                for the whole covered universe. Defaults to "US". An unrecognized value returns 400
                invalidRegion.
            market: Restrict the response to one market. Case-insensitive. This endpoint covers: `US`. Omit it
                to receive every market at once - the rows carry their own `market`, so one request is enough
                to chart all of them. An unrecognized value returns `400 invalidMarket` naming the accepted
                set.
            to_date: Inclusive end of the returned date window (defaults to today). Format: YYYY-MM-DD.
            series: Restrict the response to one measure within this dataset. Case-insensitive. Carried here:
                `shelf_open`, `atm_prospectus_on_file`, `shelf_registration_filed`, `automatic_shelf_filed`,
                `resale_registration_filed`, `shelf_declared_effective`, `shelf_max_offering_amount`,
                `prospectus_supplement_filed`, `atm_prospectus_filed`, `atm_prospectus_suspended`,
                `atm_agreement_8k`, `atm_program_amount` (and 1 more - see the Alt Data catalog). Omit it to
                receive every measure. A slug is unique within a publisher rather than globally, so where
                several publishers in this dataset use the same one, pair it with `market` or `source` - an
                ambiguous slug returns `400 invalidSeries` naming the alternatives rather than guessing which
                country you meant.
            source: Restrict the response to one publisher. Case-insensitive. Feeding this endpoint:
                `edgar_dilution_filings`. Most useful as the disambiguator for a series slug more than one
                publisher uses. An unrecognized value returns `400 invalidSource` naming the accepted set.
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
            An ``OrtexResponse`` whose rows carry ``company``, ``entityRef``, ``frequency``, ``market``,
            ``ortexCid``, ``periodDate``, ``publishedAt``, ``publisher``, ``retrievedAt``, ``seriesName``,
            ``seriesSlug``, ``sourceName``, ``sourceOrganization``, ``sourceReportUrl``, ``sourceSlug``,
            ``sourceUrl``, ``unit``, ``value``, ``valueText``, ``valueType``.
        """
        return self._call(
            "GET",
            "dilution_filings_published/",
            params={
                "from_date": date_param(from_date),
                "region": region,
                "market": market,
                "to_date": date_param(to_date),
                "series": series,
                "source": source,
                "page": page,
                "page_size": page_size,
            },
            metered=False,
        )

    def drug_prices(
        self,
        *,
        region: str | None = None,
        market: str | None = None,
        date: DateLike | None = None,
        series: str | None = None,
        source: str | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """US drug acquisition prices by manufacturer, and the generic price index: snapshot.

        US drug acquisition prices by manufacturer, and the generic price index, for every covered company in
        a region, as it was known on one date. One request replaces a per-ticker fan-out over the Drug Prices
        dataset: each row is one company's latest published reading of one series for one entity it is
        reported under (a marque, a trial, a plant - named in ``entityRef``), with its ORTEX company id beside
        it. A company reported under several entities has one row per entity.

        Built for enterprise consumers: uncharged, and every row joins onto the rest of ORTEX on ``ortexCid``.

        ``GET /api/v11/enterprise/bulk/altdata/drug_prices/``. Not charged. Plans: enterprise.

        Args:
            region: Which instruments to return: a region name, a two-character ISO-2 country code, or "ALL"
                for the whole covered universe. Defaults to "US". An unrecognized value returns 400
                invalidRegion.
            market: Restrict the response to one market. Case-insensitive. This endpoint covers: `US`. Omit it
                to receive every market at once - the rows carry their own `market`, so one request is enough
                to chart all of them. An unrecognized value returns `400 invalidMarket` naming the accepted
                set.
            date: The single date to return data for (defaults to the latest available). Format: YYYY-MM-DD.
            series: Restrict the response to one measure within this dataset. Case-insensitive. Carried here:
                `generic_median_change_pct`, `generic_price_increases`, `generic_price_decreases`,
                `generic_ndcs_priced`. Omit it to receive every measure. A slug is unique within a publisher
                rather than globally, so where several publishers in this dataset use the same one, pair it
                with `market` or `source` - an ambiguous slug returns `400 invalidSeries` naming the
                alternatives rather than guessing which country you meant.
            source: Restrict the response to one publisher. Case-insensitive. Feeding this endpoint:
                `cms_nadac`. Most useful as the disambiguator for a series slug more than one publisher uses.
                An unrecognized value returns `400 invalidSource` naming the accepted set.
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
            An ``OrtexResponse`` whose rows carry ``company``, ``date``, ``entityRef``, ``frequency``,
            ``market``, ``ortexCid``, ``periodDate``, ``publishedAt``, ``publisher``, ``retrievedAt``,
            ``seriesName``, ``seriesSlug``, ``sourceName``, ``sourceOrganization``, ``sourceReportUrl``,
            ``sourceSlug``, ``sourceUrl``, ``unit``, ``value``, ``valueText``, ``valueType``.
        """
        return self._call(
            "GET",
            "drug_prices/",
            params={
                "region": region,
                "market": market,
                "date": date_param(date),
                "series": series,
                "source": source,
                "page": page,
                "page_size": page_size,
            },
            metered=False,
        )

    def drug_prices_published(
        self,
        *,
        from_date: DateLike,
        region: str | None = None,
        market: str | None = None,
        to_date: DateLike | None = None,
        series: str | None = None,
        source: str | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """US drug acquisition prices by manufacturer, and the generic price index: releases.

        US drug acquisition prices by manufacturer, and the generic price index, as a feed: every reading in
        the Drug Prices dataset published in a date window, for every covered company in a region. Each row is
        one reading of one series for one entity a company is reported under (named in ``entityRef``), with
        its ORTEX company id beside it.

        Built for enterprise consumers who keep their own copy: uncharged, windowed on the publication date so
        an incremental pull is complete, and joinable onto the rest of ORTEX on ``ortexCid``.

        ``GET /api/v11/enterprise/bulk/altdata/drug_prices_published/``. Not charged. Plans: enterprise.

        Args:
            from_date: Inclusive start of the returned date window. Format: YYYY-MM-DD.
            region: Which instruments to return: a region name, a two-character ISO-2 country code, or "ALL"
                for the whole covered universe. Defaults to "US". An unrecognized value returns 400
                invalidRegion.
            market: Restrict the response to one market. Case-insensitive. This endpoint covers: `US`. Omit it
                to receive every market at once - the rows carry their own `market`, so one request is enough
                to chart all of them. An unrecognized value returns `400 invalidMarket` naming the accepted
                set.
            to_date: Inclusive end of the returned date window (defaults to today). Format: YYYY-MM-DD.
            series: Restrict the response to one measure within this dataset. Case-insensitive. Carried here:
                `generic_median_change_pct`, `generic_price_increases`, `generic_price_decreases`,
                `generic_ndcs_priced`. Omit it to receive every measure. A slug is unique within a publisher
                rather than globally, so where several publishers in this dataset use the same one, pair it
                with `market` or `source` - an ambiguous slug returns `400 invalidSeries` naming the
                alternatives rather than guessing which country you meant.
            source: Restrict the response to one publisher. Case-insensitive. Feeding this endpoint:
                `cms_nadac`. Most useful as the disambiguator for a series slug more than one publisher uses.
                An unrecognized value returns `400 invalidSource` naming the accepted set.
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
            An ``OrtexResponse`` whose rows carry ``company``, ``entityRef``, ``frequency``, ``market``,
            ``ortexCid``, ``periodDate``, ``publishedAt``, ``publisher``, ``retrievedAt``, ``seriesName``,
            ``seriesSlug``, ``sourceName``, ``sourceOrganization``, ``sourceReportUrl``, ``sourceSlug``,
            ``sourceUrl``, ``unit``, ``value``, ``valueText``, ``valueType``.
        """
        return self._call(
            "GET",
            "drug_prices_published/",
            params={
                "from_date": date_param(from_date),
                "region": region,
                "market": market,
                "to_date": date_param(to_date),
                "series": series,
                "source": source,
                "page": page,
                "page_size": page_size,
            },
            metered=False,
        )

    def electricity_retail_share(
        self,
        *,
        region: str | None = None,
        market: str | None = None,
        date: DateLike | None = None,
        series: str | None = None,
        source: str | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """Electricity retail connections and market share by retailer: snapshot.

        Electricity retail connections and market share by retailer, for every covered company in a region, as
        it was known on one date. One request replaces a per-ticker fan-out over the Electricity Retail Share
        dataset: each row is one company's latest published reading of one series for one entity it is
        reported under (a marque, a trial, a plant - named in ``entityRef``), with its ORTEX company id beside
        it. A company reported under several entities has one row per entity.

        Built for enterprise consumers: uncharged, and every row joins onto the rest of ORTEX on ``ortexCid``.

        ``GET /api/v11/enterprise/bulk/altdata/electricity_retail_share/``. Not charged. Plans: enterprise.

        Args:
            region: Which instruments to return: a region name, a two-character ISO-2 country code, or "ALL"
                for the whole covered universe. Defaults to "US". An unrecognized value returns 400
                invalidRegion.
            market: Restrict the response to one market. Case-insensitive. This endpoint covers: `JP`, `NZ`.
                Omit it to receive every market at once - the rows carry their own `market`, so one request is
                enough to chart all of them. An unrecognized value returns `400 invalidMarket` naming the
                accepted set.
            date: The single date to return data for (defaults to the latest available). Format: YYYY-MM-DD.
            series: Restrict the response to one measure within this dataset. Case-insensitive. Carried here:
                `retail_connections`, `retail_connections_total`, `retail_connection_share`, `retail_supply`,
                `retail_supply_total`. Omit it to receive every measure. A slug is unique within a publisher
                rather than globally, so where several publishers in this dataset use the same one, pair it
                with `market` or `source` - an ambiguous slug returns `400 invalidSeries` naming the
                alternatives rather than guessing which country you meant.
            source: Restrict the response to one publisher. Case-insensitive. Feeding this endpoint:
                `nz_emi_retail_share`, `meti_electricity`. Most useful as the disambiguator for a series slug
                more than one publisher uses. An unrecognized value returns `400 invalidSource` naming the
                accepted set.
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
            An ``OrtexResponse`` whose rows carry ``company``, ``date``, ``entityRef``, ``frequency``,
            ``market``, ``ortexCid``, ``periodDate``, ``publishedAt``, ``publisher``, ``retrievedAt``,
            ``seriesName``, ``seriesSlug``, ``sourceName``, ``sourceOrganization``, ``sourceReportUrl``,
            ``sourceSlug``, ``sourceUrl``, ``unit``, ``value``, ``valueText``, ``valueType``.
        """
        return self._call(
            "GET",
            "electricity_retail_share/",
            params={
                "region": region,
                "market": market,
                "date": date_param(date),
                "series": series,
                "source": source,
                "page": page,
                "page_size": page_size,
            },
            metered=False,
        )

    def electricity_retail_share_published(
        self,
        *,
        from_date: DateLike,
        region: str | None = None,
        market: str | None = None,
        to_date: DateLike | None = None,
        series: str | None = None,
        source: str | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """Electricity retail connections and market share by retailer: releases.

        Electricity retail connections and market share by retailer, as a feed: every reading in the
        Electricity Retail Share dataset published in a date window, for every covered company in a region.
        Each row is one reading of one series for one entity a company is reported under (named in
        ``entityRef``), with its ORTEX company id beside it.

        Built for enterprise consumers who keep their own copy: uncharged, windowed on the publication date so
        an incremental pull is complete, and joinable onto the rest of ORTEX on ``ortexCid``.

        ``GET /api/v11/enterprise/bulk/altdata/electricity_retail_share_published/``. Not charged. Plans:
        enterprise.

        Args:
            from_date: Inclusive start of the returned date window. Format: YYYY-MM-DD.
            region: Which instruments to return: a region name, a two-character ISO-2 country code, or "ALL"
                for the whole covered universe. Defaults to "US". An unrecognized value returns 400
                invalidRegion.
            market: Restrict the response to one market. Case-insensitive. This endpoint covers: `JP`, `NZ`.
                Omit it to receive every market at once - the rows carry their own `market`, so one request is
                enough to chart all of them. An unrecognized value returns `400 invalidMarket` naming the
                accepted set.
            to_date: Inclusive end of the returned date window (defaults to today). Format: YYYY-MM-DD.
            series: Restrict the response to one measure within this dataset. Case-insensitive. Carried here:
                `retail_connections`, `retail_connections_total`, `retail_connection_share`, `retail_supply`,
                `retail_supply_total`. Omit it to receive every measure. A slug is unique within a publisher
                rather than globally, so where several publishers in this dataset use the same one, pair it
                with `market` or `source` - an ambiguous slug returns `400 invalidSeries` naming the
                alternatives rather than guessing which country you meant.
            source: Restrict the response to one publisher. Case-insensitive. Feeding this endpoint:
                `nz_emi_retail_share`, `meti_electricity`. Most useful as the disambiguator for a series slug
                more than one publisher uses. An unrecognized value returns `400 invalidSource` naming the
                accepted set.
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
            An ``OrtexResponse`` whose rows carry ``company``, ``entityRef``, ``frequency``, ``market``,
            ``ortexCid``, ``periodDate``, ``publishedAt``, ``publisher``, ``retrievedAt``, ``seriesName``,
            ``seriesSlug``, ``sourceName``, ``sourceOrganization``, ``sourceReportUrl``, ``sourceSlug``,
            ``sourceUrl``, ``unit``, ``value``, ``valueText``, ``valueType``.
        """
        return self._call(
            "GET",
            "electricity_retail_share_published/",
            params={
                "from_date": date_param(from_date),
                "region": region,
                "market": market,
                "to_date": date_param(to_date),
                "series": series,
                "source": source,
                "page": page,
                "page_size": page_size,
            },
            metered=False,
        )

    def electricity_sales(
        self,
        *,
        region: str | None = None,
        market: str | None = None,
        date: DateLike | None = None,
        series: str | None = None,
        source: str | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """Retail electricity sales, revenue and customers: snapshot.

        Retail electricity sales, revenue and customers, for every covered company in a region, as it was
        known on one date. One request replaces a per-ticker fan-out over the Electricity Sales dataset: each
        row is one company's latest published reading of one series for one entity it is reported under (a
        marque, a trial, a plant - named in ``entityRef``), with its ORTEX company id beside it. A company
        reported under several entities has one row per entity.

        Built for enterprise consumers: uncharged, and every row joins onto the rest of ORTEX on ``ortexCid``.

        ``GET /api/v11/enterprise/bulk/altdata/electricity_sales/``. Not charged. Plans: enterprise.

        Args:
            region: Which instruments to return: a region name, a two-character ISO-2 country code, or "ALL"
                for the whole covered universe. Defaults to "US". An unrecognized value returns 400
                invalidRegion.
            market: Restrict the response to one market. Case-insensitive. This endpoint covers: `US`. Omit it
                to receive every market at once - the rows carry their own `market`, so one request is enough
                to chart all of them. An unrecognized value returns `400 invalidMarket` naming the accepted
                set.
            date: The single date to return data for (defaults to the latest available). Format: YYYY-MM-DD.
            series: Restrict the response to one measure within this dataset. Case-insensitive. Carried here:
                `residential_revenue_usd_thousand`, `residential_sales_mwh`, `residential_customers`,
                `commercial_revenue_usd_thousand`, `commercial_sales_mwh`, `commercial_customers`,
                `industrial_revenue_usd_thousand`, `industrial_sales_mwh`, `industrial_customers`,
                `total_revenue_usd_thousand`, `total_sales_mwh`, `total_customers`. Omit it to receive every
                measure. A slug is unique within a publisher rather than globally, so where several publishers
                in this dataset use the same one, pair it with `market` or `source` - an ambiguous slug
                returns `400 invalidSeries` naming the alternatives rather than guessing which country you
                meant.
            source: Restrict the response to one publisher. Case-insensitive. Feeding this endpoint:
                `eia_861m`. Most useful as the disambiguator for a series slug more than one publisher uses.
                An unrecognized value returns `400 invalidSource` naming the accepted set.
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
            An ``OrtexResponse`` whose rows carry ``company``, ``date``, ``entityRef``, ``frequency``,
            ``market``, ``ortexCid``, ``periodDate``, ``publishedAt``, ``publisher``, ``retrievedAt``,
            ``seriesName``, ``seriesSlug``, ``sourceName``, ``sourceOrganization``, ``sourceReportUrl``,
            ``sourceSlug``, ``sourceUrl``, ``unit``, ``value``, ``valueText``, ``valueType``.
        """
        return self._call(
            "GET",
            "electricity_sales/",
            params={
                "region": region,
                "market": market,
                "date": date_param(date),
                "series": series,
                "source": source,
                "page": page,
                "page_size": page_size,
            },
            metered=False,
        )

    def electricity_sales_published(
        self,
        *,
        from_date: DateLike,
        region: str | None = None,
        market: str | None = None,
        to_date: DateLike | None = None,
        series: str | None = None,
        source: str | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """Retail electricity sales, revenue and customers: releases.

        Retail electricity sales, revenue and customers, as a feed: every reading in the Electricity Sales
        dataset published in a date window, for every covered company in a region. Each row is one reading of
        one series for one entity a company is reported under (named in ``entityRef``), with its ORTEX company
        id beside it.

        Built for enterprise consumers who keep their own copy: uncharged, windowed on the publication date so
        an incremental pull is complete, and joinable onto the rest of ORTEX on ``ortexCid``.

        ``GET /api/v11/enterprise/bulk/altdata/electricity_sales_published/``. Not charged. Plans: enterprise.

        Args:
            from_date: Inclusive start of the returned date window. Format: YYYY-MM-DD.
            region: Which instruments to return: a region name, a two-character ISO-2 country code, or "ALL"
                for the whole covered universe. Defaults to "US". An unrecognized value returns 400
                invalidRegion.
            market: Restrict the response to one market. Case-insensitive. This endpoint covers: `US`. Omit it
                to receive every market at once - the rows carry their own `market`, so one request is enough
                to chart all of them. An unrecognized value returns `400 invalidMarket` naming the accepted
                set.
            to_date: Inclusive end of the returned date window (defaults to today). Format: YYYY-MM-DD.
            series: Restrict the response to one measure within this dataset. Case-insensitive. Carried here:
                `residential_revenue_usd_thousand`, `residential_sales_mwh`, `residential_customers`,
                `commercial_revenue_usd_thousand`, `commercial_sales_mwh`, `commercial_customers`,
                `industrial_revenue_usd_thousand`, `industrial_sales_mwh`, `industrial_customers`,
                `total_revenue_usd_thousand`, `total_sales_mwh`, `total_customers`. Omit it to receive every
                measure. A slug is unique within a publisher rather than globally, so where several publishers
                in this dataset use the same one, pair it with `market` or `source` - an ambiguous slug
                returns `400 invalidSeries` naming the alternatives rather than guessing which country you
                meant.
            source: Restrict the response to one publisher. Case-insensitive. Feeding this endpoint:
                `eia_861m`. Most useful as the disambiguator for a series slug more than one publisher uses.
                An unrecognized value returns `400 invalidSource` naming the accepted set.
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
            An ``OrtexResponse`` whose rows carry ``company``, ``entityRef``, ``frequency``, ``market``,
            ``ortexCid``, ``periodDate``, ``publishedAt``, ``publisher``, ``retrievedAt``, ``seriesName``,
            ``seriesSlug``, ``sourceName``, ``sourceOrganization``, ``sourceReportUrl``, ``sourceSlug``,
            ``sourceUrl``, ``unit``, ``value``, ``valueText``, ``valueType``.
        """
        return self._call(
            "GET",
            "electricity_sales_published/",
            params={
                "from_date": date_param(from_date),
                "region": region,
                "market": market,
                "to_date": date_param(to_date),
                "series": series,
                "source": source,
                "page": page,
                "page_size": page_size,
            },
            metered=False,
        )

    def fda_regulatory_events(
        self,
        *,
        region: str | None = None,
        market: str | None = None,
        date: DateLike | None = None,
        series: str | None = None,
        source: str | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """FDA complete response letters, warning letters and first generics: snapshot.

        FDA complete response letters, warning letters and first generics, for every covered company in a
        region, as it was known on one date. One request replaces a per-ticker fan-out over the FDA Regulatory
        Events dataset: each row is one company's latest published reading of one series for one entity it is
        reported under (a marque, a trial, a plant - named in ``entityRef``), with its ORTEX company id beside
        it. A company reported under several entities has one row per entity.

        Built for enterprise consumers: uncharged, and every row joins onto the rest of ORTEX on ``ortexCid``.

        ``GET /api/v11/enterprise/bulk/altdata/fda_regulatory_events/``. Not charged. Plans: enterprise.

        Args:
            region: Which instruments to return: a region name, a two-character ISO-2 country code, or "ALL"
                for the whole covered universe. Defaults to "US". An unrecognized value returns 400
                invalidRegion.
            market: Restrict the response to one market. Case-insensitive. This endpoint covers: `US`. Omit it
                to receive every market at once - the rows carry their own `market`, so one request is enough
                to chart all of them. An unrecognized value returns `400 invalidMarket` naming the accepted
                set.
            date: The single date to return data for (defaults to the latest available). Format: YYYY-MM-DD.
            series: Restrict the response to one measure within this dataset. Case-insensitive. Carried here:
                `complete_response_letters`, `warning_letters`, `first_generic_approvals`,
                `first_generic_brand_exposure`. Omit it to receive every measure. A slug is unique within a
                publisher rather than globally, so where several publishers in this dataset use the same one,
                pair it with `market` or `source` - an ambiguous slug returns `400 invalidSeries` naming the
                alternatives rather than guessing which country you meant.
            source: Restrict the response to one publisher. Case-insensitive. Feeding this endpoint:
                `fda_regulatory_events`. Most useful as the disambiguator for a series slug more than one
                publisher uses. An unrecognized value returns `400 invalidSource` naming the accepted set.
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
            An ``OrtexResponse`` whose rows carry ``company``, ``date``, ``entityRef``, ``frequency``,
            ``market``, ``ortexCid``, ``periodDate``, ``publishedAt``, ``publisher``, ``retrievedAt``,
            ``seriesName``, ``seriesSlug``, ``sourceName``, ``sourceOrganization``, ``sourceReportUrl``,
            ``sourceSlug``, ``sourceUrl``, ``unit``, ``value``, ``valueText``, ``valueType``.
        """
        return self._call(
            "GET",
            "fda_regulatory_events/",
            params={
                "region": region,
                "market": market,
                "date": date_param(date),
                "series": series,
                "source": source,
                "page": page,
                "page_size": page_size,
            },
            metered=False,
        )

    def fda_regulatory_events_published(
        self,
        *,
        from_date: DateLike,
        region: str | None = None,
        market: str | None = None,
        to_date: DateLike | None = None,
        series: str | None = None,
        source: str | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """FDA complete response letters, warning letters and first generics: releases.

        FDA complete response letters, warning letters and first generics, as a feed: every reading in the FDA
        Regulatory Events dataset published in a date window, for every covered company in a region. Each row
        is one reading of one series for one entity a company is reported under (named in ``entityRef``), with
        its ORTEX company id beside it.

        Built for enterprise consumers who keep their own copy: uncharged, windowed on the publication date so
        an incremental pull is complete, and joinable onto the rest of ORTEX on ``ortexCid``.

        ``GET /api/v11/enterprise/bulk/altdata/fda_regulatory_events_published/``. Not charged. Plans:
        enterprise.

        Args:
            from_date: Inclusive start of the returned date window. Format: YYYY-MM-DD.
            region: Which instruments to return: a region name, a two-character ISO-2 country code, or "ALL"
                for the whole covered universe. Defaults to "US". An unrecognized value returns 400
                invalidRegion.
            market: Restrict the response to one market. Case-insensitive. This endpoint covers: `US`. Omit it
                to receive every market at once - the rows carry their own `market`, so one request is enough
                to chart all of them. An unrecognized value returns `400 invalidMarket` naming the accepted
                set.
            to_date: Inclusive end of the returned date window (defaults to today). Format: YYYY-MM-DD.
            series: Restrict the response to one measure within this dataset. Case-insensitive. Carried here:
                `complete_response_letters`, `warning_letters`, `first_generic_approvals`,
                `first_generic_brand_exposure`. Omit it to receive every measure. A slug is unique within a
                publisher rather than globally, so where several publishers in this dataset use the same one,
                pair it with `market` or `source` - an ambiguous slug returns `400 invalidSeries` naming the
                alternatives rather than guessing which country you meant.
            source: Restrict the response to one publisher. Case-insensitive. Feeding this endpoint:
                `fda_regulatory_events`. Most useful as the disambiguator for a series slug more than one
                publisher uses. An unrecognized value returns `400 invalidSource` naming the accepted set.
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
            An ``OrtexResponse`` whose rows carry ``company``, ``entityRef``, ``frequency``, ``market``,
            ``ortexCid``, ``periodDate``, ``publishedAt``, ``publisher``, ``retrievedAt``, ``seriesName``,
            ``seriesSlug``, ``sourceName``, ``sourceOrganization``, ``sourceReportUrl``, ``sourceSlug``,
            ``sourceUrl``, ``unit``, ``value``, ``valueText``, ``valueType``.
        """
        return self._call(
            "GET",
            "fda_regulatory_events_published/",
            params={
                "from_date": date_param(from_date),
                "region": region,
                "market": market,
                "to_date": date_param(to_date),
                "series": series,
                "source": source,
                "page": page,
                "page_size": page_size,
            },
            metered=False,
        )

    def federal_awards(
        self,
        *,
        region: str | None = None,
        market: str | None = None,
        date: DateLike | None = None,
        series: str | None = None,
        source: str | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """US federal contract and grant awards: snapshot.

        US federal contract and grant awards, for every covered company in a region, as it was known on one
        date. One request replaces a per-ticker fan-out over the Federal Awards dataset: each row is one
        company's latest published reading of one series for one entity it is reported under (a marque, a
        trial, a plant - named in ``entityRef``), with its ORTEX company id beside it. A company reported
        under several entities has one row per entity.

        Built for enterprise consumers: uncharged, and every row joins onto the rest of ORTEX on ``ortexCid``.

        ``GET /api/v11/enterprise/bulk/altdata/federal_awards/``. Not charged. Plans: enterprise.

        Args:
            region: Which instruments to return: a region name, a two-character ISO-2 country code, or "ALL"
                for the whole covered universe. Defaults to "US". An unrecognized value returns 400
                invalidRegion.
            market: Restrict the response to one market. Case-insensitive. This endpoint covers: `US`. Omit it
                to receive every market at once - the rows carry their own `market`, so one request is enough
                to chart all of them. An unrecognized value returns `400 invalidMarket` naming the accepted
                set.
            date: The single date to return data for (defaults to the latest available). Format: YYYY-MM-DD.
            series: Restrict the response to one measure within this dataset. Case-insensitive. Carried here:
                `contract_obligations`, `contract_new_awards`, `defense_contract_obligations`,
                `grant_obligations`, `grant_new_awards`. Omit it to receive every measure. A slug is unique
                within a publisher rather than globally, so where several publishers in this dataset use the
                same one, pair it with `market` or `source` - an ambiguous slug returns `400 invalidSeries`
                naming the alternatives rather than guessing which country you meant.
            source: Restrict the response to one publisher. Case-insensitive. Feeding this endpoint:
                `usaspending_awards`. Most useful as the disambiguator for a series slug more than one
                publisher uses. An unrecognized value returns `400 invalidSource` naming the accepted set.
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
            An ``OrtexResponse`` whose rows carry ``company``, ``date``, ``entityRef``, ``frequency``,
            ``market``, ``ortexCid``, ``periodDate``, ``publishedAt``, ``publisher``, ``retrievedAt``,
            ``seriesName``, ``seriesSlug``, ``sourceName``, ``sourceOrganization``, ``sourceReportUrl``,
            ``sourceSlug``, ``sourceUrl``, ``unit``, ``value``, ``valueText``, ``valueType``.
        """
        return self._call(
            "GET",
            "federal_awards/",
            params={
                "region": region,
                "market": market,
                "date": date_param(date),
                "series": series,
                "source": source,
                "page": page,
                "page_size": page_size,
            },
            metered=False,
        )

    def federal_awards_published(
        self,
        *,
        from_date: DateLike,
        region: str | None = None,
        market: str | None = None,
        to_date: DateLike | None = None,
        series: str | None = None,
        source: str | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """US federal contract and grant awards: releases.

        US federal contract and grant awards, as a feed: every reading in the Federal Awards dataset published
        in a date window, for every covered company in a region. Each row is one reading of one series for one
        entity a company is reported under (named in ``entityRef``), with its ORTEX company id beside it.

        Built for enterprise consumers who keep their own copy: uncharged, windowed on the publication date so
        an incremental pull is complete, and joinable onto the rest of ORTEX on ``ortexCid``.

        ``GET /api/v11/enterprise/bulk/altdata/federal_awards_published/``. Not charged. Plans: enterprise.

        Args:
            from_date: Inclusive start of the returned date window. Format: YYYY-MM-DD.
            region: Which instruments to return: a region name, a two-character ISO-2 country code, or "ALL"
                for the whole covered universe. Defaults to "US". An unrecognized value returns 400
                invalidRegion.
            market: Restrict the response to one market. Case-insensitive. This endpoint covers: `US`. Omit it
                to receive every market at once - the rows carry their own `market`, so one request is enough
                to chart all of them. An unrecognized value returns `400 invalidMarket` naming the accepted
                set.
            to_date: Inclusive end of the returned date window (defaults to today). Format: YYYY-MM-DD.
            series: Restrict the response to one measure within this dataset. Case-insensitive. Carried here:
                `contract_obligations`, `contract_new_awards`, `defense_contract_obligations`,
                `grant_obligations`, `grant_new_awards`. Omit it to receive every measure. A slug is unique
                within a publisher rather than globally, so where several publishers in this dataset use the
                same one, pair it with `market` or `source` - an ambiguous slug returns `400 invalidSeries`
                naming the alternatives rather than guessing which country you meant.
            source: Restrict the response to one publisher. Case-insensitive. Feeding this endpoint:
                `usaspending_awards`. Most useful as the disambiguator for a series slug more than one
                publisher uses. An unrecognized value returns `400 invalidSource` naming the accepted set.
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
            An ``OrtexResponse`` whose rows carry ``company``, ``entityRef``, ``frequency``, ``market``,
            ``ortexCid``, ``periodDate``, ``publishedAt``, ``publisher``, ``retrievedAt``, ``seriesName``,
            ``seriesSlug``, ``sourceName``, ``sourceOrganization``, ``sourceReportUrl``, ``sourceSlug``,
            ``sourceUrl``, ``unit``, ``value``, ``valueText``, ``valueType``.
        """
        return self._call(
            "GET",
            "federal_awards_published/",
            params={
                "from_date": date_param(from_date),
                "region": region,
                "market": market,
                "to_date": date_param(to_date),
                "series": series,
                "source": source,
                "page": page,
                "page_size": page_size,
            },
            metered=False,
        )

    def filing_red_flags(
        self,
        *,
        region: str | None = None,
        market: str | None = None,
        date: DateLike | None = None,
        series: str | None = None,
        source: str | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """Late filings, SEC comment letters, delistings and red-flag 8-Ks: snapshot.

        Late filings, SEC comment letters, delistings and red-flag 8-Ks, for every covered company in a
        region, as it was known on one date. One request replaces a per-ticker fan-out over the Filing Red
        Flags dataset: each row is one company's latest published reading of one series for one entity it is
        reported under (a marque, a trial, a plant - named in ``entityRef``), with its ORTEX company id beside
        it. A company reported under several entities has one row per entity.

        Built for enterprise consumers: uncharged, and every row joins onto the rest of ORTEX on ``ortexCid``.

        ``GET /api/v11/enterprise/bulk/altdata/filing_red_flags/``. Not charged. Plans: enterprise.

        Args:
            region: Which instruments to return: a region name, a two-character ISO-2 country code, or "ALL"
                for the whole covered universe. Defaults to "US". An unrecognized value returns 400
                invalidRegion.
            market: Restrict the response to one market. Case-insensitive. This endpoint covers: `US`. Omit it
                to receive every market at once - the rows carry their own `market`, so one request is enough
                to chart all of them. An unrecognized value returns `400 invalidMarket` naming the accepted
                set.
            date: The single date to return data for (defaults to the latest available). Format: YYYY-MM-DD.
            series: Restrict the response to one measure within this dataset. Case-insensitive. Carried here:
                `late_filing_annual`, `late_filing_quarterly`, `sec_comment_letter`,
                `comment_letter_response`, `delisting_exchange_removal`, `delisting_class_retired`,
                `delisting_issuer_withdrawal`, `form8k_auditor_change`, `form8k_non_reliance`,
                `form8k_listing_notice`, `form8k_obligation_acceleration`, `form8k_impairment` (and 2 more -
                see the Alt Data catalog). Omit it to receive every measure. A slug is unique within a
                publisher rather than globally, so where several publishers in this dataset use the same one,
                pair it with `market` or `source` - an ambiguous slug returns `400 invalidSeries` naming the
                alternatives rather than guessing which country you meant.
            source: Restrict the response to one publisher. Case-insensitive. Feeding this endpoint:
                `edgar_filing_events`. Most useful as the disambiguator for a series slug more than one
                publisher uses. An unrecognized value returns `400 invalidSource` naming the accepted set.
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
            An ``OrtexResponse`` whose rows carry ``company``, ``date``, ``entityRef``, ``frequency``,
            ``market``, ``ortexCid``, ``periodDate``, ``publishedAt``, ``publisher``, ``retrievedAt``,
            ``seriesName``, ``seriesSlug``, ``sourceName``, ``sourceOrganization``, ``sourceReportUrl``,
            ``sourceSlug``, ``sourceUrl``, ``unit``, ``value``, ``valueText``, ``valueType``.
        """
        return self._call(
            "GET",
            "filing_red_flags/",
            params={
                "region": region,
                "market": market,
                "date": date_param(date),
                "series": series,
                "source": source,
                "page": page,
                "page_size": page_size,
            },
            metered=False,
        )

    def filing_red_flags_published(
        self,
        *,
        from_date: DateLike,
        region: str | None = None,
        market: str | None = None,
        to_date: DateLike | None = None,
        series: str | None = None,
        source: str | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """Late filings, SEC comment letters, delistings and red-flag 8-Ks: releases.

        Late filings, SEC comment letters, delistings and red-flag 8-Ks, as a feed: every reading in the
        Filing Red Flags dataset published in a date window, for every covered company in a region. Each row
        is one reading of one series for one entity a company is reported under (named in ``entityRef``), with
        its ORTEX company id beside it.

        Built for enterprise consumers who keep their own copy: uncharged, windowed on the publication date so
        an incremental pull is complete, and joinable onto the rest of ORTEX on ``ortexCid``.

        ``GET /api/v11/enterprise/bulk/altdata/filing_red_flags_published/``. Not charged. Plans: enterprise.

        Args:
            from_date: Inclusive start of the returned date window. Format: YYYY-MM-DD.
            region: Which instruments to return: a region name, a two-character ISO-2 country code, or "ALL"
                for the whole covered universe. Defaults to "US". An unrecognized value returns 400
                invalidRegion.
            market: Restrict the response to one market. Case-insensitive. This endpoint covers: `US`. Omit it
                to receive every market at once - the rows carry their own `market`, so one request is enough
                to chart all of them. An unrecognized value returns `400 invalidMarket` naming the accepted
                set.
            to_date: Inclusive end of the returned date window (defaults to today). Format: YYYY-MM-DD.
            series: Restrict the response to one measure within this dataset. Case-insensitive. Carried here:
                `late_filing_annual`, `late_filing_quarterly`, `sec_comment_letter`,
                `comment_letter_response`, `delisting_exchange_removal`, `delisting_class_retired`,
                `delisting_issuer_withdrawal`, `form8k_auditor_change`, `form8k_non_reliance`,
                `form8k_listing_notice`, `form8k_obligation_acceleration`, `form8k_impairment` (and 2 more -
                see the Alt Data catalog). Omit it to receive every measure. A slug is unique within a
                publisher rather than globally, so where several publishers in this dataset use the same one,
                pair it with `market` or `source` - an ambiguous slug returns `400 invalidSeries` naming the
                alternatives rather than guessing which country you meant.
            source: Restrict the response to one publisher. Case-insensitive. Feeding this endpoint:
                `edgar_filing_events`. Most useful as the disambiguator for a series slug more than one
                publisher uses. An unrecognized value returns `400 invalidSource` naming the accepted set.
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
            An ``OrtexResponse`` whose rows carry ``company``, ``entityRef``, ``frequency``, ``market``,
            ``ortexCid``, ``periodDate``, ``publishedAt``, ``publisher``, ``retrievedAt``, ``seriesName``,
            ``seriesSlug``, ``sourceName``, ``sourceOrganization``, ``sourceReportUrl``, ``sourceSlug``,
            ``sourceUrl``, ``unit``, ``value``, ``valueText``, ``valueType``.
        """
        return self._call(
            "GET",
            "filing_red_flags_published/",
            params={
                "from_date": date_param(from_date),
                "region": region,
                "market": market,
                "to_date": date_param(to_date),
                "series": series,
                "source": source,
                "page": page,
                "page_size": page_size,
            },
            metered=False,
        )

    def futures_broker_financials(
        self,
        *,
        region: str | None = None,
        market: str | None = None,
        date: DateLike | None = None,
        series: str | None = None,
        source: str | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """Futures broker capital and customer funds: snapshot.

        Futures broker capital and customer funds, for every covered company in a region, as it was known on
        one date. One request replaces a per-ticker fan-out over the Futures Broker Financials dataset: each
        row is one company's latest published reading of one series for one entity it is reported under (a
        marque, a trial, a plant - named in ``entityRef``), with its ORTEX company id beside it. A company
        reported under several entities has one row per entity.

        Built for enterprise consumers: uncharged, and every row joins onto the rest of ORTEX on ``ortexCid``.

        ``GET /api/v11/enterprise/bulk/altdata/futures_broker_financials/``. Not charged. Plans: enterprise.

        Args:
            region: Which instruments to return: a region name, a two-character ISO-2 country code, or "ALL"
                for the whole covered universe. Defaults to "US". An unrecognized value returns 400
                invalidRegion.
            market: Restrict the response to one market. Case-insensitive. This endpoint covers: `US`. Omit it
                to receive every market at once - the rows carry their own `market`, so one request is enough
                to chart all of them. An unrecognized value returns `400 invalidMarket` naming the accepted
                set.
            date: The single date to return data for (defaults to the latest available). Format: YYYY-MM-DD.
            series: Restrict the response to one measure within this dataset. Case-insensitive. Carried here:
                `customer_seg_assets`, `excess_seg_funds`, `adjusted_net_capital`, `excess_net_capital`,
                `part30_secured_funds`, `cleared_swap_collateral`. Omit it to receive every measure. A slug is
                unique within a publisher rather than globally, so where several publishers in this dataset
                use the same one, pair it with `market` or `source` - an ambiguous slug returns `400
                invalidSeries` naming the alternatives rather than guessing which country you meant.
            source: Restrict the response to one publisher. Case-insensitive. Feeding this endpoint:
                `cftc_fcm_monthly`. Most useful as the disambiguator for a series slug more than one publisher
                uses. An unrecognized value returns `400 invalidSource` naming the accepted set.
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
            An ``OrtexResponse`` whose rows carry ``company``, ``date``, ``entityRef``, ``frequency``,
            ``market``, ``ortexCid``, ``periodDate``, ``publishedAt``, ``publisher``, ``retrievedAt``,
            ``seriesName``, ``seriesSlug``, ``sourceName``, ``sourceOrganization``, ``sourceReportUrl``,
            ``sourceSlug``, ``sourceUrl``, ``unit``, ``value``, ``valueText``, ``valueType``.
        """
        return self._call(
            "GET",
            "futures_broker_financials/",
            params={
                "region": region,
                "market": market,
                "date": date_param(date),
                "series": series,
                "source": source,
                "page": page,
                "page_size": page_size,
            },
            metered=False,
        )

    def futures_broker_financials_published(
        self,
        *,
        from_date: DateLike,
        region: str | None = None,
        market: str | None = None,
        to_date: DateLike | None = None,
        series: str | None = None,
        source: str | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """Futures broker capital and customer funds: releases.

        Futures broker capital and customer funds, as a feed: every reading in the Futures Broker Financials
        dataset published in a date window, for every covered company in a region. Each row is one reading of
        one series for one entity a company is reported under (named in ``entityRef``), with its ORTEX company
        id beside it.

        Built for enterprise consumers who keep their own copy: uncharged, windowed on the publication date so
        an incremental pull is complete, and joinable onto the rest of ORTEX on ``ortexCid``.

        ``GET /api/v11/enterprise/bulk/altdata/futures_broker_financials_published/``. Not charged. Plans:
        enterprise.

        Args:
            from_date: Inclusive start of the returned date window. Format: YYYY-MM-DD.
            region: Which instruments to return: a region name, a two-character ISO-2 country code, or "ALL"
                for the whole covered universe. Defaults to "US". An unrecognized value returns 400
                invalidRegion.
            market: Restrict the response to one market. Case-insensitive. This endpoint covers: `US`. Omit it
                to receive every market at once - the rows carry their own `market`, so one request is enough
                to chart all of them. An unrecognized value returns `400 invalidMarket` naming the accepted
                set.
            to_date: Inclusive end of the returned date window (defaults to today). Format: YYYY-MM-DD.
            series: Restrict the response to one measure within this dataset. Case-insensitive. Carried here:
                `customer_seg_assets`, `excess_seg_funds`, `adjusted_net_capital`, `excess_net_capital`,
                `part30_secured_funds`, `cleared_swap_collateral`. Omit it to receive every measure. A slug is
                unique within a publisher rather than globally, so where several publishers in this dataset
                use the same one, pair it with `market` or `source` - an ambiguous slug returns `400
                invalidSeries` naming the alternatives rather than guessing which country you meant.
            source: Restrict the response to one publisher. Case-insensitive. Feeding this endpoint:
                `cftc_fcm_monthly`. Most useful as the disambiguator for a series slug more than one publisher
                uses. An unrecognized value returns `400 invalidSource` naming the accepted set.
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
            An ``OrtexResponse`` whose rows carry ``company``, ``entityRef``, ``frequency``, ``market``,
            ``ortexCid``, ``periodDate``, ``publishedAt``, ``publisher``, ``retrievedAt``, ``seriesName``,
            ``seriesSlug``, ``sourceName``, ``sourceOrganization``, ``sourceReportUrl``, ``sourceSlug``,
            ``sourceUrl``, ``unit``, ``value``, ``valueText``, ``valueType``.
        """
        return self._call(
            "GET",
            "futures_broker_financials_published/",
            params={
                "from_date": date_param(from_date),
                "region": region,
                "market": market,
                "to_date": date_param(to_date),
                "series": series,
                "source": source,
                "page": page,
                "page_size": page_size,
            },
            metered=False,
        )

    def game_licenses(
        self,
        *,
        region: str | None = None,
        market: str | None = None,
        date: DateLike | None = None,
        series: str | None = None,
        source: str | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """Online game license approvals by operator: snapshot.

        Online game license approvals by operator, for every covered company in a region, as it was known on
        one date. One request replaces a per-ticker fan-out over the Game Licenses dataset: each row is one
        company's latest published reading of one series for one entity it is reported under (a marque, a
        trial, a plant - named in ``entityRef``), with its ORTEX company id beside it. A company reported
        under several entities has one row per entity.

        Built for enterprise consumers: uncharged, and every row joins onto the rest of ORTEX on ``ortexCid``.

        ``GET /api/v11/enterprise/bulk/altdata/game_licenses/``. Not charged. Plans: enterprise.

        Args:
            region: Which instruments to return: a region name, a two-character ISO-2 country code, or "ALL"
                for the whole covered universe. Defaults to "US". An unrecognized value returns 400
                invalidRegion.
            market: Restrict the response to one market. Case-insensitive. This endpoint covers: `CN`. Omit it
                to receive every market at once - the rows carry their own `market`, so one request is enough
                to chart all of them. An unrecognized value returns `400 invalidMarket` naming the accepted
                set.
            date: The single date to return data for (defaults to the latest available). Format: YYYY-MM-DD.
            series: Restrict the response to one measure within this dataset. Case-insensitive. Carried here:
                `domestic_approvals`, `domestic_approvals_total`, `imported_approvals`,
                `imported_approvals_total`. Omit it to receive every measure. A slug is unique within a
                publisher rather than globally, so where several publishers in this dataset use the same one,
                pair it with `market` or `source` - an ambiguous slug returns `400 invalidSeries` naming the
                alternatives rather than guessing which country you meant.
            source: Restrict the response to one publisher. Case-insensitive. Feeding this endpoint:
                `nppa_game_licences`. Most useful as the disambiguator for a series slug more than one
                publisher uses. An unrecognized value returns `400 invalidSource` naming the accepted set.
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
            An ``OrtexResponse`` whose rows carry ``company``, ``date``, ``entityRef``, ``frequency``,
            ``market``, ``ortexCid``, ``periodDate``, ``publishedAt``, ``publisher``, ``retrievedAt``,
            ``seriesName``, ``seriesSlug``, ``sourceName``, ``sourceOrganization``, ``sourceReportUrl``,
            ``sourceSlug``, ``sourceUrl``, ``unit``, ``value``, ``valueText``, ``valueType``.
        """
        return self._call(
            "GET",
            "game_licenses/",
            params={
                "region": region,
                "market": market,
                "date": date_param(date),
                "series": series,
                "source": source,
                "page": page,
                "page_size": page_size,
            },
            metered=False,
        )

    def game_licenses_published(
        self,
        *,
        from_date: DateLike,
        region: str | None = None,
        market: str | None = None,
        to_date: DateLike | None = None,
        series: str | None = None,
        source: str | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """Online game license approvals by operator: releases.

        Online game license approvals by operator, as a feed: every reading in the Game Licenses dataset
        published in a date window, for every covered company in a region. Each row is one reading of one
        series for one entity a company is reported under (named in ``entityRef``), with its ORTEX company id
        beside it.

        Built for enterprise consumers who keep their own copy: uncharged, windowed on the publication date so
        an incremental pull is complete, and joinable onto the rest of ORTEX on ``ortexCid``.

        ``GET /api/v11/enterprise/bulk/altdata/game_licenses_published/``. Not charged. Plans: enterprise.

        Args:
            from_date: Inclusive start of the returned date window. Format: YYYY-MM-DD.
            region: Which instruments to return: a region name, a two-character ISO-2 country code, or "ALL"
                for the whole covered universe. Defaults to "US". An unrecognized value returns 400
                invalidRegion.
            market: Restrict the response to one market. Case-insensitive. This endpoint covers: `CN`. Omit it
                to receive every market at once - the rows carry their own `market`, so one request is enough
                to chart all of them. An unrecognized value returns `400 invalidMarket` naming the accepted
                set.
            to_date: Inclusive end of the returned date window (defaults to today). Format: YYYY-MM-DD.
            series: Restrict the response to one measure within this dataset. Case-insensitive. Carried here:
                `domestic_approvals`, `domestic_approvals_total`, `imported_approvals`,
                `imported_approvals_total`. Omit it to receive every measure. A slug is unique within a
                publisher rather than globally, so where several publishers in this dataset use the same one,
                pair it with `market` or `source` - an ambiguous slug returns `400 invalidSeries` naming the
                alternatives rather than guessing which country you meant.
            source: Restrict the response to one publisher. Case-insensitive. Feeding this endpoint:
                `nppa_game_licences`. Most useful as the disambiguator for a series slug more than one
                publisher uses. An unrecognized value returns `400 invalidSource` naming the accepted set.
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
            An ``OrtexResponse`` whose rows carry ``company``, ``entityRef``, ``frequency``, ``market``,
            ``ortexCid``, ``periodDate``, ``publishedAt``, ``publisher``, ``retrievedAt``, ``seriesName``,
            ``seriesSlug``, ``sourceName``, ``sourceOrganization``, ``sourceReportUrl``, ``sourceSlug``,
            ``sourceUrl``, ``unit``, ``value``, ``valueText``, ``valueType``.
        """
        return self._call(
            "GET",
            "game_licenses_published/",
            params={
                "from_date": date_param(from_date),
                "region": region,
                "market": market,
                "to_date": date_param(to_date),
                "series": series,
                "source": source,
                "page": page,
                "page_size": page_size,
            },
            metered=False,
        )

    def gaming_revenue(
        self,
        *,
        region: str | None = None,
        market: str | None = None,
        date: DateLike | None = None,
        series: str | None = None,
        source: str | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """Gaming revenue and sports betting handle: snapshot.

        Gaming revenue and sports betting handle, for every covered company in a region, as it was known on
        one date. One request replaces a per-ticker fan-out over the Gaming Revenue dataset: each row is one
        company's latest published reading of one series for one entity it is reported under (a marque, a
        trial, a plant - named in ``entityRef``), with its ORTEX company id beside it. A company reported
        under several entities has one row per entity.

        Built for enterprise consumers: uncharged, and every row joins onto the rest of ORTEX on ``ortexCid``.

        ``GET /api/v11/enterprise/bulk/altdata/gaming_revenue/``. Not charged. Plans: enterprise.

        Args:
            region: Which instruments to return: a region name, a two-character ISO-2 country code, or "ALL"
                for the whole covered universe. Defaults to "US". An unrecognized value returns 400
                invalidRegion.
            market: Restrict the response to one market. Case-insensitive. This endpoint covers: `US-MA`,
                `US-NJ`, `US-NY`, `US-PA`. Omit it to receive every market at once - the rows carry their own
                `market`, so one request is enough to chart all of them. An unrecognized value returns `400
                invalidMarket` naming the accepted set.
            date: The single date to return data for (defaults to the latest available). Format: YYYY-MM-DD.
            series: Restrict the response to one measure within this dataset. Case-insensitive. Carried here:
                `nj_igaming_win`, `nj_online_sports_revenue`, `pa_online_sports_handle`,
                `pa_online_sports_revenue`, `pa_online_sports_promo_credits`,
                `pa_online_sports_taxable_revenue`, `pa_retail_sports_handle`,
                `pa_retail_sports_taxable_revenue`, `pa_igaming_slots_wagers`, `pa_igaming_slots_revenue`,
                `pa_igaming_tables_wagers`, `pa_igaming_tables_revenue` (and 9 more - see the Alt Data
                catalog). Omit it to receive every measure. A slug is unique within a publisher rather than
                globally, so where several publishers in this dataset use the same one, pair it with `market`
                or `source` - an ambiguous slug returns `400 invalidSeries` naming the alternatives rather
                than guessing which country you meant.
            source: Restrict the response to one publisher. Case-insensitive. Feeding this endpoint:
                `us_state_gaming`. Most useful as the disambiguator for a series slug more than one publisher
                uses. An unrecognized value returns `400 invalidSource` naming the accepted set.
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
            An ``OrtexResponse`` whose rows carry ``company``, ``date``, ``entityRef``, ``frequency``,
            ``market``, ``ortexCid``, ``periodDate``, ``publishedAt``, ``publisher``, ``retrievedAt``,
            ``seriesName``, ``seriesSlug``, ``sourceName``, ``sourceOrganization``, ``sourceReportUrl``,
            ``sourceSlug``, ``sourceUrl``, ``unit``, ``value``, ``valueText``, ``valueType``.
        """
        return self._call(
            "GET",
            "gaming_revenue/",
            params={
                "region": region,
                "market": market,
                "date": date_param(date),
                "series": series,
                "source": source,
                "page": page,
                "page_size": page_size,
            },
            metered=False,
        )

    def gaming_revenue_published(
        self,
        *,
        from_date: DateLike,
        region: str | None = None,
        market: str | None = None,
        to_date: DateLike | None = None,
        series: str | None = None,
        source: str | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """Gaming revenue and sports betting handle: releases.

        Gaming revenue and sports betting handle, as a feed: every reading in the Gaming Revenue dataset
        published in a date window, for every covered company in a region. Each row is one reading of one
        series for one entity a company is reported under (named in ``entityRef``), with its ORTEX company id
        beside it.

        Built for enterprise consumers who keep their own copy: uncharged, windowed on the publication date so
        an incremental pull is complete, and joinable onto the rest of ORTEX on ``ortexCid``.

        ``GET /api/v11/enterprise/bulk/altdata/gaming_revenue_published/``. Not charged. Plans: enterprise.

        Args:
            from_date: Inclusive start of the returned date window. Format: YYYY-MM-DD.
            region: Which instruments to return: a region name, a two-character ISO-2 country code, or "ALL"
                for the whole covered universe. Defaults to "US". An unrecognized value returns 400
                invalidRegion.
            market: Restrict the response to one market. Case-insensitive. This endpoint covers: `US-MA`,
                `US-NJ`, `US-NY`, `US-PA`. Omit it to receive every market at once - the rows carry their own
                `market`, so one request is enough to chart all of them. An unrecognized value returns `400
                invalidMarket` naming the accepted set.
            to_date: Inclusive end of the returned date window (defaults to today). Format: YYYY-MM-DD.
            series: Restrict the response to one measure within this dataset. Case-insensitive. Carried here:
                `nj_igaming_win`, `nj_online_sports_revenue`, `pa_online_sports_handle`,
                `pa_online_sports_revenue`, `pa_online_sports_promo_credits`,
                `pa_online_sports_taxable_revenue`, `pa_retail_sports_handle`,
                `pa_retail_sports_taxable_revenue`, `pa_igaming_slots_wagers`, `pa_igaming_slots_revenue`,
                `pa_igaming_tables_wagers`, `pa_igaming_tables_revenue` (and 9 more - see the Alt Data
                catalog). Omit it to receive every measure. A slug is unique within a publisher rather than
                globally, so where several publishers in this dataset use the same one, pair it with `market`
                or `source` - an ambiguous slug returns `400 invalidSeries` naming the alternatives rather
                than guessing which country you meant.
            source: Restrict the response to one publisher. Case-insensitive. Feeding this endpoint:
                `us_state_gaming`. Most useful as the disambiguator for a series slug more than one publisher
                uses. An unrecognized value returns `400 invalidSource` naming the accepted set.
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
            An ``OrtexResponse`` whose rows carry ``company``, ``entityRef``, ``frequency``, ``market``,
            ``ortexCid``, ``periodDate``, ``publishedAt``, ``publisher``, ``retrievedAt``, ``seriesName``,
            ``seriesSlug``, ``sourceName``, ``sourceOrganization``, ``sourceReportUrl``, ``sourceSlug``,
            ``sourceUrl``, ``unit``, ``value``, ``valueText``, ``valueType``.
        """
        return self._call(
            "GET",
            "gaming_revenue_published/",
            params={
                "from_date": date_param(from_date),
                "region": region,
                "market": market,
                "to_date": date_param(to_date),
                "series": series,
                "source": source,
                "page": page,
                "page_size": page_size,
            },
            metered=False,
        )

    def holder_distribution(
        self,
        *,
        region: str | None = None,
        market: str | None = None,
        date: DateLike | None = None,
        series: str | None = None,
        source: str | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """Shareholder counts by holding size: snapshot.

        Shareholder counts by holding size, for every covered company in a region, as it was known on one
        date. One request replaces a per-ticker fan-out over the Holder Distribution dataset: each row is one
        company's latest published reading of one series for one entity it is reported under (a marque, a
        trial, a plant - named in ``entityRef``), with its ORTEX company id beside it. A company reported
        under several entities has one row per entity.

        Built for enterprise consumers: uncharged, and every row joins onto the rest of ORTEX on ``ortexCid``.

        ``GET /api/v11/enterprise/bulk/altdata/holder_distribution/``. Not charged. Plans: enterprise.

        Args:
            region: Which instruments to return: a region name, a two-character ISO-2 country code, or "ALL"
                for the whole covered universe. Defaults to "US". An unrecognized value returns 400
                invalidRegion.
            market: Restrict the response to one market. Case-insensitive. This endpoint covers: `TW`. Omit it
                to receive every market at once - the rows carry their own `market`, so one request is enough
                to chart all of them. An unrecognized value returns `400 invalidMarket` naming the accepted
                set.
            date: The single date to return data for (defaults to the latest available). Format: YYYY-MM-DD.
            series: Restrict the response to one measure within this dataset. Case-insensitive. Carried here:
                `holders_total`, `holders_small`, `shares_small`, `shares_small_pct`, `holders_over_400_lots`,
                `shares_over_400_lots_pct`, `holders_over_1000_lots`, `shares_over_1000_lots_pct`. Omit it to
                receive every measure. A slug is unique within a publisher rather than globally, so where
                several publishers in this dataset use the same one, pair it with `market` or `source` - an
                ambiguous slug returns `400 invalidSeries` naming the alternatives rather than guessing which
                country you meant.
            source: Restrict the response to one publisher. Case-insensitive. Feeding this endpoint:
                `tdcc_holders`. Most useful as the disambiguator for a series slug more than one publisher
                uses. An unrecognized value returns `400 invalidSource` naming the accepted set.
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
            An ``OrtexResponse`` whose rows carry ``company``, ``date``, ``entityRef``, ``frequency``,
            ``market``, ``ortexCid``, ``periodDate``, ``publishedAt``, ``publisher``, ``retrievedAt``,
            ``seriesName``, ``seriesSlug``, ``sourceName``, ``sourceOrganization``, ``sourceReportUrl``,
            ``sourceSlug``, ``sourceUrl``, ``unit``, ``value``, ``valueText``, ``valueType``.
        """
        return self._call(
            "GET",
            "holder_distribution/",
            params={
                "region": region,
                "market": market,
                "date": date_param(date),
                "series": series,
                "source": source,
                "page": page,
                "page_size": page_size,
            },
            metered=False,
        )

    def holder_distribution_published(
        self,
        *,
        from_date: DateLike,
        region: str | None = None,
        market: str | None = None,
        to_date: DateLike | None = None,
        series: str | None = None,
        source: str | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """Shareholder counts by holding size: releases.

        Shareholder counts by holding size, as a feed: every reading in the Holder Distribution dataset
        published in a date window, for every covered company in a region. Each row is one reading of one
        series for one entity a company is reported under (named in ``entityRef``), with its ORTEX company id
        beside it.

        Built for enterprise consumers who keep their own copy: uncharged, windowed on the publication date so
        an incremental pull is complete, and joinable onto the rest of ORTEX on ``ortexCid``.

        ``GET /api/v11/enterprise/bulk/altdata/holder_distribution_published/``. Not charged. Plans:
        enterprise.

        Args:
            from_date: Inclusive start of the returned date window. Format: YYYY-MM-DD.
            region: Which instruments to return: a region name, a two-character ISO-2 country code, or "ALL"
                for the whole covered universe. Defaults to "US". An unrecognized value returns 400
                invalidRegion.
            market: Restrict the response to one market. Case-insensitive. This endpoint covers: `TW`. Omit it
                to receive every market at once - the rows carry their own `market`, so one request is enough
                to chart all of them. An unrecognized value returns `400 invalidMarket` naming the accepted
                set.
            to_date: Inclusive end of the returned date window (defaults to today). Format: YYYY-MM-DD.
            series: Restrict the response to one measure within this dataset. Case-insensitive. Carried here:
                `holders_total`, `holders_small`, `shares_small`, `shares_small_pct`, `holders_over_400_lots`,
                `shares_over_400_lots_pct`, `holders_over_1000_lots`, `shares_over_1000_lots_pct`. Omit it to
                receive every measure. A slug is unique within a publisher rather than globally, so where
                several publishers in this dataset use the same one, pair it with `market` or `source` - an
                ambiguous slug returns `400 invalidSeries` naming the alternatives rather than guessing which
                country you meant.
            source: Restrict the response to one publisher. Case-insensitive. Feeding this endpoint:
                `tdcc_holders`. Most useful as the disambiguator for a series slug more than one publisher
                uses. An unrecognized value returns `400 invalidSource` naming the accepted set.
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
            An ``OrtexResponse`` whose rows carry ``company``, ``entityRef``, ``frequency``, ``market``,
            ``ortexCid``, ``periodDate``, ``publishedAt``, ``publisher``, ``retrievedAt``, ``seriesName``,
            ``seriesSlug``, ``sourceName``, ``sourceOrganization``, ``sourceReportUrl``, ``sourceSlug``,
            ``sourceUrl``, ``unit``, ``value``, ``valueText``, ``valueType``.
        """
        return self._call(
            "GET",
            "holder_distribution_published/",
            params={
                "from_date": date_param(from_date),
                "region": region,
                "market": market,
                "to_date": date_param(to_date),
                "series": series,
                "source": source,
                "page": page,
                "page_size": page_size,
            },
            metered=False,
        )

    def insider_clusters(
        self,
        *,
        region: str | None = None,
        market: str | None = None,
        date: DateLike | None = None,
        series: str | None = None,
        source: str | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """Insider buying and selling clusters: snapshot.

        Insider buying and selling clusters, for every covered company in a region, as it was known on one
        date. One request replaces a per-ticker fan-out over the Insider Clusters dataset: each row is one
        company's latest published reading of one series for one entity it is reported under (a marque, a
        trial, a plant - named in ``entityRef``), with its ORTEX company id beside it. A company reported
        under several entities has one row per entity.

        Built for enterprise consumers: uncharged, and every row joins onto the rest of ORTEX on ``ortexCid``.

        ``GET /api/v11/enterprise/bulk/altdata/insider_clusters/``. Not charged. Plans: enterprise.

        Args:
            region: Which instruments to return: a region name, a two-character ISO-2 country code, or "ALL"
                for the whole covered universe. Defaults to "US". An unrecognized value returns 400
                invalidRegion.
            market: Restrict the response to one market. Case-insensitive. This endpoint covers: `US`. Omit it
                to receive every market at once - the rows carry their own `market`, so one request is enough
                to chart all of them. An unrecognized value returns `400 invalidMarket` naming the accepted
                set.
            date: The single date to return data for (defaults to the latest available). Format: YYYY-MM-DD.
            series: Restrict the response to one measure within this dataset. Case-insensitive. Carried here:
                `buy_cluster_insiders`, `buy_cluster_value`, `buy_cluster_first_in_years`,
                `sell_cluster_insiders`, `sell_cluster_value`. Omit it to receive every measure. A slug is
                unique within a publisher rather than globally, so where several publishers in this dataset
                use the same one, pair it with `market` or `source` - an ambiguous slug returns `400
                invalidSeries` naming the alternatives rather than guessing which country you meant.
            source: Restrict the response to one publisher. Case-insensitive. Feeding this endpoint:
                `form4_insider_clusters`. Most useful as the disambiguator for a series slug more than one
                publisher uses. An unrecognized value returns `400 invalidSource` naming the accepted set.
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
            An ``OrtexResponse`` whose rows carry ``company``, ``date``, ``entityRef``, ``frequency``,
            ``market``, ``ortexCid``, ``periodDate``, ``publishedAt``, ``publisher``, ``retrievedAt``,
            ``seriesName``, ``seriesSlug``, ``sourceName``, ``sourceOrganization``, ``sourceReportUrl``,
            ``sourceSlug``, ``sourceUrl``, ``unit``, ``value``, ``valueText``, ``valueType``.
        """
        return self._call(
            "GET",
            "insider_clusters/",
            params={
                "region": region,
                "market": market,
                "date": date_param(date),
                "series": series,
                "source": source,
                "page": page,
                "page_size": page_size,
            },
            metered=False,
        )

    def insider_clusters_published(
        self,
        *,
        from_date: DateLike,
        region: str | None = None,
        market: str | None = None,
        to_date: DateLike | None = None,
        series: str | None = None,
        source: str | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """Insider buying and selling clusters: releases.

        Insider buying and selling clusters, as a feed: every reading in the Insider Clusters dataset
        published in a date window, for every covered company in a region. Each row is one reading of one
        series for one entity a company is reported under (named in ``entityRef``), with its ORTEX company id
        beside it.

        Built for enterprise consumers who keep their own copy: uncharged, windowed on the publication date so
        an incremental pull is complete, and joinable onto the rest of ORTEX on ``ortexCid``.

        ``GET /api/v11/enterprise/bulk/altdata/insider_clusters_published/``. Not charged. Plans: enterprise.

        Args:
            from_date: Inclusive start of the returned date window. Format: YYYY-MM-DD.
            region: Which instruments to return: a region name, a two-character ISO-2 country code, or "ALL"
                for the whole covered universe. Defaults to "US". An unrecognized value returns 400
                invalidRegion.
            market: Restrict the response to one market. Case-insensitive. This endpoint covers: `US`. Omit it
                to receive every market at once - the rows carry their own `market`, so one request is enough
                to chart all of them. An unrecognized value returns `400 invalidMarket` naming the accepted
                set.
            to_date: Inclusive end of the returned date window (defaults to today). Format: YYYY-MM-DD.
            series: Restrict the response to one measure within this dataset. Case-insensitive. Carried here:
                `buy_cluster_insiders`, `buy_cluster_value`, `buy_cluster_first_in_years`,
                `sell_cluster_insiders`, `sell_cluster_value`. Omit it to receive every measure. A slug is
                unique within a publisher rather than globally, so where several publishers in this dataset
                use the same one, pair it with `market` or `source` - an ambiguous slug returns `400
                invalidSeries` naming the alternatives rather than guessing which country you meant.
            source: Restrict the response to one publisher. Case-insensitive. Feeding this endpoint:
                `form4_insider_clusters`. Most useful as the disambiguator for a series slug more than one
                publisher uses. An unrecognized value returns `400 invalidSource` naming the accepted set.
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
            An ``OrtexResponse`` whose rows carry ``company``, ``entityRef``, ``frequency``, ``market``,
            ``ortexCid``, ``periodDate``, ``publishedAt``, ``publisher``, ``retrievedAt``, ``seriesName``,
            ``seriesSlug``, ``sourceName``, ``sourceOrganization``, ``sourceReportUrl``, ``sourceSlug``,
            ``sourceUrl``, ``unit``, ``value``, ``valueText``, ``valueType``.
        """
        return self._call(
            "GET",
            "insider_clusters_published/",
            params={
                "from_date": date_param(from_date),
                "region": region,
                "market": market,
                "to_date": date_param(to_date),
                "series": series,
                "source": source,
                "page": page,
                "page_size": page_size,
            },
            metered=False,
        )

    def insurance_premiums(
        self,
        *,
        region: str | None = None,
        market: str | None = None,
        date: DateLike | None = None,
        series: str | None = None,
        source: str | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """Insurance premiums by insurer: snapshot.

        Insurance premiums by insurer, for every covered company in a region, as it was known on one date. One
        request replaces a per-ticker fan-out over the Insurance Premiums dataset: each row is one company's
        latest published reading of one series for one entity it is reported under (a marque, a trial, a
        plant - named in ``entityRef``), with its ORTEX company id beside it. A company reported under several
        entities has one row per entity.

        Built for enterprise consumers: uncharged, and every row joins onto the rest of ORTEX on ``ortexCid``.

        ``GET /api/v11/enterprise/bulk/altdata/insurance_premiums/``. Not charged. Plans: enterprise.

        Args:
            region: Which instruments to return: a region name, a two-character ISO-2 country code, or "ALL"
                for the whole covered universe. Defaults to "US". An unrecognized value returns 400
                invalidRegion.
            market: Restrict the response to one market. Case-insensitive. This endpoint covers: `IN`. Omit it
                to receive every market at once - the rows carry their own `market`, so one request is enough
                to chart all of them. An unrecognized value returns `400 invalidMarket` naming the accepted
                set.
            date: The single date to return data for (defaults to the latest available). Format: YYYY-MM-DD.
            series: Restrict the response to one measure within this dataset. Case-insensitive. Carried here:
                `life_first_year_premium`, `life_first_year_premium_ytd`, `life_individual_regular_premium`,
                `life_new_policies`, `life_lives_covered`, `life_sum_assured`, `life_market_share_pct`,
                `nonlife_gross_direct_premium`, `nonlife_gross_direct_premium_ytd`,
                `nonlife_market_share_pct`. Omit it to receive every measure. A slug is unique within a
                publisher rather than globally, so where several publishers in this dataset use the same one,
                pair it with `market` or `source` - an ambiguous slug returns `400 invalidSeries` naming the
                alternatives rather than guessing which country you meant.
            source: Restrict the response to one publisher. Case-insensitive. Feeding this endpoint:
                `irdai_premiums`. Most useful as the disambiguator for a series slug more than one publisher
                uses. An unrecognized value returns `400 invalidSource` naming the accepted set.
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
            An ``OrtexResponse`` whose rows carry ``company``, ``date``, ``entityRef``, ``frequency``,
            ``market``, ``ortexCid``, ``periodDate``, ``publishedAt``, ``publisher``, ``retrievedAt``,
            ``seriesName``, ``seriesSlug``, ``sourceName``, ``sourceOrganization``, ``sourceReportUrl``,
            ``sourceSlug``, ``sourceUrl``, ``unit``, ``value``, ``valueText``, ``valueType``.
        """
        return self._call(
            "GET",
            "insurance_premiums/",
            params={
                "region": region,
                "market": market,
                "date": date_param(date),
                "series": series,
                "source": source,
                "page": page,
                "page_size": page_size,
            },
            metered=False,
        )

    def insurance_premiums_published(
        self,
        *,
        from_date: DateLike,
        region: str | None = None,
        market: str | None = None,
        to_date: DateLike | None = None,
        series: str | None = None,
        source: str | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """Insurance premiums by insurer: releases.

        Insurance premiums by insurer, as a feed: every reading in the Insurance Premiums dataset published in
        a date window, for every covered company in a region. Each row is one reading of one series for one
        entity a company is reported under (named in ``entityRef``), with its ORTEX company id beside it.

        Built for enterprise consumers who keep their own copy: uncharged, windowed on the publication date so
        an incremental pull is complete, and joinable onto the rest of ORTEX on ``ortexCid``.

        ``GET /api/v11/enterprise/bulk/altdata/insurance_premiums_published/``. Not charged. Plans:
        enterprise.

        Args:
            from_date: Inclusive start of the returned date window. Format: YYYY-MM-DD.
            region: Which instruments to return: a region name, a two-character ISO-2 country code, or "ALL"
                for the whole covered universe. Defaults to "US". An unrecognized value returns 400
                invalidRegion.
            market: Restrict the response to one market. Case-insensitive. This endpoint covers: `IN`. Omit it
                to receive every market at once - the rows carry their own `market`, so one request is enough
                to chart all of them. An unrecognized value returns `400 invalidMarket` naming the accepted
                set.
            to_date: Inclusive end of the returned date window (defaults to today). Format: YYYY-MM-DD.
            series: Restrict the response to one measure within this dataset. Case-insensitive. Carried here:
                `life_first_year_premium`, `life_first_year_premium_ytd`, `life_individual_regular_premium`,
                `life_new_policies`, `life_lives_covered`, `life_sum_assured`, `life_market_share_pct`,
                `nonlife_gross_direct_premium`, `nonlife_gross_direct_premium_ytd`,
                `nonlife_market_share_pct`. Omit it to receive every measure. A slug is unique within a
                publisher rather than globally, so where several publishers in this dataset use the same one,
                pair it with `market` or `source` - an ambiguous slug returns `400 invalidSeries` naming the
                alternatives rather than guessing which country you meant.
            source: Restrict the response to one publisher. Case-insensitive. Feeding this endpoint:
                `irdai_premiums`. Most useful as the disambiguator for a series slug more than one publisher
                uses. An unrecognized value returns `400 invalidSource` naming the accepted set.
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
            An ``OrtexResponse`` whose rows carry ``company``, ``entityRef``, ``frequency``, ``market``,
            ``ortexCid``, ``periodDate``, ``publishedAt``, ``publisher``, ``retrievedAt``, ``seriesName``,
            ``seriesSlug``, ``sourceName``, ``sourceOrganization``, ``sourceReportUrl``, ``sourceSlug``,
            ``sourceUrl``, ``unit``, ``value``, ``valueText``, ``valueType``.
        """
        return self._call(
            "GET",
            "insurance_premiums_published/",
            params={
                "from_date": date_param(from_date),
                "region": region,
                "market": market,
                "to_date": date_param(to_date),
                "series": series,
                "source": source,
                "page": page,
                "page_size": page_size,
            },
            metered=False,
        )

    def layoff_notices(
        self,
        *,
        region: str | None = None,
        market: str | None = None,
        date: DateLike | None = None,
        series: str | None = None,
        source: str | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """WARN Act layoff and plant-closure notices: snapshot.

        WARN Act layoff and plant-closure notices, for every covered company in a region, as it was known on
        one date. One request replaces a per-ticker fan-out over the Layoff Notices dataset: each row is one
        company's latest published reading of one series for one entity it is reported under (a marque, a
        trial, a plant - named in ``entityRef``), with its ORTEX company id beside it. A company reported
        under several entities has one row per entity.

        Built for enterprise consumers: uncharged, and every row joins onto the rest of ORTEX on ``ortexCid``.

        ``GET /api/v11/enterprise/bulk/altdata/layoff_notices/``. Not charged. Plans: enterprise.

        Args:
            region: Which instruments to return: a region name, a two-character ISO-2 country code, or "ALL"
                for the whole covered universe. Defaults to "US". An unrecognized value returns 400
                invalidRegion.
            market: Restrict the response to one market. Case-insensitive. This endpoint covers: `US`. Omit it
                to receive every market at once - the rows carry their own `market`, so one request is enough
                to chart all of them. An unrecognized value returns `400 invalidMarket` naming the accepted
                set.
            date: The single date to return data for (defaults to the latest available). Format: YYYY-MM-DD.
            series: Restrict the response to one measure within this dataset. Case-insensitive. Carried here:
                `warn_employees_affected`, `warn_notice_count`. Omit it to receive every measure. A slug is
                unique within a publisher rather than globally, so where several publishers in this dataset
                use the same one, pair it with `market` or `source` - an ambiguous slug returns `400
                invalidSeries` naming the alternatives rather than guessing which country you meant.
            source: Restrict the response to one publisher. Case-insensitive. Feeding this endpoint:
                `warn_notices`. Most useful as the disambiguator for a series slug more than one publisher
                uses. An unrecognized value returns `400 invalidSource` naming the accepted set.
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
            An ``OrtexResponse`` whose rows carry ``company``, ``date``, ``entityRef``, ``frequency``,
            ``market``, ``ortexCid``, ``periodDate``, ``publishedAt``, ``publisher``, ``retrievedAt``,
            ``seriesName``, ``seriesSlug``, ``sourceName``, ``sourceOrganization``, ``sourceReportUrl``,
            ``sourceSlug``, ``sourceUrl``, ``unit``, ``value``, ``valueText``, ``valueType``.
        """
        return self._call(
            "GET",
            "layoff_notices/",
            params={
                "region": region,
                "market": market,
                "date": date_param(date),
                "series": series,
                "source": source,
                "page": page,
                "page_size": page_size,
            },
            metered=False,
        )

    def layoff_notices_published(
        self,
        *,
        from_date: DateLike,
        region: str | None = None,
        market: str | None = None,
        to_date: DateLike | None = None,
        series: str | None = None,
        source: str | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """WARN Act layoff and plant-closure notices: releases.

        WARN Act layoff and plant-closure notices, as a feed: every reading in the Layoff Notices dataset
        published in a date window, for every covered company in a region. Each row is one reading of one
        series for one entity a company is reported under (named in ``entityRef``), with its ORTEX company id
        beside it.

        Built for enterprise consumers who keep their own copy: uncharged, windowed on the publication date so
        an incremental pull is complete, and joinable onto the rest of ORTEX on ``ortexCid``.

        ``GET /api/v11/enterprise/bulk/altdata/layoff_notices_published/``. Not charged. Plans: enterprise.

        Args:
            from_date: Inclusive start of the returned date window. Format: YYYY-MM-DD.
            region: Which instruments to return: a region name, a two-character ISO-2 country code, or "ALL"
                for the whole covered universe. Defaults to "US". An unrecognized value returns 400
                invalidRegion.
            market: Restrict the response to one market. Case-insensitive. This endpoint covers: `US`. Omit it
                to receive every market at once - the rows carry their own `market`, so one request is enough
                to chart all of them. An unrecognized value returns `400 invalidMarket` naming the accepted
                set.
            to_date: Inclusive end of the returned date window (defaults to today). Format: YYYY-MM-DD.
            series: Restrict the response to one measure within this dataset. Case-insensitive. Carried here:
                `warn_employees_affected`, `warn_notice_count`. Omit it to receive every measure. A slug is
                unique within a publisher rather than globally, so where several publishers in this dataset
                use the same one, pair it with `market` or `source` - an ambiguous slug returns `400
                invalidSeries` naming the alternatives rather than guessing which country you meant.
            source: Restrict the response to one publisher. Case-insensitive. Feeding this endpoint:
                `warn_notices`. Most useful as the disambiguator for a series slug more than one publisher
                uses. An unrecognized value returns `400 invalidSource` naming the accepted set.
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
            An ``OrtexResponse`` whose rows carry ``company``, ``entityRef``, ``frequency``, ``market``,
            ``ortexCid``, ``periodDate``, ``publishedAt``, ``publisher``, ``retrievedAt``, ``seriesName``,
            ``seriesSlug``, ``sourceName``, ``sourceOrganization``, ``sourceReportUrl``, ``sourceSlug``,
            ``sourceUrl``, ``unit``, ``value``, ``valueText``, ``valueType``.
        """
        return self._call(
            "GET",
            "layoff_notices_published/",
            params={
                "from_date": date_param(from_date),
                "region": region,
                "market": market,
                "to_date": date_param(to_date),
                "series": series,
                "source": source,
                "page": page,
                "page_size": page_size,
            },
            metered=False,
        )

    def listing_risk(
        self,
        *,
        region: str | None = None,
        market: str | None = None,
        date: DateLike | None = None,
        series: str | None = None,
        source: str | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """Listing risk: exchange deficiency lists, trading halts and ORTEX listing status: snapshot.

        Listing risk: exchange deficiency lists, trading halts and ORTEX listing status, for every covered
        company in a region, as it was known on one date. One request replaces a per-ticker fan-out over the
        Listing Risk dataset: each row is one company's latest published reading of one series for one entity
        it is reported under (a marque, a trial, a plant - named in ``entityRef``), with its ORTEX company id
        beside it. A company reported under several entities has one row per entity.

        Built for enterprise consumers: uncharged, and every row joins onto the rest of ORTEX on ``ortexCid``.

        ``GET /api/v11/enterprise/bulk/altdata/listing_risk/``. Not charged. Plans: enterprise.

        Args:
            region: Which instruments to return: a region name, a two-character ISO-2 country code, or "ALL"
                for the whole covered universe. Defaults to "US". An unrecognized value returns 400
                invalidRegion.
            market: Restrict the response to one market. Case-insensitive. This endpoint covers: `US`. Omit it
                to receive every market at once - the rows carry their own `market`, so one request is enough
                to chart all of them. An unrecognized value returns `400 invalidMarket` naming the accepted
                set.
            date: The single date to return data for (defaults to the latest available). Format: YYYY-MM-DD.
            series: Restrict the response to one measure within this dataset. Case-insensitive. Carried here:
                `listing_status`, `days_since_notice`, `deficient_bid_price`, `deficient_financial_standard`,
                `deficient_late_filing`, `deficient_other`, `days_halted`, `days_since_delisting_notice`,
                `listing_risk_events`, `noncompliant_deficiencies`, `notice_bid_price`,
                `notice_financial_standard` (and 9 more - see the Alt Data catalog). Omit it to receive every
                measure. A slug is unique within a publisher rather than globally, so where several publishers
                in this dataset use the same one, pair it with `market` or `source` - an ambiguous slug
                returns `400 invalidSeries` naming the alternatives rather than guessing which country you
                meant.
            source: Restrict the response to one publisher. Case-insensitive. Feeding this endpoint:
                `ortex_listing_risk`, `exchange_noncompliance`, `nasdaq_trade_halts`. Most useful as the
                disambiguator for a series slug more than one publisher uses. An unrecognized value returns
                `400 invalidSource` naming the accepted set.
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
            An ``OrtexResponse`` whose rows carry ``company``, ``date``, ``entityRef``, ``frequency``,
            ``market``, ``ortexCid``, ``periodDate``, ``publishedAt``, ``publisher``, ``retrievedAt``,
            ``seriesName``, ``seriesSlug``, ``sourceName``, ``sourceOrganization``, ``sourceReportUrl``,
            ``sourceSlug``, ``sourceUrl``, ``unit``, ``value``, ``valueText``, ``valueType``.
        """
        return self._call(
            "GET",
            "listing_risk/",
            params={
                "region": region,
                "market": market,
                "date": date_param(date),
                "series": series,
                "source": source,
                "page": page,
                "page_size": page_size,
            },
            metered=False,
        )

    def listing_risk_published(
        self,
        *,
        from_date: DateLike,
        region: str | None = None,
        market: str | None = None,
        to_date: DateLike | None = None,
        series: str | None = None,
        source: str | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """Listing risk: exchange deficiency lists, trading halts and ORTEX listing status: releases.

        Listing risk: exchange deficiency lists, trading halts and ORTEX listing status, as a feed: every
        reading in the Listing Risk dataset published in a date window, for every covered company in a region.
        Each row is one reading of one series for one entity a company is reported under (named in
        ``entityRef``), with its ORTEX company id beside it.

        Built for enterprise consumers who keep their own copy: uncharged, windowed on the publication date so
        an incremental pull is complete, and joinable onto the rest of ORTEX on ``ortexCid``.

        ``GET /api/v11/enterprise/bulk/altdata/listing_risk_published/``. Not charged. Plans: enterprise.

        Args:
            from_date: Inclusive start of the returned date window. Format: YYYY-MM-DD.
            region: Which instruments to return: a region name, a two-character ISO-2 country code, or "ALL"
                for the whole covered universe. Defaults to "US". An unrecognized value returns 400
                invalidRegion.
            market: Restrict the response to one market. Case-insensitive. This endpoint covers: `US`. Omit it
                to receive every market at once - the rows carry their own `market`, so one request is enough
                to chart all of them. An unrecognized value returns `400 invalidMarket` naming the accepted
                set.
            to_date: Inclusive end of the returned date window (defaults to today). Format: YYYY-MM-DD.
            series: Restrict the response to one measure within this dataset. Case-insensitive. Carried here:
                `listing_status`, `days_since_notice`, `deficient_bid_price`, `deficient_financial_standard`,
                `deficient_late_filing`, `deficient_other`, `days_halted`, `days_since_delisting_notice`,
                `listing_risk_events`, `noncompliant_deficiencies`, `notice_bid_price`,
                `notice_financial_standard` (and 9 more - see the Alt Data catalog). Omit it to receive every
                measure. A slug is unique within a publisher rather than globally, so where several publishers
                in this dataset use the same one, pair it with `market` or `source` - an ambiguous slug
                returns `400 invalidSeries` naming the alternatives rather than guessing which country you
                meant.
            source: Restrict the response to one publisher. Case-insensitive. Feeding this endpoint:
                `ortex_listing_risk`, `exchange_noncompliance`, `nasdaq_trade_halts`. Most useful as the
                disambiguator for a series slug more than one publisher uses. An unrecognized value returns
                `400 invalidSource` naming the accepted set.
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
            An ``OrtexResponse`` whose rows carry ``company``, ``entityRef``, ``frequency``, ``market``,
            ``ortexCid``, ``periodDate``, ``publishedAt``, ``publisher``, ``retrievedAt``, ``seriesName``,
            ``seriesSlug``, ``sourceName``, ``sourceOrganization``, ``sourceReportUrl``, ``sourceSlug``,
            ``sourceUrl``, ``unit``, ``value``, ``valueText``, ``valueType``.
        """
        return self._call(
            "GET",
            "listing_risk_published/",
            params={
                "from_date": date_param(from_date),
                "region": region,
                "market": market,
                "to_date": date_param(to_date),
                "series": series,
                "source": source,
                "page": page,
                "page_size": page_size,
            },
            metered=False,
        )

    def llm_token_prices(
        self,
        *,
        region: str | None = None,
        market: str | None = None,
        date: DateLike | None = None,
        series: str | None = None,
        source: str | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """LLM token prices and the ORTEX token price index: snapshot.

        LLM token prices and the ORTEX token price index, for every covered company in a region, as it was
        known on one date. One request replaces a per-ticker fan-out over the LLM Token Prices dataset: each
        row is one company's latest published reading of one series for one entity it is reported under (a
        marque, a trial, a plant - named in ``entityRef``), with its ORTEX company id beside it. A company
        reported under several entities has one row per entity.

        Built for enterprise consumers: uncharged, and every row joins onto the rest of ORTEX on ``ortexCid``.

        ``GET /api/v11/enterprise/bulk/altdata/llm_token_prices/``. Not charged. Plans: enterprise.

        Args:
            region: Which instruments to return: a region name, a two-character ISO-2 country code, or "ALL"
                for the whole covered universe. Defaults to "US". An unrecognized value returns 400
                invalidRegion.
            market: Restrict the response to one market. Case-insensitive. This endpoint covers: `GLOBAL`.
                Omit it to receive every market at once - the rows carry their own `market`, so one request is
                enough to chart all of them. An unrecognized value returns `400 invalidMarket` naming the
                accepted set.
            date: The single date to return data for (defaults to the latest available). Format: YYYY-MM-DD.
            series: Restrict the response to one measure within this dataset. Case-insensitive. Carried here:
                `output_price`, `input_price`, `cached_input_price`, `context_window`, `list_output_price`,
                `list_input_price`, `list_cached_input_price`, `list_context_window`,
                `provider_median_output_price`, `provider_median_input_price`, `provider_lowest_output_price`,
                `provider_lowest_input_price` (and 1 more - see the Alt Data catalog). Omit it to receive
                every measure. A slug is unique within a publisher rather than globally, so where several
                publishers in this dataset use the same one, pair it with `market` or `source` - an ambiguous
                slug returns `400 invalidSeries` naming the alternatives rather than guessing which country
                you meant.
            source: Restrict the response to one publisher. Case-insensitive. Feeding this endpoint:
                `llm_token_prices_by_company`. Most useful as the disambiguator for a series slug more than
                one publisher uses. An unrecognized value returns `400 invalidSource` naming the accepted set.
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
            An ``OrtexResponse`` whose rows carry ``company``, ``date``, ``entityRef``, ``frequency``,
            ``market``, ``ortexCid``, ``periodDate``, ``publishedAt``, ``publisher``, ``retrievedAt``,
            ``seriesName``, ``seriesSlug``, ``sourceName``, ``sourceOrganization``, ``sourceReportUrl``,
            ``sourceSlug``, ``sourceUrl``, ``unit``, ``value``, ``valueText``, ``valueType``.
        """
        return self._call(
            "GET",
            "llm_token_prices/",
            params={
                "region": region,
                "market": market,
                "date": date_param(date),
                "series": series,
                "source": source,
                "page": page,
                "page_size": page_size,
            },
            metered=False,
        )

    def llm_token_prices_published(
        self,
        *,
        from_date: DateLike,
        region: str | None = None,
        market: str | None = None,
        to_date: DateLike | None = None,
        series: str | None = None,
        source: str | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """LLM token prices and the ORTEX token price index: releases.

        LLM token prices and the ORTEX token price index, as a feed: every reading in the LLM Token Prices
        dataset published in a date window, for every covered company in a region. Each row is one reading of
        one series for one entity a company is reported under (named in ``entityRef``), with its ORTEX company
        id beside it.

        Built for enterprise consumers who keep their own copy: uncharged, windowed on the publication date so
        an incremental pull is complete, and joinable onto the rest of ORTEX on ``ortexCid``.

        ``GET /api/v11/enterprise/bulk/altdata/llm_token_prices_published/``. Not charged. Plans: enterprise.

        Args:
            from_date: Inclusive start of the returned date window. Format: YYYY-MM-DD.
            region: Which instruments to return: a region name, a two-character ISO-2 country code, or "ALL"
                for the whole covered universe. Defaults to "US". An unrecognized value returns 400
                invalidRegion.
            market: Restrict the response to one market. Case-insensitive. This endpoint covers: `GLOBAL`.
                Omit it to receive every market at once - the rows carry their own `market`, so one request is
                enough to chart all of them. An unrecognized value returns `400 invalidMarket` naming the
                accepted set.
            to_date: Inclusive end of the returned date window (defaults to today). Format: YYYY-MM-DD.
            series: Restrict the response to one measure within this dataset. Case-insensitive. Carried here:
                `output_price`, `input_price`, `cached_input_price`, `context_window`, `list_output_price`,
                `list_input_price`, `list_cached_input_price`, `list_context_window`,
                `provider_median_output_price`, `provider_median_input_price`, `provider_lowest_output_price`,
                `provider_lowest_input_price` (and 1 more - see the Alt Data catalog). Omit it to receive
                every measure. A slug is unique within a publisher rather than globally, so where several
                publishers in this dataset use the same one, pair it with `market` or `source` - an ambiguous
                slug returns `400 invalidSeries` naming the alternatives rather than guessing which country
                you meant.
            source: Restrict the response to one publisher. Case-insensitive. Feeding this endpoint:
                `llm_token_prices_by_company`. Most useful as the disambiguator for a series slug more than
                one publisher uses. An unrecognized value returns `400 invalidSource` naming the accepted set.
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
            An ``OrtexResponse`` whose rows carry ``company``, ``entityRef``, ``frequency``, ``market``,
            ``ortexCid``, ``periodDate``, ``publishedAt``, ``publisher``, ``retrievedAt``, ``seriesName``,
            ``seriesSlug``, ``sourceName``, ``sourceOrganization``, ``sourceReportUrl``, ``sourceSlug``,
            ``sourceUrl``, ``unit``, ``value``, ``valueText``, ``valueType``.
        """
        return self._call(
            "GET",
            "llm_token_prices_published/",
            params={
                "from_date": date_param(from_date),
                "region": region,
                "market": market,
                "to_date": date_param(to_date),
                "series": series,
                "source": source,
                "page": page,
                "page_size": page_size,
            },
            metered=False,
        )

    def llm_token_volume(
        self,
        *,
        region: str | None = None,
        market: str | None = None,
        date: DateLike | None = None,
        series: str | None = None,
        source: str | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """LLM token volume by model: snapshot.

        LLM token volume by model, for every covered company in a region, as it was known on one date. One
        request replaces a per-ticker fan-out over the LLM Token Volume dataset: each row is one company's
        latest published reading of one series for one entity it is reported under (a marque, a trial, a
        plant - named in ``entityRef``), with its ORTEX company id beside it. A company reported under several
        entities has one row per entity.

        Built for enterprise consumers: uncharged, and every row joins onto the rest of ORTEX on ``ortexCid``.

        ``GET /api/v11/enterprise/bulk/altdata/llm_token_volume/``. Not charged. Plans: enterprise.

        Args:
            region: Which instruments to return: a region name, a two-character ISO-2 country code, or "ALL"
                for the whole covered universe. Defaults to "US". An unrecognized value returns 400
                invalidRegion.
            market: Restrict the response to one market. Case-insensitive. This endpoint covers: `GLOBAL`.
                Omit it to receive every market at once - the rows carry their own `market`, so one request is
                enough to chart all of them. An unrecognized value returns `400 invalidMarket` naming the
                accepted set.
            date: The single date to return data for (defaults to the latest available). Format: YYYY-MM-DD.
            series: Restrict the response to one measure within this dataset. Case-insensitive. Carried here:
                `author_tokens`, `model_tokens`. Omit it to receive every measure. A slug is unique within a
                publisher rather than globally, so where several publishers in this dataset use the same one,
                pair it with `market` or `source` - an ambiguous slug returns `400 invalidSeries` naming the
                alternatives rather than guessing which country you meant.
            source: Restrict the response to one publisher. Case-insensitive. Feeding this endpoint:
                `openrouter_token_volume_by_company`. Most useful as the disambiguator for a series slug more
                than one publisher uses. An unrecognized value returns `400 invalidSource` naming the accepted
                set.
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
            An ``OrtexResponse`` whose rows carry ``company``, ``date``, ``entityRef``, ``frequency``,
            ``market``, ``ortexCid``, ``periodDate``, ``publishedAt``, ``publisher``, ``retrievedAt``,
            ``seriesName``, ``seriesSlug``, ``sourceName``, ``sourceOrganization``, ``sourceReportUrl``,
            ``sourceSlug``, ``sourceUrl``, ``unit``, ``value``, ``valueText``, ``valueType``.
        """
        return self._call(
            "GET",
            "llm_token_volume/",
            params={
                "region": region,
                "market": market,
                "date": date_param(date),
                "series": series,
                "source": source,
                "page": page,
                "page_size": page_size,
            },
            metered=False,
        )

    def llm_token_volume_published(
        self,
        *,
        from_date: DateLike,
        region: str | None = None,
        market: str | None = None,
        to_date: DateLike | None = None,
        series: str | None = None,
        source: str | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """LLM token volume by model: releases.

        LLM token volume by model, as a feed: every reading in the LLM Token Volume dataset published in a
        date window, for every covered company in a region. Each row is one reading of one series for one
        entity a company is reported under (named in ``entityRef``), with its ORTEX company id beside it.

        Built for enterprise consumers who keep their own copy: uncharged, windowed on the publication date so
        an incremental pull is complete, and joinable onto the rest of ORTEX on ``ortexCid``.

        ``GET /api/v11/enterprise/bulk/altdata/llm_token_volume_published/``. Not charged. Plans: enterprise.

        Args:
            from_date: Inclusive start of the returned date window. Format: YYYY-MM-DD.
            region: Which instruments to return: a region name, a two-character ISO-2 country code, or "ALL"
                for the whole covered universe. Defaults to "US". An unrecognized value returns 400
                invalidRegion.
            market: Restrict the response to one market. Case-insensitive. This endpoint covers: `GLOBAL`.
                Omit it to receive every market at once - the rows carry their own `market`, so one request is
                enough to chart all of them. An unrecognized value returns `400 invalidMarket` naming the
                accepted set.
            to_date: Inclusive end of the returned date window (defaults to today). Format: YYYY-MM-DD.
            series: Restrict the response to one measure within this dataset. Case-insensitive. Carried here:
                `author_tokens`, `model_tokens`. Omit it to receive every measure. A slug is unique within a
                publisher rather than globally, so where several publishers in this dataset use the same one,
                pair it with `market` or `source` - an ambiguous slug returns `400 invalidSeries` naming the
                alternatives rather than guessing which country you meant.
            source: Restrict the response to one publisher. Case-insensitive. Feeding this endpoint:
                `openrouter_token_volume_by_company`. Most useful as the disambiguator for a series slug more
                than one publisher uses. An unrecognized value returns `400 invalidSource` naming the accepted
                set.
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
            An ``OrtexResponse`` whose rows carry ``company``, ``entityRef``, ``frequency``, ``market``,
            ``ortexCid``, ``periodDate``, ``publishedAt``, ``publisher``, ``retrievedAt``, ``seriesName``,
            ``seriesSlug``, ``sourceName``, ``sourceOrganization``, ``sourceReportUrl``, ``sourceSlug``,
            ``sourceUrl``, ``unit``, ``value``, ``valueText``, ``valueType``.
        """
        return self._call(
            "GET",
            "llm_token_volume_published/",
            params={
                "from_date": date_param(from_date),
                "region": region,
                "market": market,
                "to_date": date_param(to_date),
                "series": series,
                "source": source,
                "page": page,
                "page_size": page_size,
            },
            metered=False,
        )

    def medical_devices(
        self,
        *,
        region: str | None = None,
        market: str | None = None,
        date: DateLike | None = None,
        series: str | None = None,
        source: str | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """Medical device clearances and recalls: snapshot.

        Medical device clearances and recalls, for every covered company in a region, as it was known on one
        date. One request replaces a per-ticker fan-out over the Medical Devices dataset: each row is one
        company's latest published reading of one series for one entity it is reported under (a marque, a
        trial, a plant - named in ``entityRef``), with its ORTEX company id beside it. A company reported
        under several entities has one row per entity.

        Built for enterprise consumers: uncharged, and every row joins onto the rest of ORTEX on ``ortexCid``.

        ``GET /api/v11/enterprise/bulk/altdata/medical_devices/``. Not charged. Plans: enterprise.

        Args:
            region: Which instruments to return: a region name, a two-character ISO-2 country code, or "ALL"
                for the whole covered universe. Defaults to "US". An unrecognized value returns 400
                invalidRegion.
            market: Restrict the response to one market. Case-insensitive. This endpoint covers: `US`. Omit it
                to receive every market at once - the rows carry their own `market`, so one request is enough
                to chart all of them. An unrecognized value returns `400 invalidMarket` naming the accepted
                set.
            date: The single date to return data for (defaults to the latest available). Format: YYYY-MM-DD.
            series: Restrict the response to one measure within this dataset. Case-insensitive. Carried here:
                `device_510k_clearances`, `device_recalls`. Omit it to receive every measure. A slug is unique
                within a publisher rather than globally, so where several publishers in this dataset use the
                same one, pair it with `market` or `source` - an ambiguous slug returns `400 invalidSeries`
                naming the alternatives rather than guessing which country you meant.
            source: Restrict the response to one publisher. Case-insensitive. Feeding this endpoint:
                `openfda_devices`. Most useful as the disambiguator for a series slug more than one publisher
                uses. An unrecognized value returns `400 invalidSource` naming the accepted set.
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
            An ``OrtexResponse`` whose rows carry ``company``, ``date``, ``entityRef``, ``frequency``,
            ``market``, ``ortexCid``, ``periodDate``, ``publishedAt``, ``publisher``, ``retrievedAt``,
            ``seriesName``, ``seriesSlug``, ``sourceName``, ``sourceOrganization``, ``sourceReportUrl``,
            ``sourceSlug``, ``sourceUrl``, ``unit``, ``value``, ``valueText``, ``valueType``.
        """
        return self._call(
            "GET",
            "medical_devices/",
            params={
                "region": region,
                "market": market,
                "date": date_param(date),
                "series": series,
                "source": source,
                "page": page,
                "page_size": page_size,
            },
            metered=False,
        )

    def medical_devices_published(
        self,
        *,
        from_date: DateLike,
        region: str | None = None,
        market: str | None = None,
        to_date: DateLike | None = None,
        series: str | None = None,
        source: str | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """Medical device clearances and recalls: releases.

        Medical device clearances and recalls, as a feed: every reading in the Medical Devices dataset
        published in a date window, for every covered company in a region. Each row is one reading of one
        series for one entity a company is reported under (named in ``entityRef``), with its ORTEX company id
        beside it.

        Built for enterprise consumers who keep their own copy: uncharged, windowed on the publication date so
        an incremental pull is complete, and joinable onto the rest of ORTEX on ``ortexCid``.

        ``GET /api/v11/enterprise/bulk/altdata/medical_devices_published/``. Not charged. Plans: enterprise.

        Args:
            from_date: Inclusive start of the returned date window. Format: YYYY-MM-DD.
            region: Which instruments to return: a region name, a two-character ISO-2 country code, or "ALL"
                for the whole covered universe. Defaults to "US". An unrecognized value returns 400
                invalidRegion.
            market: Restrict the response to one market. Case-insensitive. This endpoint covers: `US`. Omit it
                to receive every market at once - the rows carry their own `market`, so one request is enough
                to chart all of them. An unrecognized value returns `400 invalidMarket` naming the accepted
                set.
            to_date: Inclusive end of the returned date window (defaults to today). Format: YYYY-MM-DD.
            series: Restrict the response to one measure within this dataset. Case-insensitive. Carried here:
                `device_510k_clearances`, `device_recalls`. Omit it to receive every measure. A slug is unique
                within a publisher rather than globally, so where several publishers in this dataset use the
                same one, pair it with `market` or `source` - an ambiguous slug returns `400 invalidSeries`
                naming the alternatives rather than guessing which country you meant.
            source: Restrict the response to one publisher. Case-insensitive. Feeding this endpoint:
                `openfda_devices`. Most useful as the disambiguator for a series slug more than one publisher
                uses. An unrecognized value returns `400 invalidSource` naming the accepted set.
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
            An ``OrtexResponse`` whose rows carry ``company``, ``entityRef``, ``frequency``, ``market``,
            ``ortexCid``, ``periodDate``, ``publishedAt``, ``publisher``, ``retrievedAt``, ``seriesName``,
            ``seriesSlug``, ``sourceName``, ``sourceOrganization``, ``sourceReportUrl``, ``sourceSlug``,
            ``sourceUrl``, ``unit``, ``value``, ``valueText``, ``valueType``.
        """
        return self._call(
            "GET",
            "medical_devices_published/",
            params={
                "from_date": date_param(from_date),
                "region": region,
                "market": market,
                "to_date": date_param(to_date),
                "series": series,
                "source": source,
                "page": page,
                "page_size": page_size,
            },
            metered=False,
        )

    def mine_production(
        self,
        *,
        region: str | None = None,
        market: str | None = None,
        date: DateLike | None = None,
        series: str | None = None,
        source: str | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """Copper and molybdenum production by mine, and US mine output and safety by company: snapshot.

        Copper and molybdenum production by mine, and US mine output and safety by company, for every covered
        company in a region, as it was known on one date. One request replaces a per-ticker fan-out over the
        Mine Production dataset: each row is one company's latest published reading of one series for one
        entity it is reported under (a marque, a trial, a plant - named in ``entityRef``), with its ORTEX
        company id beside it. A company reported under several entities has one row per entity.

        Built for enterprise consumers: uncharged, and every row joins onto the rest of ORTEX on ``ortexCid``.

        ``GET /api/v11/enterprise/bulk/altdata/mine_production/``. Not charged. Plans: enterprise.

        Args:
            region: Which instruments to return: a region name, a two-character ISO-2 country code, or "ALL"
                for the whole covered universe. Defaults to "US". An unrecognized value returns 400
                invalidRegion.
            market: Restrict the response to one market. Case-insensitive. This endpoint covers: `BR`, `CL`,
                `US`. Omit it to receive every market at once - the rows carry their own `market`, so one
                request is enough to chart all of them. An unrecognized value returns `400 invalidMarket`
                naming the accepted set.
            date: The single date to return data for (defaults to the latest available). Format: YYYY-MM-DD.
            series: Restrict the response to one measure within this dataset. Case-insensitive. Carried here:
                `cochilco_copper_mine`, `cochilco_molybdenum_mine`, `coal_production_tons`, `employee_hours`,
                `average_employees`, `violations`, `ss_violations`, `fatalities`, `br_cfem_royalties_brl`,
                `br_cfem_iron_ore_royalties_brl`, `br_cfem_iron_ore_tonnes`, `br_cfem_gold_royalties_brl` (and
                21 more - see the Alt Data catalog). Omit it to receive every measure. A slug is unique within
                a publisher rather than globally, so where several publishers in this dataset use the same
                one, pair it with `market` or `source` - an ambiguous slug returns `400 invalidSeries` naming
                the alternatives rather than guessing which country you meant.
            source: Restrict the response to one publisher. Case-insensitive. Feeding this endpoint:
                `cochilco_copper`, `msha_mines`, `anm_cfem_royalties`. Most useful as the disambiguator for a
                series slug more than one publisher uses. An unrecognized value returns `400 invalidSource`
                naming the accepted set.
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
            An ``OrtexResponse`` whose rows carry ``company``, ``date``, ``entityRef``, ``frequency``,
            ``market``, ``ortexCid``, ``periodDate``, ``publishedAt``, ``publisher``, ``retrievedAt``,
            ``seriesName``, ``seriesSlug``, ``sourceName``, ``sourceOrganization``, ``sourceReportUrl``,
            ``sourceSlug``, ``sourceUrl``, ``unit``, ``value``, ``valueText``, ``valueType``.
        """
        return self._call(
            "GET",
            "mine_production/",
            params={
                "region": region,
                "market": market,
                "date": date_param(date),
                "series": series,
                "source": source,
                "page": page,
                "page_size": page_size,
            },
            metered=False,
        )

    def mine_production_published(
        self,
        *,
        from_date: DateLike,
        region: str | None = None,
        market: str | None = None,
        to_date: DateLike | None = None,
        series: str | None = None,
        source: str | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """Copper and molybdenum production by mine, and US mine output and safety by company: releases.

        Copper and molybdenum production by mine, and US mine output and safety by company, as a feed: every
        reading in the Mine Production dataset published in a date window, for every covered company in a
        region. Each row is one reading of one series for one entity a company is reported under (named in
        ``entityRef``), with its ORTEX company id beside it.

        Built for enterprise consumers who keep their own copy: uncharged, windowed on the publication date so
        an incremental pull is complete, and joinable onto the rest of ORTEX on ``ortexCid``.

        ``GET /api/v11/enterprise/bulk/altdata/mine_production_published/``. Not charged. Plans: enterprise.

        Args:
            from_date: Inclusive start of the returned date window. Format: YYYY-MM-DD.
            region: Which instruments to return: a region name, a two-character ISO-2 country code, or "ALL"
                for the whole covered universe. Defaults to "US". An unrecognized value returns 400
                invalidRegion.
            market: Restrict the response to one market. Case-insensitive. This endpoint covers: `BR`, `CL`,
                `US`. Omit it to receive every market at once - the rows carry their own `market`, so one
                request is enough to chart all of them. An unrecognized value returns `400 invalidMarket`
                naming the accepted set.
            to_date: Inclusive end of the returned date window (defaults to today). Format: YYYY-MM-DD.
            series: Restrict the response to one measure within this dataset. Case-insensitive. Carried here:
                `cochilco_copper_mine`, `cochilco_molybdenum_mine`, `coal_production_tons`, `employee_hours`,
                `average_employees`, `violations`, `ss_violations`, `fatalities`, `br_cfem_royalties_brl`,
                `br_cfem_iron_ore_royalties_brl`, `br_cfem_iron_ore_tonnes`, `br_cfem_gold_royalties_brl` (and
                21 more - see the Alt Data catalog). Omit it to receive every measure. A slug is unique within
                a publisher rather than globally, so where several publishers in this dataset use the same
                one, pair it with `market` or `source` - an ambiguous slug returns `400 invalidSeries` naming
                the alternatives rather than guessing which country you meant.
            source: Restrict the response to one publisher. Case-insensitive. Feeding this endpoint:
                `cochilco_copper`, `msha_mines`, `anm_cfem_royalties`. Most useful as the disambiguator for a
                series slug more than one publisher uses. An unrecognized value returns `400 invalidSource`
                naming the accepted set.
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
            An ``OrtexResponse`` whose rows carry ``company``, ``entityRef``, ``frequency``, ``market``,
            ``ortexCid``, ``periodDate``, ``publishedAt``, ``publisher``, ``retrievedAt``, ``seriesName``,
            ``seriesSlug``, ``sourceName``, ``sourceOrganization``, ``sourceReportUrl``, ``sourceSlug``,
            ``sourceUrl``, ``unit``, ``value``, ``valueText``, ``valueType``.
        """
        return self._call(
            "GET",
            "mine_production_published/",
            params={
                "from_date": date_param(from_date),
                "region": region,
                "market": market,
                "to_date": date_param(to_date),
                "series": series,
                "source": source,
                "page": page,
                "page_size": page_size,
            },
            metered=False,
        )

    def monthly_revenue(
        self,
        *,
        region: str | None = None,
        market: str | None = None,
        date: DateLike | None = None,
        series: str | None = None,
        source: str | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """Monthly revenue disclosures: snapshot.

        Monthly revenue disclosures, for every covered company in a region, as it was known on one date. One
        request replaces a per-ticker fan-out over the Monthly Revenue dataset: each row is one company's
        latest published reading of one series for one entity it is reported under (a marque, a trial, a
        plant - named in ``entityRef``), with its ORTEX company id beside it. A company reported under several
        entities has one row per entity.

        Built for enterprise consumers: uncharged, and every row joins onto the rest of ORTEX on ``ortexCid``.

        ``GET /api/v11/enterprise/bulk/altdata/monthly_revenue/``. Not charged. Plans: enterprise.

        Args:
            region: Which instruments to return: a region name, a two-character ISO-2 country code, or "ALL"
                for the whole covered universe. Defaults to "US". An unrecognized value returns 400
                invalidRegion.
            market: Restrict the response to one market. Case-insensitive. This endpoint covers: `TW`. Omit it
                to receive every market at once - the rows carry their own `market`, so one request is enough
                to chart all of them. An unrecognized value returns `400 invalidMarket` naming the accepted
                set.
            date: The single date to return data for (defaults to the latest available). Format: YYYY-MM-DD.
            series: Restrict the response to one measure within this dataset. Case-insensitive. Carried here:
                `monthly_revenue`, `monthly_revenue_yoy_pct`, `monthly_revenue_mom_pct`,
                `cumulative_revenue_ytd`. Omit it to receive every measure. A slug is unique within a
                publisher rather than globally, so where several publishers in this dataset use the same one,
                pair it with `market` or `source` - an ambiguous slug returns `400 invalidSeries` naming the
                alternatives rather than guessing which country you meant.
            source: Restrict the response to one publisher. Case-insensitive. Feeding this endpoint:
                `taiwan_monthly_revenue`. Most useful as the disambiguator for a series slug more than one
                publisher uses. An unrecognized value returns `400 invalidSource` naming the accepted set.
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
            An ``OrtexResponse`` whose rows carry ``company``, ``date``, ``entityRef``, ``frequency``,
            ``market``, ``ortexCid``, ``periodDate``, ``publishedAt``, ``publisher``, ``retrievedAt``,
            ``seriesName``, ``seriesSlug``, ``sourceName``, ``sourceOrganization``, ``sourceReportUrl``,
            ``sourceSlug``, ``sourceUrl``, ``unit``, ``value``, ``valueText``, ``valueType``.
        """
        return self._call(
            "GET",
            "monthly_revenue/",
            params={
                "region": region,
                "market": market,
                "date": date_param(date),
                "series": series,
                "source": source,
                "page": page,
                "page_size": page_size,
            },
            metered=False,
        )

    def monthly_revenue_published(
        self,
        *,
        from_date: DateLike,
        region: str | None = None,
        market: str | None = None,
        to_date: DateLike | None = None,
        series: str | None = None,
        source: str | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """Monthly revenue disclosures: releases.

        Monthly revenue disclosures, as a feed: every reading in the Monthly Revenue dataset published in a
        date window, for every covered company in a region. Each row is one reading of one series for one
        entity a company is reported under (named in ``entityRef``), with its ORTEX company id beside it.

        Built for enterprise consumers who keep their own copy: uncharged, windowed on the publication date so
        an incremental pull is complete, and joinable onto the rest of ORTEX on ``ortexCid``.

        ``GET /api/v11/enterprise/bulk/altdata/monthly_revenue_published/``. Not charged. Plans: enterprise.

        Args:
            from_date: Inclusive start of the returned date window. Format: YYYY-MM-DD.
            region: Which instruments to return: a region name, a two-character ISO-2 country code, or "ALL"
                for the whole covered universe. Defaults to "US". An unrecognized value returns 400
                invalidRegion.
            market: Restrict the response to one market. Case-insensitive. This endpoint covers: `TW`. Omit it
                to receive every market at once - the rows carry their own `market`, so one request is enough
                to chart all of them. An unrecognized value returns `400 invalidMarket` naming the accepted
                set.
            to_date: Inclusive end of the returned date window (defaults to today). Format: YYYY-MM-DD.
            series: Restrict the response to one measure within this dataset. Case-insensitive. Carried here:
                `monthly_revenue`, `monthly_revenue_yoy_pct`, `monthly_revenue_mom_pct`,
                `cumulative_revenue_ytd`. Omit it to receive every measure. A slug is unique within a
                publisher rather than globally, so where several publishers in this dataset use the same one,
                pair it with `market` or `source` - an ambiguous slug returns `400 invalidSeries` naming the
                alternatives rather than guessing which country you meant.
            source: Restrict the response to one publisher. Case-insensitive. Feeding this endpoint:
                `taiwan_monthly_revenue`. Most useful as the disambiguator for a series slug more than one
                publisher uses. An unrecognized value returns `400 invalidSource` naming the accepted set.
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
            An ``OrtexResponse`` whose rows carry ``company``, ``entityRef``, ``frequency``, ``market``,
            ``ortexCid``, ``periodDate``, ``publishedAt``, ``publisher``, ``retrievedAt``, ``seriesName``,
            ``seriesSlug``, ``sourceName``, ``sourceOrganization``, ``sourceReportUrl``, ``sourceSlug``,
            ``sourceUrl``, ``unit``, ``value``, ``valueText``, ``valueType``.
        """
        return self._call(
            "GET",
            "monthly_revenue_published/",
            params={
                "from_date": date_param(from_date),
                "region": region,
                "market": market,
                "to_date": date_param(to_date),
                "series": series,
                "source": source,
                "page": page,
                "page_size": page_size,
            },
            metered=False,
        )

    def mortgage_originations(
        self,
        *,
        region: str | None = None,
        market: str | None = None,
        date: DateLike | None = None,
        series: str | None = None,
        source: str | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """VA home-loan volume by lender: snapshot.

        VA home-loan volume by lender, for every covered company in a region, as it was known on one date. One
        request replaces a per-ticker fan-out over the Mortgage Originations dataset: each row is one
        company's latest published reading of one series for one entity it is reported under (a marque, a
        trial, a plant - named in ``entityRef``), with its ORTEX company id beside it. A company reported
        under several entities has one row per entity.

        Built for enterprise consumers: uncharged, and every row joins onto the rest of ORTEX on ``ortexCid``.

        ``GET /api/v11/enterprise/bulk/altdata/mortgage_originations/``. Not charged. Plans: enterprise.

        Args:
            region: Which instruments to return: a region name, a two-character ISO-2 country code, or "ALL"
                for the whole covered universe. Defaults to "US". An unrecognized value returns 400
                invalidRegion.
            market: Restrict the response to one market. Case-insensitive. This endpoint covers: `US`. Omit it
                to receive every market at once - the rows carry their own `market`, so one request is enough
                to chart all of them. An unrecognized value returns `400 invalidMarket` naming the accepted
                set.
            date: The single date to return data for (defaults to the latest available). Format: YYYY-MM-DD.
            series: Restrict the response to one measure within this dataset. Case-insensitive. Carried here:
                `loans_guaranteed`, `total_amount`, `purchase_loans`, `cash_out_loans`, `irrrl_loans`,
                `market_loans_guaranteed`, `market_total_amount`. Omit it to receive every measure. A slug is
                unique within a publisher rather than globally, so where several publishers in this dataset
                use the same one, pair it with `market` or `source` - an ambiguous slug returns `400
                invalidSeries` naming the alternatives rather than guessing which country you meant.
            source: Restrict the response to one publisher. Case-insensitive. Feeding this endpoint:
                `va_lender_volume`. Most useful as the disambiguator for a series slug more than one publisher
                uses. An unrecognized value returns `400 invalidSource` naming the accepted set.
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
            An ``OrtexResponse`` whose rows carry ``company``, ``date``, ``entityRef``, ``frequency``,
            ``market``, ``ortexCid``, ``periodDate``, ``publishedAt``, ``publisher``, ``retrievedAt``,
            ``seriesName``, ``seriesSlug``, ``sourceName``, ``sourceOrganization``, ``sourceReportUrl``,
            ``sourceSlug``, ``sourceUrl``, ``unit``, ``value``, ``valueText``, ``valueType``.
        """
        return self._call(
            "GET",
            "mortgage_originations/",
            params={
                "region": region,
                "market": market,
                "date": date_param(date),
                "series": series,
                "source": source,
                "page": page,
                "page_size": page_size,
            },
            metered=False,
        )

    def mortgage_originations_published(
        self,
        *,
        from_date: DateLike,
        region: str | None = None,
        market: str | None = None,
        to_date: DateLike | None = None,
        series: str | None = None,
        source: str | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """VA home-loan volume by lender: releases.

        VA home-loan volume by lender, as a feed: every reading in the Mortgage Originations dataset published
        in a date window, for every covered company in a region. Each row is one reading of one series for one
        entity a company is reported under (named in ``entityRef``), with its ORTEX company id beside it.

        Built for enterprise consumers who keep their own copy: uncharged, windowed on the publication date so
        an incremental pull is complete, and joinable onto the rest of ORTEX on ``ortexCid``.

        ``GET /api/v11/enterprise/bulk/altdata/mortgage_originations_published/``. Not charged. Plans:
        enterprise.

        Args:
            from_date: Inclusive start of the returned date window. Format: YYYY-MM-DD.
            region: Which instruments to return: a region name, a two-character ISO-2 country code, or "ALL"
                for the whole covered universe. Defaults to "US". An unrecognized value returns 400
                invalidRegion.
            market: Restrict the response to one market. Case-insensitive. This endpoint covers: `US`. Omit it
                to receive every market at once - the rows carry their own `market`, so one request is enough
                to chart all of them. An unrecognized value returns `400 invalidMarket` naming the accepted
                set.
            to_date: Inclusive end of the returned date window (defaults to today). Format: YYYY-MM-DD.
            series: Restrict the response to one measure within this dataset. Case-insensitive. Carried here:
                `loans_guaranteed`, `total_amount`, `purchase_loans`, `cash_out_loans`, `irrrl_loans`,
                `market_loans_guaranteed`, `market_total_amount`. Omit it to receive every measure. A slug is
                unique within a publisher rather than globally, so where several publishers in this dataset
                use the same one, pair it with `market` or `source` - an ambiguous slug returns `400
                invalidSeries` naming the alternatives rather than guessing which country you meant.
            source: Restrict the response to one publisher. Case-insensitive. Feeding this endpoint:
                `va_lender_volume`. Most useful as the disambiguator for a series slug more than one publisher
                uses. An unrecognized value returns `400 invalidSource` naming the accepted set.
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
            An ``OrtexResponse`` whose rows carry ``company``, ``entityRef``, ``frequency``, ``market``,
            ``ortexCid``, ``periodDate``, ``publishedAt``, ``publisher``, ``retrievedAt``, ``seriesName``,
            ``seriesSlug``, ``sourceName``, ``sourceOrganization``, ``sourceReportUrl``, ``sourceSlug``,
            ``sourceUrl``, ``unit``, ``value``, ``valueText``, ``valueType``.
        """
        return self._call(
            "GET",
            "mortgage_originations_published/",
            params={
                "from_date": date_param(from_date),
                "region": region,
                "market": market,
                "to_date": date_param(to_date),
                "series": series,
                "source": source,
                "page": page,
                "page_size": page_size,
            },
            metered=False,
        )

    def nuclear_output(
        self,
        *,
        region: str | None = None,
        market: str | None = None,
        date: DateLike | None = None,
        series: str | None = None,
        source: str | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """Nuclear power output: snapshot.

        Nuclear power output, for every covered company in a region, as it was known on one date. One request
        replaces a per-ticker fan-out over the Nuclear Output dataset: each row is one company's latest
        published reading of one series for one entity it is reported under (a marque, a trial, a plant -
        named in ``entityRef``), with its ORTEX company id beside it. A company reported under several
        entities has one row per entity.

        Built for enterprise consumers: uncharged, and every row joins onto the rest of ORTEX on ``ortexCid``.

        ``GET /api/v11/enterprise/bulk/altdata/nuclear_output/``. Not charged. Plans: enterprise.

        Args:
            region: Which instruments to return: a region name, a two-character ISO-2 country code, or "ALL"
                for the whole covered universe. Defaults to "US". An unrecognized value returns 400
                invalidRegion.
            market: Restrict the response to one market. Case-insensitive. This endpoint covers: `US`. Omit it
                to receive every market at once - the rows carry their own `market`, so one request is enough
                to chart all of them. An unrecognized value returns `400 invalidMarket` naming the accepted
                set.
            date: The single date to return data for (defaults to the latest available). Format: YYYY-MM-DD.
            series: Restrict the response to one measure within this dataset. Case-insensitive. Carried here:
                `unit_power_pct`. Omit it to receive every measure. A slug is unique within a publisher rather
                than globally, so where several publishers in this dataset use the same one, pair it with
                `market` or `source` - an ambiguous slug returns `400 invalidSeries` naming the alternatives
                rather than guessing which country you meant.
            source: Restrict the response to one publisher. Case-insensitive. Feeding this endpoint:
                `nrc_reactor_status`. Most useful as the disambiguator for a series slug more than one
                publisher uses. An unrecognized value returns `400 invalidSource` naming the accepted set.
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
            An ``OrtexResponse`` whose rows carry ``company``, ``date``, ``entityRef``, ``frequency``,
            ``market``, ``ortexCid``, ``periodDate``, ``publishedAt``, ``publisher``, ``retrievedAt``,
            ``seriesName``, ``seriesSlug``, ``sourceName``, ``sourceOrganization``, ``sourceReportUrl``,
            ``sourceSlug``, ``sourceUrl``, ``unit``, ``value``, ``valueText``, ``valueType``.
        """
        return self._call(
            "GET",
            "nuclear_output/",
            params={
                "region": region,
                "market": market,
                "date": date_param(date),
                "series": series,
                "source": source,
                "page": page,
                "page_size": page_size,
            },
            metered=False,
        )

    def nuclear_output_published(
        self,
        *,
        from_date: DateLike,
        region: str | None = None,
        market: str | None = None,
        to_date: DateLike | None = None,
        series: str | None = None,
        source: str | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """Nuclear power output: releases.

        Nuclear power output, as a feed: every reading in the Nuclear Output dataset published in a date
        window, for every covered company in a region. Each row is one reading of one series for one entity a
        company is reported under (named in ``entityRef``), with its ORTEX company id beside it.

        Built for enterprise consumers who keep their own copy: uncharged, windowed on the publication date so
        an incremental pull is complete, and joinable onto the rest of ORTEX on ``ortexCid``.

        ``GET /api/v11/enterprise/bulk/altdata/nuclear_output_published/``. Not charged. Plans: enterprise.

        Args:
            from_date: Inclusive start of the returned date window. Format: YYYY-MM-DD.
            region: Which instruments to return: a region name, a two-character ISO-2 country code, or "ALL"
                for the whole covered universe. Defaults to "US". An unrecognized value returns 400
                invalidRegion.
            market: Restrict the response to one market. Case-insensitive. This endpoint covers: `US`. Omit it
                to receive every market at once - the rows carry their own `market`, so one request is enough
                to chart all of them. An unrecognized value returns `400 invalidMarket` naming the accepted
                set.
            to_date: Inclusive end of the returned date window (defaults to today). Format: YYYY-MM-DD.
            series: Restrict the response to one measure within this dataset. Case-insensitive. Carried here:
                `unit_power_pct`. Omit it to receive every measure. A slug is unique within a publisher rather
                than globally, so where several publishers in this dataset use the same one, pair it with
                `market` or `source` - an ambiguous slug returns `400 invalidSeries` naming the alternatives
                rather than guessing which country you meant.
            source: Restrict the response to one publisher. Case-insensitive. Feeding this endpoint:
                `nrc_reactor_status`. Most useful as the disambiguator for a series slug more than one
                publisher uses. An unrecognized value returns `400 invalidSource` naming the accepted set.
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
            An ``OrtexResponse`` whose rows carry ``company``, ``entityRef``, ``frequency``, ``market``,
            ``ortexCid``, ``periodDate``, ``publishedAt``, ``publisher``, ``retrievedAt``, ``seriesName``,
            ``seriesSlug``, ``sourceName``, ``sourceOrganization``, ``sourceReportUrl``, ``sourceSlug``,
            ``sourceUrl``, ``unit``, ``value``, ``valueText``, ``valueType``.
        """
        return self._call(
            "GET",
            "nuclear_output_published/",
            params={
                "from_date": date_param(from_date),
                "region": region,
                "market": market,
                "to_date": date_param(to_date),
                "series": series,
                "source": source,
                "page": page,
                "page_size": page_size,
            },
            metered=False,
        )

    def oil_gas_production(
        self,
        *,
        region: str | None = None,
        market: str | None = None,
        date: DateLike | None = None,
        series: str | None = None,
        source: str | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """Oil and gas production by operator and field: snapshot.

        Oil and gas production by operator and field, for every covered company in a region, as it was known
        on one date. One request replaces a per-ticker fan-out over the Oil and Gas Production dataset: each
        row is one company's latest published reading of one series for one entity it is reported under (a
        marque, a trial, a plant - named in ``entityRef``), with its ORTEX company id beside it. A company
        reported under several entities has one row per entity.

        Built for enterprise consumers: uncharged, and every row joins onto the rest of ORTEX on ``ortexCid``.

        ``GET /api/v11/enterprise/bulk/altdata/oil_gas_production/``. Not charged. Plans: enterprise.

        Args:
            region: Which instruments to return: a region name, a two-character ISO-2 country code, or "ALL"
                for the whole covered universe. Defaults to "US". An unrecognized value returns 400
                invalidRegion.
            market: Restrict the response to one market. Case-insensitive. This endpoint covers: `NO`, `US`.
                Omit it to receive every market at once - the rows carry their own `market`, so one request is
                enough to chart all of them. An unrecognized value returns `400 invalidMarket` naming the
                accepted set.
            date: The single date to return data for (defaults to the latest available). Format: YYYY-MM-DD.
            series: Restrict the response to one measure within this dataset. Case-insensitive. Carried here:
                `bsee_gom_oil`, `bsee_gom_gas`, `sodir_field_oil`, `sodir_field_gas`, `sodir_field_ngl`,
                `sodir_field_oil_equivalents`. Omit it to receive every measure. A slug is unique within a
                publisher rather than globally, so where several publishers in this dataset use the same one,
                pair it with `market` or `source` - an ambiguous slug returns `400 invalidSeries` naming the
                alternatives rather than guessing which country you meant.
            source: Restrict the response to one publisher. Case-insensitive. Feeding this endpoint:
                `bsee_gom_production`, `sodir_field_production`. Most useful as the disambiguator for a series
                slug more than one publisher uses. An unrecognized value returns `400 invalidSource` naming
                the accepted set.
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
            An ``OrtexResponse`` whose rows carry ``company``, ``date``, ``entityRef``, ``frequency``,
            ``market``, ``ortexCid``, ``periodDate``, ``publishedAt``, ``publisher``, ``retrievedAt``,
            ``seriesName``, ``seriesSlug``, ``sourceName``, ``sourceOrganization``, ``sourceReportUrl``,
            ``sourceSlug``, ``sourceUrl``, ``unit``, ``value``, ``valueText``, ``valueType``.
        """
        return self._call(
            "GET",
            "oil_gas_production/",
            params={
                "region": region,
                "market": market,
                "date": date_param(date),
                "series": series,
                "source": source,
                "page": page,
                "page_size": page_size,
            },
            metered=False,
        )

    def oil_gas_production_published(
        self,
        *,
        from_date: DateLike,
        region: str | None = None,
        market: str | None = None,
        to_date: DateLike | None = None,
        series: str | None = None,
        source: str | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """Oil and gas production by operator and field: releases.

        Oil and gas production by operator and field, as a feed: every reading in the Oil and Gas Production
        dataset published in a date window, for every covered company in a region. Each row is one reading of
        one series for one entity a company is reported under (named in ``entityRef``), with its ORTEX company
        id beside it.

        Built for enterprise consumers who keep their own copy: uncharged, windowed on the publication date so
        an incremental pull is complete, and joinable onto the rest of ORTEX on ``ortexCid``.

        ``GET /api/v11/enterprise/bulk/altdata/oil_gas_production_published/``. Not charged. Plans:
        enterprise.

        Args:
            from_date: Inclusive start of the returned date window. Format: YYYY-MM-DD.
            region: Which instruments to return: a region name, a two-character ISO-2 country code, or "ALL"
                for the whole covered universe. Defaults to "US". An unrecognized value returns 400
                invalidRegion.
            market: Restrict the response to one market. Case-insensitive. This endpoint covers: `NO`, `US`.
                Omit it to receive every market at once - the rows carry their own `market`, so one request is
                enough to chart all of them. An unrecognized value returns `400 invalidMarket` naming the
                accepted set.
            to_date: Inclusive end of the returned date window (defaults to today). Format: YYYY-MM-DD.
            series: Restrict the response to one measure within this dataset. Case-insensitive. Carried here:
                `bsee_gom_oil`, `bsee_gom_gas`, `sodir_field_oil`, `sodir_field_gas`, `sodir_field_ngl`,
                `sodir_field_oil_equivalents`. Omit it to receive every measure. A slug is unique within a
                publisher rather than globally, so where several publishers in this dataset use the same one,
                pair it with `market` or `source` - an ambiguous slug returns `400 invalidSeries` naming the
                alternatives rather than guessing which country you meant.
            source: Restrict the response to one publisher. Case-insensitive. Feeding this endpoint:
                `bsee_gom_production`, `sodir_field_production`. Most useful as the disambiguator for a series
                slug more than one publisher uses. An unrecognized value returns `400 invalidSource` naming
                the accepted set.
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
            An ``OrtexResponse`` whose rows carry ``company``, ``entityRef``, ``frequency``, ``market``,
            ``ortexCid``, ``periodDate``, ``publishedAt``, ``publisher``, ``retrievedAt``, ``seriesName``,
            ``seriesSlug``, ``sourceName``, ``sourceOrganization``, ``sourceReportUrl``, ``sourceSlug``,
            ``sourceUrl``, ``unit``, ``value``, ``valueText``, ``valueType``.
        """
        return self._call(
            "GET",
            "oil_gas_production_published/",
            params={
                "from_date": date_param(from_date),
                "region": region,
                "market": market,
                "to_date": date_param(to_date),
                "series": series,
                "source": source,
                "page": page,
                "page_size": page_size,
            },
            metered=False,
        )

    def operating_previews(
        self,
        *,
        region: str | None = None,
        market: str | None = None,
        date: DateLike | None = None,
        series: str | None = None,
        source: str | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """Brazilian issuers' operating previews, material facts and results releases: snapshot.

        Brazilian issuers' operating previews, material facts and results releases, for every covered company
        in a region, as it was known on one date. One request replaces a per-ticker fan-out over the Operating
        Previews dataset: each row is one company's latest published reading of one series for one entity it
        is reported under (a marque, a trial, a plant - named in ``entityRef``), with its ORTEX company id
        beside it. A company reported under several entities has one row per entity.

        Built for enterprise consumers: uncharged, and every row joins onto the rest of ORTEX on ``ortexCid``.

        ``GET /api/v11/enterprise/bulk/altdata/operating_previews/``. Not charged. Plans: enterprise.

        Args:
            region: Which instruments to return: a region name, a two-character ISO-2 country code, or "ALL"
                for the whole covered universe. Defaults to "US". An unrecognized value returns 400
                invalidRegion.
            market: Restrict the response to one market. Case-insensitive. This endpoint covers: `BR`. Omit it
                to receive every market at once - the rows carry their own `market`, so one request is enough
                to chart all of them. An unrecognized value returns `400 invalidMarket` naming the accepted
                set.
            date: The single date to return data for (defaults to the latest available). Format: YYYY-MM-DD.
            series: Restrict the response to one measure within this dataset. Case-insensitive. Carried here:
                `br_operating_previews`, `br_material_facts`, `br_results_releases`. Omit it to receive every
                measure. A slug is unique within a publisher rather than globally, so where several publishers
                in this dataset use the same one, pair it with `market` or `source` - an ambiguous slug
                returns `400 invalidSeries` naming the alternatives rather than guessing which country you
                meant.
            source: Restrict the response to one publisher. Case-insensitive. Feeding this endpoint:
                `cvm_ipe_filings`. Most useful as the disambiguator for a series slug more than one publisher
                uses. An unrecognized value returns `400 invalidSource` naming the accepted set.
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
            An ``OrtexResponse`` whose rows carry ``company``, ``date``, ``entityRef``, ``frequency``,
            ``market``, ``ortexCid``, ``periodDate``, ``publishedAt``, ``publisher``, ``retrievedAt``,
            ``seriesName``, ``seriesSlug``, ``sourceName``, ``sourceOrganization``, ``sourceReportUrl``,
            ``sourceSlug``, ``sourceUrl``, ``unit``, ``value``, ``valueText``, ``valueType``.
        """
        return self._call(
            "GET",
            "operating_previews/",
            params={
                "region": region,
                "market": market,
                "date": date_param(date),
                "series": series,
                "source": source,
                "page": page,
                "page_size": page_size,
            },
            metered=False,
        )

    def operating_previews_published(
        self,
        *,
        from_date: DateLike,
        region: str | None = None,
        market: str | None = None,
        to_date: DateLike | None = None,
        series: str | None = None,
        source: str | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """Brazilian issuers' operating previews, material facts and results releases: releases.

        Brazilian issuers' operating previews, material facts and results releases, as a feed: every reading
        in the Operating Previews dataset published in a date window, for every covered company in a region.
        Each row is one reading of one series for one entity a company is reported under (named in
        ``entityRef``), with its ORTEX company id beside it.

        Built for enterprise consumers who keep their own copy: uncharged, windowed on the publication date so
        an incremental pull is complete, and joinable onto the rest of ORTEX on ``ortexCid``.

        ``GET /api/v11/enterprise/bulk/altdata/operating_previews_published/``. Not charged. Plans:
        enterprise.

        Args:
            from_date: Inclusive start of the returned date window. Format: YYYY-MM-DD.
            region: Which instruments to return: a region name, a two-character ISO-2 country code, or "ALL"
                for the whole covered universe. Defaults to "US". An unrecognized value returns 400
                invalidRegion.
            market: Restrict the response to one market. Case-insensitive. This endpoint covers: `BR`. Omit it
                to receive every market at once - the rows carry their own `market`, so one request is enough
                to chart all of them. An unrecognized value returns `400 invalidMarket` naming the accepted
                set.
            to_date: Inclusive end of the returned date window (defaults to today). Format: YYYY-MM-DD.
            series: Restrict the response to one measure within this dataset. Case-insensitive. Carried here:
                `br_operating_previews`, `br_material_facts`, `br_results_releases`. Omit it to receive every
                measure. A slug is unique within a publisher rather than globally, so where several publishers
                in this dataset use the same one, pair it with `market` or `source` - an ambiguous slug
                returns `400 invalidSeries` naming the alternatives rather than guessing which country you
                meant.
            source: Restrict the response to one publisher. Case-insensitive. Feeding this endpoint:
                `cvm_ipe_filings`. Most useful as the disambiguator for a series slug more than one publisher
                uses. An unrecognized value returns `400 invalidSource` naming the accepted set.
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
            An ``OrtexResponse`` whose rows carry ``company``, ``entityRef``, ``frequency``, ``market``,
            ``ortexCid``, ``periodDate``, ``publishedAt``, ``publisher``, ``retrievedAt``, ``seriesName``,
            ``seriesSlug``, ``sourceName``, ``sourceOrganization``, ``sourceReportUrl``, ``sourceSlug``,
            ``sourceUrl``, ``unit``, ``value``, ``valueText``, ``valueType``.
        """
        return self._call(
            "GET",
            "operating_previews_published/",
            params={
                "from_date": date_param(from_date),
                "region": region,
                "market": market,
                "to_date": date_param(to_date),
                "series": series,
                "source": source,
                "page": page,
                "page_size": page_size,
            },
            metered=False,
        )

    def power_generation(
        self,
        *,
        region: str | None = None,
        market: str | None = None,
        date: DateLike | None = None,
        series: str | None = None,
        source: str | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """Power plant generation and emissions by owner and operator: snapshot.

        Power plant generation and emissions by owner and operator, for every covered company in a region, as
        it was known on one date. One request replaces a per-ticker fan-out over the Power Generation dataset:
        each row is one company's latest published reading of one series for one entity it is reported under
        (a marque, a trial, a plant - named in ``entityRef``), with its ORTEX company id beside it. A company
        reported under several entities has one row per entity.

        Built for enterprise consumers: uncharged, and every row joins onto the rest of ORTEX on ``ortexCid``.

        ``GET /api/v11/enterprise/bulk/altdata/power_generation/``. Not charged. Plans: enterprise.

        Args:
            region: Which instruments to return: a region name, a two-character ISO-2 country code, or "ALL"
                for the whole covered universe. Defaults to "US". An unrecognized value returns 400
                invalidRegion.
            market: Restrict the response to one market. Case-insensitive. This endpoint covers: `BR`, `JP`,
                `US`. Omit it to receive every market at once - the rows carry their own `market`, so one
                request is enough to chart all of them. An unrecognized value returns `400 invalidMarket`
                naming the accepted set.
            date: The single date to return data for (defaults to the latest available). Format: YYYY-MM-DD.
            series: Restrict the response to one measure within this dataset. Case-insensitive. Carried here:
                `plant_generation`, `owner_generation`, `unit_gross_load`, `unit_operating_hours`,
                `unit_heat_input`, `unit_co2`, `unit_so2`, `unit_nox`, `operator_gross_load`, `operator_co2`,
                `operator_gross_capacity_factor`, `generation` (and 1 more - see the Alt Data catalog). Omit
                it to receive every measure. A slug is unique within a publisher rather than globally, so
                where several publishers in this dataset use the same one, pair it with `market` or `source` -
                an ambiguous slug returns `400 invalidSeries` naming the alternatives rather than guessing
                which country you meant.
            source: Restrict the response to one publisher. Case-insensitive. Feeding this endpoint:
                `ons_brazil_generation`, `epa_campd_generation`, `meti_electricity`. Most useful as the
                disambiguator for a series slug more than one publisher uses. An unrecognized value returns
                `400 invalidSource` naming the accepted set.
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
            An ``OrtexResponse`` whose rows carry ``company``, ``date``, ``entityRef``, ``frequency``,
            ``market``, ``ortexCid``, ``periodDate``, ``publishedAt``, ``publisher``, ``retrievedAt``,
            ``seriesName``, ``seriesSlug``, ``sourceName``, ``sourceOrganization``, ``sourceReportUrl``,
            ``sourceSlug``, ``sourceUrl``, ``unit``, ``value``, ``valueText``, ``valueType``.
        """
        return self._call(
            "GET",
            "power_generation/",
            params={
                "region": region,
                "market": market,
                "date": date_param(date),
                "series": series,
                "source": source,
                "page": page,
                "page_size": page_size,
            },
            metered=False,
        )

    def power_generation_published(
        self,
        *,
        from_date: DateLike,
        region: str | None = None,
        market: str | None = None,
        to_date: DateLike | None = None,
        series: str | None = None,
        source: str | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """Power plant generation and emissions by owner and operator: releases.

        Power plant generation and emissions by owner and operator, as a feed: every reading in the Power
        Generation dataset published in a date window, for every covered company in a region. Each row is one
        reading of one series for one entity a company is reported under (named in ``entityRef``), with its
        ORTEX company id beside it.

        Built for enterprise consumers who keep their own copy: uncharged, windowed on the publication date so
        an incremental pull is complete, and joinable onto the rest of ORTEX on ``ortexCid``.

        ``GET /api/v11/enterprise/bulk/altdata/power_generation_published/``. Not charged. Plans: enterprise.

        Args:
            from_date: Inclusive start of the returned date window. Format: YYYY-MM-DD.
            region: Which instruments to return: a region name, a two-character ISO-2 country code, or "ALL"
                for the whole covered universe. Defaults to "US". An unrecognized value returns 400
                invalidRegion.
            market: Restrict the response to one market. Case-insensitive. This endpoint covers: `BR`, `JP`,
                `US`. Omit it to receive every market at once - the rows carry their own `market`, so one
                request is enough to chart all of them. An unrecognized value returns `400 invalidMarket`
                naming the accepted set.
            to_date: Inclusive end of the returned date window (defaults to today). Format: YYYY-MM-DD.
            series: Restrict the response to one measure within this dataset. Case-insensitive. Carried here:
                `plant_generation`, `owner_generation`, `unit_gross_load`, `unit_operating_hours`,
                `unit_heat_input`, `unit_co2`, `unit_so2`, `unit_nox`, `operator_gross_load`, `operator_co2`,
                `operator_gross_capacity_factor`, `generation` (and 1 more - see the Alt Data catalog). Omit
                it to receive every measure. A slug is unique within a publisher rather than globally, so
                where several publishers in this dataset use the same one, pair it with `market` or `source` -
                an ambiguous slug returns `400 invalidSeries` naming the alternatives rather than guessing
                which country you meant.
            source: Restrict the response to one publisher. Case-insensitive. Feeding this endpoint:
                `ons_brazil_generation`, `epa_campd_generation`, `meti_electricity`. Most useful as the
                disambiguator for a series slug more than one publisher uses. An unrecognized value returns
                `400 invalidSource` naming the accepted set.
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
            An ``OrtexResponse`` whose rows carry ``company``, ``entityRef``, ``frequency``, ``market``,
            ``ortexCid``, ``periodDate``, ``publishedAt``, ``publisher``, ``retrievedAt``, ``seriesName``,
            ``seriesSlug``, ``sourceName``, ``sourceOrganization``, ``sourceReportUrl``, ``sourceSlug``,
            ``sourceUrl``, ``unit``, ``value``, ``valueText``, ``valueType``.
        """
        return self._call(
            "GET",
            "power_generation_published/",
            params={
                "from_date": date_param(from_date),
                "region": region,
                "market": market,
                "to_date": date_param(to_date),
                "series": series,
                "source": source,
                "page": page,
                "page_size": page_size,
            },
            metered=False,
        )

    def prescription_volumes(
        self,
        *,
        region: str | None = None,
        market: str | None = None,
        date: DateLike | None = None,
        series: str | None = None,
        source: str | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """Medicaid prescription volumes by manufacturer: snapshot.

        Medicaid prescription volumes by manufacturer, for every covered company in a region, as it was known
        on one date. One request replaces a per-ticker fan-out over the Prescription Volumes dataset: each row
        is one company's latest published reading of one series for one entity it is reported under (a marque,
        a trial, a plant - named in ``entityRef``), with its ORTEX company id beside it. A company reported
        under several entities has one row per entity.

        Built for enterprise consumers: uncharged, and every row joins onto the rest of ORTEX on ``ortexCid``.

        ``GET /api/v11/enterprise/bulk/altdata/prescription_volumes/``. Not charged. Plans: enterprise.

        Args:
            region: Which instruments to return: a region name, a two-character ISO-2 country code, or "ALL"
                for the whole covered universe. Defaults to "US". An unrecognized value returns 400
                invalidRegion.
            market: Restrict the response to one market. Case-insensitive. This endpoint covers: `US`. Omit it
                to receive every market at once - the rows carry their own `market`, so one request is enough
                to chart all of them. An unrecognized value returns `400 invalidMarket` naming the accepted
                set.
            date: The single date to return data for (defaults to the latest available). Format: YYYY-MM-DD.
            series: Restrict the response to one measure within this dataset. Case-insensitive. Carried here:
                `medicaid_prescriptions`, `medicaid_units`, `medicaid_reimbursed_usd`,
                `medicaid_total_prescriptions`. Omit it to receive every measure. A slug is unique within a
                publisher rather than globally, so where several publishers in this dataset use the same one,
                pair it with `market` or `source` - an ambiguous slug returns `400 invalidSeries` naming the
                alternatives rather than guessing which country you meant.
            source: Restrict the response to one publisher. Case-insensitive. Feeding this endpoint:
                `medicaid_drug_utilisation`. Most useful as the disambiguator for a series slug more than one
                publisher uses. An unrecognized value returns `400 invalidSource` naming the accepted set.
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
            An ``OrtexResponse`` whose rows carry ``company``, ``date``, ``entityRef``, ``frequency``,
            ``market``, ``ortexCid``, ``periodDate``, ``publishedAt``, ``publisher``, ``retrievedAt``,
            ``seriesName``, ``seriesSlug``, ``sourceName``, ``sourceOrganization``, ``sourceReportUrl``,
            ``sourceSlug``, ``sourceUrl``, ``unit``, ``value``, ``valueText``, ``valueType``.
        """
        return self._call(
            "GET",
            "prescription_volumes/",
            params={
                "region": region,
                "market": market,
                "date": date_param(date),
                "series": series,
                "source": source,
                "page": page,
                "page_size": page_size,
            },
            metered=False,
        )

    def prescription_volumes_published(
        self,
        *,
        from_date: DateLike,
        region: str | None = None,
        market: str | None = None,
        to_date: DateLike | None = None,
        series: str | None = None,
        source: str | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """Medicaid prescription volumes by manufacturer: releases.

        Medicaid prescription volumes by manufacturer, as a feed: every reading in the Prescription Volumes
        dataset published in a date window, for every covered company in a region. Each row is one reading of
        one series for one entity a company is reported under (named in ``entityRef``), with its ORTEX company
        id beside it.

        Built for enterprise consumers who keep their own copy: uncharged, windowed on the publication date so
        an incremental pull is complete, and joinable onto the rest of ORTEX on ``ortexCid``.

        ``GET /api/v11/enterprise/bulk/altdata/prescription_volumes_published/``. Not charged. Plans:
        enterprise.

        Args:
            from_date: Inclusive start of the returned date window. Format: YYYY-MM-DD.
            region: Which instruments to return: a region name, a two-character ISO-2 country code, or "ALL"
                for the whole covered universe. Defaults to "US". An unrecognized value returns 400
                invalidRegion.
            market: Restrict the response to one market. Case-insensitive. This endpoint covers: `US`. Omit it
                to receive every market at once - the rows carry their own `market`, so one request is enough
                to chart all of them. An unrecognized value returns `400 invalidMarket` naming the accepted
                set.
            to_date: Inclusive end of the returned date window (defaults to today). Format: YYYY-MM-DD.
            series: Restrict the response to one measure within this dataset. Case-insensitive. Carried here:
                `medicaid_prescriptions`, `medicaid_units`, `medicaid_reimbursed_usd`,
                `medicaid_total_prescriptions`. Omit it to receive every measure. A slug is unique within a
                publisher rather than globally, so where several publishers in this dataset use the same one,
                pair it with `market` or `source` - an ambiguous slug returns `400 invalidSeries` naming the
                alternatives rather than guessing which country you meant.
            source: Restrict the response to one publisher. Case-insensitive. Feeding this endpoint:
                `medicaid_drug_utilisation`. Most useful as the disambiguator for a series slug more than one
                publisher uses. An unrecognized value returns `400 invalidSource` naming the accepted set.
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
            An ``OrtexResponse`` whose rows carry ``company``, ``entityRef``, ``frequency``, ``market``,
            ``ortexCid``, ``periodDate``, ``publishedAt``, ``publisher``, ``retrievedAt``, ``seriesName``,
            ``seriesSlug``, ``sourceName``, ``sourceOrganization``, ``sourceReportUrl``, ``sourceSlug``,
            ``sourceUrl``, ``unit``, ``value``, ``valueText``, ``valueType``.
        """
        return self._call(
            "GET",
            "prescription_volumes_published/",
            params={
                "from_date": date_param(from_date),
                "region": region,
                "market": market,
                "to_date": date_param(to_date),
                "series": series,
                "source": source,
                "page": page,
                "page_size": page_size,
            },
            metered=False,
        )

    def private_offerings(
        self,
        *,
        region: str | None = None,
        market: str | None = None,
        date: DateLike | None = None,
        series: str | None = None,
        source: str | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """Private raises from Form D, Regulation A and crowdfunding notices: snapshot.

        Private raises from Form D, Regulation A and crowdfunding notices, for every covered company in a
        region, as it was known on one date. One request replaces a per-ticker fan-out over the Private
        Offerings dataset: each row is one company's latest published reading of one series for one entity it
        is reported under (a marque, a trial, a plant - named in ``entityRef``), with its ORTEX company id
        beside it. A company reported under several entities has one row per entity.

        Built for enterprise consumers: uncharged, and every row joins onto the rest of ORTEX on ``ortexCid``.

        ``GET /api/v11/enterprise/bulk/altdata/private_offerings/``. Not charged. Plans: enterprise.

        Args:
            region: Which instruments to return: a region name, a two-character ISO-2 country code, or "ALL"
                for the whole covered universe. Defaults to "US". An unrecognized value returns 400
                invalidRegion.
            market: Restrict the response to one market. Case-insensitive. This endpoint covers: `US`. Omit it
                to receive every market at once - the rows carry their own `market`, so one request is enough
                to chart all of them. An unrecognized value returns `400 invalidMarket` naming the accepted
                set.
            date: The single date to return data for (defaults to the latest available). Format: YYYY-MM-DD.
            series: Restrict the response to one measure within this dataset. Case-insensitive. Carried here:
                `offering_amount`, `offering_amount_sold`, `offering_investors`. Omit it to receive every
                measure. A slug is unique within a publisher rather than globally, so where several publishers
                in this dataset use the same one, pair it with `market` or `source` - an ambiguous slug
                returns `400 invalidSeries` naming the alternatives rather than guessing which country you
                meant.
            source: Restrict the response to one publisher. Case-insensitive. Feeding this endpoint:
                `edgar_form_d_issuers`. Most useful as the disambiguator for a series slug more than one
                publisher uses. An unrecognized value returns `400 invalidSource` naming the accepted set.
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
            An ``OrtexResponse`` whose rows carry ``company``, ``date``, ``entityRef``, ``frequency``,
            ``market``, ``ortexCid``, ``periodDate``, ``publishedAt``, ``publisher``, ``retrievedAt``,
            ``seriesName``, ``seriesSlug``, ``sourceName``, ``sourceOrganization``, ``sourceReportUrl``,
            ``sourceSlug``, ``sourceUrl``, ``unit``, ``value``, ``valueText``, ``valueType``.
        """
        return self._call(
            "GET",
            "private_offerings/",
            params={
                "region": region,
                "market": market,
                "date": date_param(date),
                "series": series,
                "source": source,
                "page": page,
                "page_size": page_size,
            },
            metered=False,
        )

    def private_offerings_published(
        self,
        *,
        from_date: DateLike,
        region: str | None = None,
        market: str | None = None,
        to_date: DateLike | None = None,
        series: str | None = None,
        source: str | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """Private raises from Form D, Regulation A and crowdfunding notices: releases.

        Private raises from Form D, Regulation A and crowdfunding notices, as a feed: every reading in the
        Private Offerings dataset published in a date window, for every covered company in a region. Each row
        is one reading of one series for one entity a company is reported under (named in ``entityRef``), with
        its ORTEX company id beside it.

        Built for enterprise consumers who keep their own copy: uncharged, windowed on the publication date so
        an incremental pull is complete, and joinable onto the rest of ORTEX on ``ortexCid``.

        ``GET /api/v11/enterprise/bulk/altdata/private_offerings_published/``. Not charged. Plans: enterprise.

        Args:
            from_date: Inclusive start of the returned date window. Format: YYYY-MM-DD.
            region: Which instruments to return: a region name, a two-character ISO-2 country code, or "ALL"
                for the whole covered universe. Defaults to "US". An unrecognized value returns 400
                invalidRegion.
            market: Restrict the response to one market. Case-insensitive. This endpoint covers: `US`. Omit it
                to receive every market at once - the rows carry their own `market`, so one request is enough
                to chart all of them. An unrecognized value returns `400 invalidMarket` naming the accepted
                set.
            to_date: Inclusive end of the returned date window (defaults to today). Format: YYYY-MM-DD.
            series: Restrict the response to one measure within this dataset. Case-insensitive. Carried here:
                `offering_amount`, `offering_amount_sold`, `offering_investors`. Omit it to receive every
                measure. A slug is unique within a publisher rather than globally, so where several publishers
                in this dataset use the same one, pair it with `market` or `source` - an ambiguous slug
                returns `400 invalidSeries` naming the alternatives rather than guessing which country you
                meant.
            source: Restrict the response to one publisher. Case-insensitive. Feeding this endpoint:
                `edgar_form_d_issuers`. Most useful as the disambiguator for a series slug more than one
                publisher uses. An unrecognized value returns `400 invalidSource` naming the accepted set.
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
            An ``OrtexResponse`` whose rows carry ``company``, ``entityRef``, ``frequency``, ``market``,
            ``ortexCid``, ``periodDate``, ``publishedAt``, ``publisher``, ``retrievedAt``, ``seriesName``,
            ``seriesSlug``, ``sourceName``, ``sourceOrganization``, ``sourceReportUrl``, ``sourceSlug``,
            ``sourceUrl``, ``unit``, ``value``, ``valueText``, ``valueType``.
        """
        return self._call(
            "GET",
            "private_offerings_published/",
            params={
                "from_date": date_param(from_date),
                "region": region,
                "market": market,
                "to_date": date_param(to_date),
                "series": series,
                "source": source,
                "page": page,
                "page_size": page_size,
            },
            metered=False,
        )

    def retail_power_prices(
        self,
        *,
        region: str | None = None,
        market: str | None = None,
        date: DateLike | None = None,
        series: str | None = None,
        source: str | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """Retail electricity plan prices: snapshot.

        Retail electricity plan prices, for every covered company in a region, as it was known on one date.
        One request replaces a per-ticker fan-out over the Retail Power Prices dataset: each row is one
        company's latest published reading of one series for one entity it is reported under (a marque, a
        trial, a plant - named in ``entityRef``), with its ORTEX company id beside it. A company reported
        under several entities has one row per entity.

        Built for enterprise consumers: uncharged, and every row joins onto the rest of ORTEX on ``ortexCid``.

        ``GET /api/v11/enterprise/bulk/altdata/retail_power_prices/``. Not charged. Plans: enterprise.

        Args:
            region: Which instruments to return: a region name, a two-character ISO-2 country code, or "ALL"
                for the whole covered universe. Defaults to "US". An unrecognized value returns 400
                invalidRegion.
            market: Restrict the response to one market. Case-insensitive. This endpoint covers: `US-TX`. Omit
                it to receive every market at once - the rows carry their own `market`, so one request is
                enough to chart all of them. An unrecognized value returns `400 invalidMarket` naming the
                accepted set.
            date: The single date to return data for (defaults to the latest available). Format: YYYY-MM-DD.
            series: Restrict the response to one measure within this dataset. Case-insensitive. Carried here:
                `provider_median_price_1000kwh`, `provider_lowest_price_1000kwh`,
                `provider_median_price_500kwh`, `provider_median_price_2000kwh`,
                `provider_median_fixed_12m_price_1000kwh`, `provider_renewable_share_pct`,
                `provider_plan_count`. Omit it to receive every measure. A slug is unique within a publisher
                rather than globally, so where several publishers in this dataset use the same one, pair it
                with `market` or `source` - an ambiguous slug returns `400 invalidSeries` naming the
                alternatives rather than guessing which country you meant.
            source: Restrict the response to one publisher. Case-insensitive. Feeding this endpoint:
                `texas_power_to_choose`. Most useful as the disambiguator for a series slug more than one
                publisher uses. An unrecognized value returns `400 invalidSource` naming the accepted set.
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
            An ``OrtexResponse`` whose rows carry ``company``, ``date``, ``entityRef``, ``frequency``,
            ``market``, ``ortexCid``, ``periodDate``, ``publishedAt``, ``publisher``, ``retrievedAt``,
            ``seriesName``, ``seriesSlug``, ``sourceName``, ``sourceOrganization``, ``sourceReportUrl``,
            ``sourceSlug``, ``sourceUrl``, ``unit``, ``value``, ``valueText``, ``valueType``.
        """
        return self._call(
            "GET",
            "retail_power_prices/",
            params={
                "region": region,
                "market": market,
                "date": date_param(date),
                "series": series,
                "source": source,
                "page": page,
                "page_size": page_size,
            },
            metered=False,
        )

    def retail_power_prices_published(
        self,
        *,
        from_date: DateLike,
        region: str | None = None,
        market: str | None = None,
        to_date: DateLike | None = None,
        series: str | None = None,
        source: str | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """Retail electricity plan prices: releases.

        Retail electricity plan prices, as a feed: every reading in the Retail Power Prices dataset published
        in a date window, for every covered company in a region. Each row is one reading of one series for one
        entity a company is reported under (named in ``entityRef``), with its ORTEX company id beside it.

        Built for enterprise consumers who keep their own copy: uncharged, windowed on the publication date so
        an incremental pull is complete, and joinable onto the rest of ORTEX on ``ortexCid``.

        ``GET /api/v11/enterprise/bulk/altdata/retail_power_prices_published/``. Not charged. Plans:
        enterprise.

        Args:
            from_date: Inclusive start of the returned date window. Format: YYYY-MM-DD.
            region: Which instruments to return: a region name, a two-character ISO-2 country code, or "ALL"
                for the whole covered universe. Defaults to "US". An unrecognized value returns 400
                invalidRegion.
            market: Restrict the response to one market. Case-insensitive. This endpoint covers: `US-TX`. Omit
                it to receive every market at once - the rows carry their own `market`, so one request is
                enough to chart all of them. An unrecognized value returns `400 invalidMarket` naming the
                accepted set.
            to_date: Inclusive end of the returned date window (defaults to today). Format: YYYY-MM-DD.
            series: Restrict the response to one measure within this dataset. Case-insensitive. Carried here:
                `provider_median_price_1000kwh`, `provider_lowest_price_1000kwh`,
                `provider_median_price_500kwh`, `provider_median_price_2000kwh`,
                `provider_median_fixed_12m_price_1000kwh`, `provider_renewable_share_pct`,
                `provider_plan_count`. Omit it to receive every measure. A slug is unique within a publisher
                rather than globally, so where several publishers in this dataset use the same one, pair it
                with `market` or `source` - an ambiguous slug returns `400 invalidSeries` naming the
                alternatives rather than guessing which country you meant.
            source: Restrict the response to one publisher. Case-insensitive. Feeding this endpoint:
                `texas_power_to_choose`. Most useful as the disambiguator for a series slug more than one
                publisher uses. An unrecognized value returns `400 invalidSource` naming the accepted set.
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
            An ``OrtexResponse`` whose rows carry ``company``, ``entityRef``, ``frequency``, ``market``,
            ``ortexCid``, ``periodDate``, ``publishedAt``, ``publisher``, ``retrievedAt``, ``seriesName``,
            ``seriesSlug``, ``sourceName``, ``sourceOrganization``, ``sourceReportUrl``, ``sourceSlug``,
            ``sourceUrl``, ``unit``, ``value``, ``valueText``, ``valueType``.
        """
        return self._call(
            "GET",
            "retail_power_prices_published/",
            params={
                "from_date": date_param(from_date),
                "region": region,
                "market": market,
                "to_date": date_param(to_date),
                "series": series,
                "source": source,
                "page": page,
                "page_size": page_size,
            },
            metered=False,
        )

    def rideshare_trips(
        self,
        *,
        region: str | None = None,
        market: str | None = None,
        date: DateLike | None = None,
        series: str | None = None,
        source: str | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """Ride-hail trips, fares and driver pay by company: snapshot.

        Ride-hail trips, fares and driver pay by company, for every covered company in a region, as it was
        known on one date. One request replaces a per-ticker fan-out over the Rideshare Trips dataset: each
        row is one company's latest published reading of one series for one entity it is reported under (a
        marque, a trial, a plant - named in ``entityRef``), with its ORTEX company id beside it. A company
        reported under several entities has one row per entity.

        Built for enterprise consumers: uncharged, and every row joins onto the rest of ORTEX on ``ortexCid``.

        ``GET /api/v11/enterprise/bulk/altdata/rideshare_trips/``. Not charged. Plans: enterprise.

        Args:
            region: Which instruments to return: a region name, a two-character ISO-2 country code, or "ALL"
                for the whole covered universe. Defaults to "US". An unrecognized value returns 400
                invalidRegion.
            market: Restrict the response to one market. Case-insensitive. This endpoint covers: `US-NY`. Omit
                it to receive every market at once - the rows carry their own `market`, so one request is
                enough to chart all of them. An unrecognized value returns `400 invalidMarket` naming the
                accepted set.
            date: The single date to return data for (defaults to the latest available). Format: YYYY-MM-DD.
            series: Restrict the response to one measure within this dataset. Case-insensitive. Carried here:
                `trips`, `trip_miles`, `trip_hours`, `base_fares`, `gross_bookings_proxy`, `driver_pay`,
                `tips`, `average_fare`, `driver_pay_pct_of_fares`, `dispatched_trips`,
                `dispatched_shared_trips`, `dispatched_vehicles` (and 3 more - see the Alt Data catalog). Omit
                it to receive every measure. A slug is unique within a publisher rather than globally, so
                where several publishers in this dataset use the same one, pair it with `market` or `source` -
                an ambiguous slug returns `400 invalidSeries` naming the alternatives rather than guessing
                which country you meant.
            source: Restrict the response to one publisher. Case-insensitive. Feeding this endpoint:
                `nyc_tlc_rideshare`, `ortex_nyc_rideshare_share`. Most useful as the disambiguator for a
                series slug more than one publisher uses. An unrecognized value returns `400 invalidSource`
                naming the accepted set.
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
            An ``OrtexResponse`` whose rows carry ``company``, ``date``, ``entityRef``, ``frequency``,
            ``market``, ``ortexCid``, ``periodDate``, ``publishedAt``, ``publisher``, ``retrievedAt``,
            ``seriesName``, ``seriesSlug``, ``sourceName``, ``sourceOrganization``, ``sourceReportUrl``,
            ``sourceSlug``, ``sourceUrl``, ``unit``, ``value``, ``valueText``, ``valueType``.
        """
        return self._call(
            "GET",
            "rideshare_trips/",
            params={
                "region": region,
                "market": market,
                "date": date_param(date),
                "series": series,
                "source": source,
                "page": page,
                "page_size": page_size,
            },
            metered=False,
        )

    def rideshare_trips_published(
        self,
        *,
        from_date: DateLike,
        region: str | None = None,
        market: str | None = None,
        to_date: DateLike | None = None,
        series: str | None = None,
        source: str | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """Ride-hail trips, fares and driver pay by company: releases.

        Ride-hail trips, fares and driver pay by company, as a feed: every reading in the Rideshare Trips
        dataset published in a date window, for every covered company in a region. Each row is one reading of
        one series for one entity a company is reported under (named in ``entityRef``), with its ORTEX company
        id beside it.

        Built for enterprise consumers who keep their own copy: uncharged, windowed on the publication date so
        an incremental pull is complete, and joinable onto the rest of ORTEX on ``ortexCid``.

        ``GET /api/v11/enterprise/bulk/altdata/rideshare_trips_published/``. Not charged. Plans: enterprise.

        Args:
            from_date: Inclusive start of the returned date window. Format: YYYY-MM-DD.
            region: Which instruments to return: a region name, a two-character ISO-2 country code, or "ALL"
                for the whole covered universe. Defaults to "US". An unrecognized value returns 400
                invalidRegion.
            market: Restrict the response to one market. Case-insensitive. This endpoint covers: `US-NY`. Omit
                it to receive every market at once - the rows carry their own `market`, so one request is
                enough to chart all of them. An unrecognized value returns `400 invalidMarket` naming the
                accepted set.
            to_date: Inclusive end of the returned date window (defaults to today). Format: YYYY-MM-DD.
            series: Restrict the response to one measure within this dataset. Case-insensitive. Carried here:
                `trips`, `trip_miles`, `trip_hours`, `base_fares`, `gross_bookings_proxy`, `driver_pay`,
                `tips`, `average_fare`, `driver_pay_pct_of_fares`, `dispatched_trips`,
                `dispatched_shared_trips`, `dispatched_vehicles` (and 3 more - see the Alt Data catalog). Omit
                it to receive every measure. A slug is unique within a publisher rather than globally, so
                where several publishers in this dataset use the same one, pair it with `market` or `source` -
                an ambiguous slug returns `400 invalidSeries` naming the alternatives rather than guessing
                which country you meant.
            source: Restrict the response to one publisher. Case-insensitive. Feeding this endpoint:
                `nyc_tlc_rideshare`, `ortex_nyc_rideshare_share`. Most useful as the disambiguator for a
                series slug more than one publisher uses. An unrecognized value returns `400 invalidSource`
                naming the accepted set.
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
            An ``OrtexResponse`` whose rows carry ``company``, ``entityRef``, ``frequency``, ``market``,
            ``ortexCid``, ``periodDate``, ``publishedAt``, ``publisher``, ``retrievedAt``, ``seriesName``,
            ``seriesSlug``, ``sourceName``, ``sourceOrganization``, ``sourceReportUrl``, ``sourceSlug``,
            ``sourceUrl``, ``unit``, ``value``, ``valueText``, ``valueType``.
        """
        return self._call(
            "GET",
            "rideshare_trips_published/",
            params={
                "from_date": date_param(from_date),
                "region": region,
                "market": market,
                "to_date": date_param(to_date),
                "series": series,
                "source": source,
                "page": page,
                "page_size": page_size,
            },
            metered=False,
        )

    def securities_broker_financials(
        self,
        *,
        region: str | None = None,
        market: str | None = None,
        date: DateLike | None = None,
        series: str | None = None,
        source: str | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """Securities broker balance sheets and income: snapshot.

        Securities broker balance sheets and income, for every covered company in a region, as it was known on
        one date. One request replaces a per-ticker fan-out over the Securities Broker Financials dataset:
        each row is one company's latest published reading of one series for one entity it is reported under
        (a marque, a trial, a plant - named in ``entityRef``), with its ORTEX company id beside it. A company
        reported under several entities has one row per entity.

        Built for enterprise consumers: uncharged, and every row joins onto the rest of ORTEX on ``ortexCid``.

        ``GET /api/v11/enterprise/bulk/altdata/securities_broker_financials/``. Not charged. Plans:
        enterprise.

        Args:
            region: Which instruments to return: a region name, a two-character ISO-2 country code, or "ALL"
                for the whole covered universe. Defaults to "US". An unrecognized value returns 400
                invalidRegion.
            market: Restrict the response to one market. Case-insensitive. This endpoint covers: `TW`. Omit it
                to receive every market at once - the rows carry their own `market`, so one request is enough
                to chart all of them. An unrecognized value returns `400 invalidMarket` naming the accepted
                set.
            date: The single date to return data for (defaults to the latest available). Format: YYYY-MM-DD.
            series: Restrict the response to one measure within this dataset. Case-insensitive. Carried here:
                `brokerage_fee_income_month`, `brokerage_fee_income_ytd`, `securities_lending_income_ytd`,
                `underwriting_income_ytd`, `dealing_gains_ytd`, `futures_commission_income_ytd`,
                `current_assets`, `non_current_assets`, `current_liabilities`, `non_current_liabilities`,
                `share_capital`. Omit it to receive every measure. A slug is unique within a publisher rather
                than globally, so where several publishers in this dataset use the same one, pair it with
                `market` or `source` - an ambiguous slug returns `400 invalidSeries` naming the alternatives
                rather than guessing which country you meant.
            source: Restrict the response to one publisher. Case-insensitive. Feeding this endpoint:
                `twse_broker_trial_balances`. Most useful as the disambiguator for a series slug more than one
                publisher uses. An unrecognized value returns `400 invalidSource` naming the accepted set.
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
            An ``OrtexResponse`` whose rows carry ``company``, ``date``, ``entityRef``, ``frequency``,
            ``market``, ``ortexCid``, ``periodDate``, ``publishedAt``, ``publisher``, ``retrievedAt``,
            ``seriesName``, ``seriesSlug``, ``sourceName``, ``sourceOrganization``, ``sourceReportUrl``,
            ``sourceSlug``, ``sourceUrl``, ``unit``, ``value``, ``valueText``, ``valueType``.
        """
        return self._call(
            "GET",
            "securities_broker_financials/",
            params={
                "region": region,
                "market": market,
                "date": date_param(date),
                "series": series,
                "source": source,
                "page": page,
                "page_size": page_size,
            },
            metered=False,
        )

    def securities_broker_financials_published(
        self,
        *,
        from_date: DateLike,
        region: str | None = None,
        market: str | None = None,
        to_date: DateLike | None = None,
        series: str | None = None,
        source: str | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """Securities broker balance sheets and income: releases.

        Securities broker balance sheets and income, as a feed: every reading in the Securities Broker
        Financials dataset published in a date window, for every covered company in a region. Each row is one
        reading of one series for one entity a company is reported under (named in ``entityRef``), with its
        ORTEX company id beside it.

        Built for enterprise consumers who keep their own copy: uncharged, windowed on the publication date so
        an incremental pull is complete, and joinable onto the rest of ORTEX on ``ortexCid``.

        ``GET /api/v11/enterprise/bulk/altdata/securities_broker_financials_published/``. Not charged. Plans:
        enterprise.

        Args:
            from_date: Inclusive start of the returned date window. Format: YYYY-MM-DD.
            region: Which instruments to return: a region name, a two-character ISO-2 country code, or "ALL"
                for the whole covered universe. Defaults to "US". An unrecognized value returns 400
                invalidRegion.
            market: Restrict the response to one market. Case-insensitive. This endpoint covers: `TW`. Omit it
                to receive every market at once - the rows carry their own `market`, so one request is enough
                to chart all of them. An unrecognized value returns `400 invalidMarket` naming the accepted
                set.
            to_date: Inclusive end of the returned date window (defaults to today). Format: YYYY-MM-DD.
            series: Restrict the response to one measure within this dataset. Case-insensitive. Carried here:
                `brokerage_fee_income_month`, `brokerage_fee_income_ytd`, `securities_lending_income_ytd`,
                `underwriting_income_ytd`, `dealing_gains_ytd`, `futures_commission_income_ytd`,
                `current_assets`, `non_current_assets`, `current_liabilities`, `non_current_liabilities`,
                `share_capital`. Omit it to receive every measure. A slug is unique within a publisher rather
                than globally, so where several publishers in this dataset use the same one, pair it with
                `market` or `source` - an ambiguous slug returns `400 invalidSeries` naming the alternatives
                rather than guessing which country you meant.
            source: Restrict the response to one publisher. Case-insensitive. Feeding this endpoint:
                `twse_broker_trial_balances`. Most useful as the disambiguator for a series slug more than one
                publisher uses. An unrecognized value returns `400 invalidSource` naming the accepted set.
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
            An ``OrtexResponse`` whose rows carry ``company``, ``entityRef``, ``frequency``, ``market``,
            ``ortexCid``, ``periodDate``, ``publishedAt``, ``publisher``, ``retrievedAt``, ``seriesName``,
            ``seriesSlug``, ``sourceName``, ``sourceOrganization``, ``sourceReportUrl``, ``sourceSlug``,
            ``sourceUrl``, ``unit``, ``value``, ``valueText``, ``valueType``.
        """
        return self._call(
            "GET",
            "securities_broker_financials_published/",
            params={
                "from_date": date_param(from_date),
                "region": region,
                "market": market,
                "to_date": date_param(to_date),
                "series": series,
                "source": source,
                "page": page,
                "page_size": page_size,
            },
            metered=False,
        )

    def share_buybacks(
        self,
        *,
        region: str | None = None,
        market: str | None = None,
        date: DateLike | None = None,
        series: str | None = None,
        source: str | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """Share buybacks: snapshot.

        Share buybacks, for every covered company in a region, as it was known on one date. One request
        replaces a per-ticker fan-out over the Share Buybacks dataset: each row is one company's latest
        published reading of one series for one entity it is reported under (a marque, a trial, a plant -
        named in ``entityRef``), with its ORTEX company id beside it. A company reported under several
        entities has one row per entity.

        Built for enterprise consumers: uncharged, and every row joins onto the rest of ORTEX on ``ortexCid``.

        ``GET /api/v11/enterprise/bulk/altdata/share_buybacks/``. Not charged. Plans: enterprise.

        Args:
            region: Which instruments to return: a region name, a two-character ISO-2 country code, or "ALL"
                for the whole covered universe. Defaults to "US". An unrecognized value returns 400
                invalidRegion.
            market: Restrict the response to one market. Case-insensitive. This endpoint covers: `JP`, `KR`,
                `US`. Omit it to receive every market at once - the rows carry their own `market`, so one
                request is enough to chart all of them. An unrecognized value returns `400 invalidMarket`
                naming the accepted set.
            date: The single date to return data for (defaults to the latest available). Format: YYYY-MM-DD.
            series: Restrict the response to one measure within this dataset. Case-insensitive. Carried here:
                `repurchase_value`, `repurchase_shares`, `remaining_authorization`,
                `monthly_shares_purchased`, `monthly_average_price`, `monthly_program_shares`,
                `monthly_remaining_authorization`, `monthly_remaining_authorization_shares`,
                `jp_buyback_authorizations`, `jp_buyback_status_reports`, `jp_buyback_completions`,
                `jp_treasury_cancellations` (and 19 more - see the Alt Data catalog). Omit it to receive every
                measure. A slug is unique within a publisher rather than globally, so where several publishers
                in this dataset use the same one, pair it with `market` or `source` - an ambiguous slug
                returns `400 invalidSeries` naming the alternatives rather than guessing which country you
                meant.
            source: Restrict the response to one publisher. Case-insensitive. Feeding this endpoint:
                `sec_buybacks`, `sec_buyback_monthly`, `tdnet_buybacks`, `sec_tender_offers`,
                `dart_treasury_shares`. Most useful as the disambiguator for a series slug more than one
                publisher uses. An unrecognized value returns `400 invalidSource` naming the accepted set.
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
            An ``OrtexResponse`` whose rows carry ``company``, ``date``, ``entityRef``, ``frequency``,
            ``market``, ``ortexCid``, ``periodDate``, ``publishedAt``, ``publisher``, ``retrievedAt``,
            ``seriesName``, ``seriesSlug``, ``sourceName``, ``sourceOrganization``, ``sourceReportUrl``,
            ``sourceSlug``, ``sourceUrl``, ``unit``, ``value``, ``valueText``, ``valueType``.
        """
        return self._call(
            "GET",
            "share_buybacks/",
            params={
                "region": region,
                "market": market,
                "date": date_param(date),
                "series": series,
                "source": source,
                "page": page,
                "page_size": page_size,
            },
            metered=False,
        )

    def share_buybacks_published(
        self,
        *,
        from_date: DateLike,
        region: str | None = None,
        market: str | None = None,
        to_date: DateLike | None = None,
        series: str | None = None,
        source: str | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """Share buybacks: releases.

        Share buybacks, as a feed: every reading in the Share Buybacks dataset published in a date window, for
        every covered company in a region. Each row is one reading of one series for one entity a company is
        reported under (named in ``entityRef``), with its ORTEX company id beside it.

        Built for enterprise consumers who keep their own copy: uncharged, windowed on the publication date so
        an incremental pull is complete, and joinable onto the rest of ORTEX on ``ortexCid``.

        ``GET /api/v11/enterprise/bulk/altdata/share_buybacks_published/``. Not charged. Plans: enterprise.

        Args:
            from_date: Inclusive start of the returned date window. Format: YYYY-MM-DD.
            region: Which instruments to return: a region name, a two-character ISO-2 country code, or "ALL"
                for the whole covered universe. Defaults to "US". An unrecognized value returns 400
                invalidRegion.
            market: Restrict the response to one market. Case-insensitive. This endpoint covers: `JP`, `KR`,
                `US`. Omit it to receive every market at once - the rows carry their own `market`, so one
                request is enough to chart all of them. An unrecognized value returns `400 invalidMarket`
                naming the accepted set.
            to_date: Inclusive end of the returned date window (defaults to today). Format: YYYY-MM-DD.
            series: Restrict the response to one measure within this dataset. Case-insensitive. Carried here:
                `repurchase_value`, `repurchase_shares`, `remaining_authorization`,
                `monthly_shares_purchased`, `monthly_average_price`, `monthly_program_shares`,
                `monthly_remaining_authorization`, `monthly_remaining_authorization_shares`,
                `jp_buyback_authorizations`, `jp_buyback_status_reports`, `jp_buyback_completions`,
                `jp_treasury_cancellations` (and 19 more - see the Alt Data catalog). Omit it to receive every
                measure. A slug is unique within a publisher rather than globally, so where several publishers
                in this dataset use the same one, pair it with `market` or `source` - an ambiguous slug
                returns `400 invalidSeries` naming the alternatives rather than guessing which country you
                meant.
            source: Restrict the response to one publisher. Case-insensitive. Feeding this endpoint:
                `sec_buybacks`, `sec_buyback_monthly`, `tdnet_buybacks`, `sec_tender_offers`,
                `dart_treasury_shares`. Most useful as the disambiguator for a series slug more than one
                publisher uses. An unrecognized value returns `400 invalidSource` naming the accepted set.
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
            An ``OrtexResponse`` whose rows carry ``company``, ``entityRef``, ``frequency``, ``market``,
            ``ortexCid``, ``periodDate``, ``publishedAt``, ``publisher``, ``retrievedAt``, ``seriesName``,
            ``seriesSlug``, ``sourceName``, ``sourceOrganization``, ``sourceReportUrl``, ``sourceSlug``,
            ``sourceUrl``, ``unit``, ``value``, ``valueText``, ``valueType``.
        """
        return self._call(
            "GET",
            "share_buybacks_published/",
            params={
                "from_date": date_param(from_date),
                "region": region,
                "market": market,
                "to_date": date_param(to_date),
                "series": series,
                "source": source,
                "page": page,
                "page_size": page_size,
            },
            metered=False,
        )

    def solar_interconnections(
        self,
        *,
        region: str | None = None,
        market: str | None = None,
        date: DateLike | None = None,
        series: str | None = None,
        source: str | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """Solar and storage interconnections: snapshot.

        Solar and storage interconnections, for every covered company in a region, as it was known on one
        date. One request replaces a per-ticker fan-out over the Solar Interconnections dataset: each row is
        one company's latest published reading of one series for one entity it is reported under (a marque, a
        trial, a plant - named in ``entityRef``), with its ORTEX company id beside it. A company reported
        under several entities has one row per entity.

        Built for enterprise consumers: uncharged, and every row joins onto the rest of ORTEX on ``ortexCid``.

        ``GET /api/v11/enterprise/bulk/altdata/solar_interconnections/``. Not charged. Plans: enterprise.

        Args:
            region: Which instruments to return: a region name, a two-character ISO-2 country code, or "ALL"
                for the whole covered universe. Defaults to "US". An unrecognized value returns 400
                invalidRegion.
            market: Restrict the response to one market. Case-insensitive. This endpoint covers: `US-CA`. Omit
                it to receive every market at once - the rows carry their own `market`, so one request is
                enough to chart all of them. An unrecognized value returns `400 invalidMarket` naming the
                accepted set.
            date: The single date to return data for (defaults to the latest available). Format: YYYY-MM-DD.
            series: Restrict the response to one measure within this dataset. Case-insensitive. Carried here:
                `inverter_systems`, `inverter_capacity_kw_ac`, `module_systems`, `module_capacity_kw_dc`,
                `installer_systems`, `installer_solar_capacity_kw_dc`. Omit it to receive every measure. A
                slug is unique within a publisher rather than globally, so where several publishers in this
                dataset use the same one, pair it with `market` or `source` - an ambiguous slug returns `400
                invalidSeries` naming the alternatives rather than guessing which country you meant.
            source: Restrict the response to one publisher. Case-insensitive. Feeding this endpoint:
                `california_dgstats`. Most useful as the disambiguator for a series slug more than one
                publisher uses. An unrecognized value returns `400 invalidSource` naming the accepted set.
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
            An ``OrtexResponse`` whose rows carry ``company``, ``date``, ``entityRef``, ``frequency``,
            ``market``, ``ortexCid``, ``periodDate``, ``publishedAt``, ``publisher``, ``retrievedAt``,
            ``seriesName``, ``seriesSlug``, ``sourceName``, ``sourceOrganization``, ``sourceReportUrl``,
            ``sourceSlug``, ``sourceUrl``, ``unit``, ``value``, ``valueText``, ``valueType``.
        """
        return self._call(
            "GET",
            "solar_interconnections/",
            params={
                "region": region,
                "market": market,
                "date": date_param(date),
                "series": series,
                "source": source,
                "page": page,
                "page_size": page_size,
            },
            metered=False,
        )

    def solar_interconnections_published(
        self,
        *,
        from_date: DateLike,
        region: str | None = None,
        market: str | None = None,
        to_date: DateLike | None = None,
        series: str | None = None,
        source: str | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """Solar and storage interconnections: releases.

        Solar and storage interconnections, as a feed: every reading in the Solar Interconnections dataset
        published in a date window, for every covered company in a region. Each row is one reading of one
        series for one entity a company is reported under (named in ``entityRef``), with its ORTEX company id
        beside it.

        Built for enterprise consumers who keep their own copy: uncharged, windowed on the publication date so
        an incremental pull is complete, and joinable onto the rest of ORTEX on ``ortexCid``.

        ``GET /api/v11/enterprise/bulk/altdata/solar_interconnections_published/``. Not charged. Plans:
        enterprise.

        Args:
            from_date: Inclusive start of the returned date window. Format: YYYY-MM-DD.
            region: Which instruments to return: a region name, a two-character ISO-2 country code, or "ALL"
                for the whole covered universe. Defaults to "US". An unrecognized value returns 400
                invalidRegion.
            market: Restrict the response to one market. Case-insensitive. This endpoint covers: `US-CA`. Omit
                it to receive every market at once - the rows carry their own `market`, so one request is
                enough to chart all of them. An unrecognized value returns `400 invalidMarket` naming the
                accepted set.
            to_date: Inclusive end of the returned date window (defaults to today). Format: YYYY-MM-DD.
            series: Restrict the response to one measure within this dataset. Case-insensitive. Carried here:
                `inverter_systems`, `inverter_capacity_kw_ac`, `module_systems`, `module_capacity_kw_dc`,
                `installer_systems`, `installer_solar_capacity_kw_dc`. Omit it to receive every measure. A
                slug is unique within a publisher rather than globally, so where several publishers in this
                dataset use the same one, pair it with `market` or `source` - an ambiguous slug returns `400
                invalidSeries` naming the alternatives rather than guessing which country you meant.
            source: Restrict the response to one publisher. Case-insensitive. Feeding this endpoint:
                `california_dgstats`. Most useful as the disambiguator for a series slug more than one
                publisher uses. An unrecognized value returns `400 invalidSource` naming the accepted set.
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
            An ``OrtexResponse`` whose rows carry ``company``, ``entityRef``, ``frequency``, ``market``,
            ``ortexCid``, ``periodDate``, ``publishedAt``, ``publisher``, ``retrievedAt``, ``seriesName``,
            ``seriesSlug``, ``sourceName``, ``sourceOrganization``, ``sourceReportUrl``, ``sourceSlug``,
            ``sourceUrl``, ``unit``, ``value``, ``valueText``, ``valueType``.
        """
        return self._call(
            "GET",
            "solar_interconnections_published/",
            params={
                "from_date": date_param(from_date),
                "region": region,
                "market": market,
                "to_date": date_param(to_date),
                "series": series,
                "source": source,
                "page": page,
                "page_size": page_size,
            },
            metered=False,
        )

    def space_launches(
        self,
        *,
        region: str | None = None,
        market: str | None = None,
        date: DateLike | None = None,
        series: str | None = None,
        source: str | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """Orbital launches by provider and satellites in orbit by constellation: snapshot.

        Orbital launches by provider and satellites in orbit by constellation, for every covered company in a
        region, as it was known on one date. One request replaces a per-ticker fan-out over the Space Launches
        dataset: each row is one company's latest published reading of one series for one entity it is
        reported under (a marque, a trial, a plant - named in ``entityRef``), with its ORTEX company id beside
        it. A company reported under several entities has one row per entity.

        Built for enterprise consumers: uncharged, and every row joins onto the rest of ORTEX on ``ortexCid``.

        ``GET /api/v11/enterprise/bulk/altdata/space_launches/``. Not charged. Plans: enterprise.

        Args:
            region: Which instruments to return: a region name, a two-character ISO-2 country code, or "ALL"
                for the whole covered universe. Defaults to "US". An unrecognized value returns 400
                invalidRegion.
            market: Restrict the response to one market. Case-insensitive. This endpoint covers: `GLOBAL`.
                Omit it to receive every market at once - the rows carry their own `market`, so one request is
                enough to chart all of them. An unrecognized value returns `400 invalidMarket` naming the
                accepted set.
            date: The single date to return data for (defaults to the latest available). Format: YYYY-MM-DD.
            series: Restrict the response to one measure within this dataset. Case-insensitive. Carried here:
                `orbital_launches`, `orbital_launch_successes`, `orbital_launch_failures`,
                `satellites_in_orbit`, `satellites_launched`, `satellites_reentered`,
                `scheduled_launches_next_30d`, `launches_trailing_12m`, `launch_success_rate_12m`,
                `scheduled_vs_trailing_pace`. Omit it to receive every measure. A slug is unique within a
                publisher rather than globally, so where several publishers in this dataset use the same one,
                pair it with `market` or `source` - an ambiguous slug returns `400 invalidSeries` naming the
                alternatives rather than guessing which country you meant.
            source: Restrict the response to one publisher. Case-insensitive. Feeding this endpoint:
                `space_launches`, `space_launch_schedule`, `ortex_launch_cadence`. Most useful as the
                disambiguator for a series slug more than one publisher uses. An unrecognized value returns
                `400 invalidSource` naming the accepted set.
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
            An ``OrtexResponse`` whose rows carry ``company``, ``date``, ``entityRef``, ``frequency``,
            ``market``, ``ortexCid``, ``periodDate``, ``publishedAt``, ``publisher``, ``retrievedAt``,
            ``seriesName``, ``seriesSlug``, ``sourceName``, ``sourceOrganization``, ``sourceReportUrl``,
            ``sourceSlug``, ``sourceUrl``, ``unit``, ``value``, ``valueText``, ``valueType``.
        """
        return self._call(
            "GET",
            "space_launches/",
            params={
                "region": region,
                "market": market,
                "date": date_param(date),
                "series": series,
                "source": source,
                "page": page,
                "page_size": page_size,
            },
            metered=False,
        )

    def space_launches_published(
        self,
        *,
        from_date: DateLike,
        region: str | None = None,
        market: str | None = None,
        to_date: DateLike | None = None,
        series: str | None = None,
        source: str | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """Orbital launches by provider and satellites in orbit by constellation: releases.

        Orbital launches by provider and satellites in orbit by constellation, as a feed: every reading in the
        Space Launches dataset published in a date window, for every covered company in a region. Each row is
        one reading of one series for one entity a company is reported under (named in ``entityRef``), with
        its ORTEX company id beside it.

        Built for enterprise consumers who keep their own copy: uncharged, windowed on the publication date so
        an incremental pull is complete, and joinable onto the rest of ORTEX on ``ortexCid``.

        ``GET /api/v11/enterprise/bulk/altdata/space_launches_published/``. Not charged. Plans: enterprise.

        Args:
            from_date: Inclusive start of the returned date window. Format: YYYY-MM-DD.
            region: Which instruments to return: a region name, a two-character ISO-2 country code, or "ALL"
                for the whole covered universe. Defaults to "US". An unrecognized value returns 400
                invalidRegion.
            market: Restrict the response to one market. Case-insensitive. This endpoint covers: `GLOBAL`.
                Omit it to receive every market at once - the rows carry their own `market`, so one request is
                enough to chart all of them. An unrecognized value returns `400 invalidMarket` naming the
                accepted set.
            to_date: Inclusive end of the returned date window (defaults to today). Format: YYYY-MM-DD.
            series: Restrict the response to one measure within this dataset. Case-insensitive. Carried here:
                `orbital_launches`, `orbital_launch_successes`, `orbital_launch_failures`,
                `satellites_in_orbit`, `satellites_launched`, `satellites_reentered`,
                `scheduled_launches_next_30d`, `launches_trailing_12m`, `launch_success_rate_12m`,
                `scheduled_vs_trailing_pace`. Omit it to receive every measure. A slug is unique within a
                publisher rather than globally, so where several publishers in this dataset use the same one,
                pair it with `market` or `source` - an ambiguous slug returns `400 invalidSeries` naming the
                alternatives rather than guessing which country you meant.
            source: Restrict the response to one publisher. Case-insensitive. Feeding this endpoint:
                `space_launches`, `space_launch_schedule`, `ortex_launch_cadence`. Most useful as the
                disambiguator for a series slug more than one publisher uses. An unrecognized value returns
                `400 invalidSource` naming the accepted set.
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
            An ``OrtexResponse`` whose rows carry ``company``, ``entityRef``, ``frequency``, ``market``,
            ``ortexCid``, ``periodDate``, ``publishedAt``, ``publisher``, ``retrievedAt``, ``seriesName``,
            ``seriesSlug``, ``sourceName``, ``sourceOrganization``, ``sourceReportUrl``, ``sourceSlug``,
            ``sourceUrl``, ``unit``, ``value``, ``valueText``, ``valueType``.
        """
        return self._call(
            "GET",
            "space_launches_published/",
            params={
                "from_date": date_param(from_date),
                "region": region,
                "market": market,
                "to_date": date_param(to_date),
                "series": series,
                "source": source,
                "page": page,
                "page_size": page_size,
            },
            metered=False,
        )

    def telecom_subscribers(
        self,
        *,
        region: str | None = None,
        market: str | None = None,
        date: DateLike | None = None,
        series: str | None = None,
        source: str | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """Telecom subscribers and number portability: snapshot.

        Telecom subscribers and number portability, for every covered company in a region, as it was known on
        one date. One request replaces a per-ticker fan-out over the Telecom Subscribers dataset: each row is
        one company's latest published reading of one series for one entity it is reported under (a marque, a
        trial, a plant - named in ``entityRef``), with its ORTEX company id beside it. A company reported
        under several entities has one row per entity.

        Built for enterprise consumers: uncharged, and every row joins onto the rest of ORTEX on ``ortexCid``.

        ``GET /api/v11/enterprise/bulk/altdata/telecom_subscribers/``. Not charged. Plans: enterprise.

        Args:
            region: Which instruments to return: a region name, a two-character ISO-2 country code, or "ALL"
                for the whole covered universe. Defaults to "US". An unrecognized value returns 400
                invalidRegion.
            market: Restrict the response to one market. Case-insensitive. This endpoint covers: `ES`, `IN`.
                Omit it to receive every market at once - the rows carry their own `market`, so one request is
                enough to chart all of them. An unrecognized value returns `400 invalidMarket` naming the
                accepted set.
            date: The single date to return data for (defaults to the latest available). Format: YYYY-MM-DD.
            series: Restrict the response to one measure within this dataset. Case-insensitive. Carried here:
                `broadband_subscribers`, `broadband_market_share_pct`, `wireless_broadband_subscribers`,
                `wired_broadband_subscribers`, `mnp_requests`, `mobile_lines`, `mobile_lines_market`,
                `fixed_lines`, `fixed_lines_market`, `broadband_lines`, `broadband_lines_market`,
                `mobile_port_in` (and 2 more - see the Alt Data catalog). Omit it to receive every measure. A
                slug is unique within a publisher rather than globally, so where several publishers in this
                dataset use the same one, pair it with `market` or `source` - an ambiguous slug returns `400
                invalidSeries` naming the alternatives rather than guessing which country you meant.
            source: Restrict the response to one publisher. Case-insensitive. Feeding this endpoint:
                `trai_subscriptions`, `cnmc_telecom`. Most useful as the disambiguator for a series slug more
                than one publisher uses. An unrecognized value returns `400 invalidSource` naming the accepted
                set.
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
            An ``OrtexResponse`` whose rows carry ``company``, ``date``, ``entityRef``, ``frequency``,
            ``market``, ``ortexCid``, ``periodDate``, ``publishedAt``, ``publisher``, ``retrievedAt``,
            ``seriesName``, ``seriesSlug``, ``sourceName``, ``sourceOrganization``, ``sourceReportUrl``,
            ``sourceSlug``, ``sourceUrl``, ``unit``, ``value``, ``valueText``, ``valueType``.
        """
        return self._call(
            "GET",
            "telecom_subscribers/",
            params={
                "region": region,
                "market": market,
                "date": date_param(date),
                "series": series,
                "source": source,
                "page": page,
                "page_size": page_size,
            },
            metered=False,
        )

    def telecom_subscribers_published(
        self,
        *,
        from_date: DateLike,
        region: str | None = None,
        market: str | None = None,
        to_date: DateLike | None = None,
        series: str | None = None,
        source: str | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """Telecom subscribers and number portability: releases.

        Telecom subscribers and number portability, as a feed: every reading in the Telecom Subscribers
        dataset published in a date window, for every covered company in a region. Each row is one reading of
        one series for one entity a company is reported under (named in ``entityRef``), with its ORTEX company
        id beside it.

        Built for enterprise consumers who keep their own copy: uncharged, windowed on the publication date so
        an incremental pull is complete, and joinable onto the rest of ORTEX on ``ortexCid``.

        ``GET /api/v11/enterprise/bulk/altdata/telecom_subscribers_published/``. Not charged. Plans:
        enterprise.

        Args:
            from_date: Inclusive start of the returned date window. Format: YYYY-MM-DD.
            region: Which instruments to return: a region name, a two-character ISO-2 country code, or "ALL"
                for the whole covered universe. Defaults to "US". An unrecognized value returns 400
                invalidRegion.
            market: Restrict the response to one market. Case-insensitive. This endpoint covers: `ES`, `IN`.
                Omit it to receive every market at once - the rows carry their own `market`, so one request is
                enough to chart all of them. An unrecognized value returns `400 invalidMarket` naming the
                accepted set.
            to_date: Inclusive end of the returned date window (defaults to today). Format: YYYY-MM-DD.
            series: Restrict the response to one measure within this dataset. Case-insensitive. Carried here:
                `broadband_subscribers`, `broadband_market_share_pct`, `wireless_broadband_subscribers`,
                `wired_broadband_subscribers`, `mnp_requests`, `mobile_lines`, `mobile_lines_market`,
                `fixed_lines`, `fixed_lines_market`, `broadband_lines`, `broadband_lines_market`,
                `mobile_port_in` (and 2 more - see the Alt Data catalog). Omit it to receive every measure. A
                slug is unique within a publisher rather than globally, so where several publishers in this
                dataset use the same one, pair it with `market` or `source` - an ambiguous slug returns `400
                invalidSeries` naming the alternatives rather than guessing which country you meant.
            source: Restrict the response to one publisher. Case-insensitive. Feeding this endpoint:
                `trai_subscriptions`, `cnmc_telecom`. Most useful as the disambiguator for a series slug more
                than one publisher uses. An unrecognized value returns `400 invalidSource` naming the accepted
                set.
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
            An ``OrtexResponse`` whose rows carry ``company``, ``entityRef``, ``frequency``, ``market``,
            ``ortexCid``, ``periodDate``, ``publishedAt``, ``publisher``, ``retrievedAt``, ``seriesName``,
            ``seriesSlug``, ``sourceName``, ``sourceOrganization``, ``sourceReportUrl``, ``sourceSlug``,
            ``sourceUrl``, ``unit``, ``value``, ``valueText``, ``valueType``.
        """
        return self._call(
            "GET",
            "telecom_subscribers_published/",
            params={
                "from_date": date_param(from_date),
                "region": region,
                "market": market,
                "to_date": date_param(to_date),
                "series": series,
                "source": source,
                "page": page,
                "page_size": page_size,
            },
            metered=False,
        )

    def transit_ridership(
        self,
        *,
        region: str | None = None,
        market: str | None = None,
        date: DateLike | None = None,
        series: str | None = None,
        source: str | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """Public transport passenger journeys by operator: snapshot.

        Public transport passenger journeys by operator, for every covered company in a region, as it was
        known on one date. One request replaces a per-ticker fan-out over the Transit Ridership dataset: each
        row is one company's latest published reading of one series for one entity it is reported under (a
        marque, a trial, a plant - named in ``entityRef``), with its ORTEX company id beside it. A company
        reported under several entities has one row per entity.

        Built for enterprise consumers: uncharged, and every row joins onto the rest of ORTEX on ``ortexCid``.

        ``GET /api/v11/enterprise/bulk/altdata/transit_ridership/``. Not charged. Plans: enterprise.

        Args:
            region: Which instruments to return: a region name, a two-character ISO-2 country code, or "ALL"
                for the whole covered universe. Defaults to "US". An unrecognized value returns 400
                invalidRegion.
            market: Restrict the response to one market. Case-insensitive. This endpoint covers: `HK`. Omit it
                to receive every market at once - the rows carry their own `market`, so one request is enough
                to chart all of them. An unrecognized value returns `400 invalidMarket` naming the accepted
                set.
            date: The single date to return data for (defaults to the latest available). Format: YYYY-MM-DD.
            series: Restrict the response to one measure within this dataset. Case-insensitive. Carried here:
                `passenger_journeys`, `mtr_line_group_journeys`, `passenger_journeys_total`. Omit it to
                receive every measure. A slug is unique within a publisher rather than globally, so where
                several publishers in this dataset use the same one, pair it with `market` or `source` - an
                ambiguous slug returns `400 invalidSeries` naming the alternatives rather than guessing which
                country you meant.
            source: Restrict the response to one publisher. Case-insensitive. Feeding this endpoint:
                `hk_td_passenger_journeys`. Most useful as the disambiguator for a series slug more than one
                publisher uses. An unrecognized value returns `400 invalidSource` naming the accepted set.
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
            An ``OrtexResponse`` whose rows carry ``company``, ``date``, ``entityRef``, ``frequency``,
            ``market``, ``ortexCid``, ``periodDate``, ``publishedAt``, ``publisher``, ``retrievedAt``,
            ``seriesName``, ``seriesSlug``, ``sourceName``, ``sourceOrganization``, ``sourceReportUrl``,
            ``sourceSlug``, ``sourceUrl``, ``unit``, ``value``, ``valueText``, ``valueType``.
        """
        return self._call(
            "GET",
            "transit_ridership/",
            params={
                "region": region,
                "market": market,
                "date": date_param(date),
                "series": series,
                "source": source,
                "page": page,
                "page_size": page_size,
            },
            metered=False,
        )

    def transit_ridership_published(
        self,
        *,
        from_date: DateLike,
        region: str | None = None,
        market: str | None = None,
        to_date: DateLike | None = None,
        series: str | None = None,
        source: str | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """Public transport passenger journeys by operator: releases.

        Public transport passenger journeys by operator, as a feed: every reading in the Transit Ridership
        dataset published in a date window, for every covered company in a region. Each row is one reading of
        one series for one entity a company is reported under (named in ``entityRef``), with its ORTEX company
        id beside it.

        Built for enterprise consumers who keep their own copy: uncharged, windowed on the publication date so
        an incremental pull is complete, and joinable onto the rest of ORTEX on ``ortexCid``.

        ``GET /api/v11/enterprise/bulk/altdata/transit_ridership_published/``. Not charged. Plans: enterprise.

        Args:
            from_date: Inclusive start of the returned date window. Format: YYYY-MM-DD.
            region: Which instruments to return: a region name, a two-character ISO-2 country code, or "ALL"
                for the whole covered universe. Defaults to "US". An unrecognized value returns 400
                invalidRegion.
            market: Restrict the response to one market. Case-insensitive. This endpoint covers: `HK`. Omit it
                to receive every market at once - the rows carry their own `market`, so one request is enough
                to chart all of them. An unrecognized value returns `400 invalidMarket` naming the accepted
                set.
            to_date: Inclusive end of the returned date window (defaults to today). Format: YYYY-MM-DD.
            series: Restrict the response to one measure within this dataset. Case-insensitive. Carried here:
                `passenger_journeys`, `mtr_line_group_journeys`, `passenger_journeys_total`. Omit it to
                receive every measure. A slug is unique within a publisher rather than globally, so where
                several publishers in this dataset use the same one, pair it with `market` or `source` - an
                ambiguous slug returns `400 invalidSeries` naming the alternatives rather than guessing which
                country you meant.
            source: Restrict the response to one publisher. Case-insensitive. Feeding this endpoint:
                `hk_td_passenger_journeys`. Most useful as the disambiguator for a series slug more than one
                publisher uses. An unrecognized value returns `400 invalidSource` naming the accepted set.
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
            An ``OrtexResponse`` whose rows carry ``company``, ``entityRef``, ``frequency``, ``market``,
            ``ortexCid``, ``periodDate``, ``publishedAt``, ``publisher``, ``retrievedAt``, ``seriesName``,
            ``seriesSlug``, ``sourceName``, ``sourceOrganization``, ``sourceReportUrl``, ``sourceSlug``,
            ``sourceUrl``, ``unit``, ``value``, ``valueText``, ``valueType``.
        """
        return self._call(
            "GET",
            "transit_ridership_published/",
            params={
                "from_date": date_param(from_date),
                "region": region,
                "market": market,
                "to_date": date_param(to_date),
                "series": series,
                "source": source,
                "page": page,
                "page_size": page_size,
            },
            metered=False,
        )

    def vehicle_registrations(
        self,
        *,
        region: str | None = None,
        market: str | None = None,
        date: DateLike | None = None,
        series: str | None = None,
        source: str | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """New vehicle registrations: snapshot.

        New vehicle registrations, for every covered company in a region, as it was known on one date. One
        request replaces a per-ticker fan-out over the Vehicle Registrations dataset: each row is one
        company's latest published reading of one series for one entity it is reported under (a marque, a
        trial, a plant - named in ``entityRef``), with its ORTEX company id beside it. A company reported
        under several entities has one row per entity.

        Built for enterprise consumers: uncharged, and every row joins onto the rest of ORTEX on ``ortexCid``.

        ``GET /api/v11/enterprise/bulk/altdata/vehicle_registrations/``. Not charged. Plans: enterprise.

        Args:
            region: Which instruments to return: a region name, a two-character ISO-2 country code, or "ALL"
                for the whole covered universe. Defaults to "US". An unrecognized value returns 400
                invalidRegion.
            market: Restrict the response to one market. Case-insensitive. This endpoint covers: `AT`, `AU`,
                `BE`, `BG`, `CH`, `CY`, `CZ`, `DE`, `DK`, `EE`, `ES`, `EU`, `EU-EFTA-UK`, `FI`, `FR`, `GB`,
                `GR`, `HK`, `HR`, `HU`, `IE`, `IN`, `IS`, `IT`, `JP`, `KR`, `LT`, `LU`, `LV`, `MT`, `MX`,
                `MY`, `NL`, `NO`, `NZ`, `PL`, `PT`, `RO`, `SE`, `SG`, `SI`, `SK`, `UA`, `US`, `US-CA`,
                `US-CO`, `US-CT`, `US-ME`, `US-MN`, `US-MO`, `US-MT`, `US-NJ`, `US-NM`, `US-NY`, `US-OR`,
                `US-TN`, `US-WA`. Omit it to receive every market at once - the rows carry their own `market`,
                so one request is enough to chart all of them. An unrecognized value returns `400
                invalidMarket` naming the accepted set.
            date: The single date to return data for (defaults to the latest available). Format: YYYY-MM-DD.
            series: Restrict the response to one measure within this dataset. Case-insensitive. Carried here:
                `car_registrations_group_eu`, `car_registrations_group_eu_efta_uk`,
                `car_registrations_brand_eu`, `car_registrations_brand_eu_efta_uk`,
                `car_registrations_make_au_vic`, `car_registrations_be`, `zev_sales_make_us_ca`,
                `car_registrations_pl`, `car_registrations_make_ch`, `car_registrations_ie`,
                `car_registrations_bev_ie`, `car_registrations_cz` (and 96 more - see the Alt Data catalog).
                Omit it to receive every measure. A slug is unique within a publisher rather than globally, so
                where several publishers in this dataset use the same one, pair it with `market` or `source` -
                an ambiguous slug returns `400 invalidSeries` naming the alternatives rather than guessing
                which country you meant.
            source: Restrict the response to one publisher. Case-insensitive. Feeding this endpoint:
                `acea_registrations`, `au_registrations`, `be_registrations`, `ca_zev_sales`,
                `cepik_registrations`, `ch_registrations`, `cso_registrations`, `cz_registrations`,
                `dft_registrations`, `dgt_registrations`, `ee_registrations`, `eea_registrations`,
                `gr_registrations`, `hk_registrations`, `inegi_vehicle_sales`, `jada_registrations`,
                `kba_registrations`, `lu_registrations`, `lv_registrations`, `mit_registrations`,
                `my_registrations`, `nz_registrations`, `rdw_registrations`, `sg_registrations`,
                `statistik_austria_registrations`, `traficom_registrations`, `ua_registrations`,
                `us_oem_sales`, `us_state_registrations`, `atlas_ev_registrations`, `vahan_registrations`,
                `krx_auto_sales`, `bse_auto_sales`, `us_state_ev_fleet_make`. Most useful as the disambiguator
                for a series slug more than one publisher uses. An unrecognized value returns `400
                invalidSource` naming the accepted set.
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
            An ``OrtexResponse`` whose rows carry ``company``, ``date``, ``entityRef``, ``frequency``,
            ``market``, ``ortexCid``, ``periodDate``, ``publishedAt``, ``publisher``, ``retrievedAt``,
            ``seriesName``, ``seriesSlug``, ``sourceName``, ``sourceOrganization``, ``sourceReportUrl``,
            ``sourceSlug``, ``sourceUrl``, ``unit``, ``value``, ``valueText``, ``valueType``.
        """
        return self._call(
            "GET",
            "vehicle_registrations/",
            params={
                "region": region,
                "market": market,
                "date": date_param(date),
                "series": series,
                "source": source,
                "page": page,
                "page_size": page_size,
            },
            metered=False,
        )

    def vehicle_registrations_published(
        self,
        *,
        from_date: DateLike,
        region: str | None = None,
        market: str | None = None,
        to_date: DateLike | None = None,
        series: str | None = None,
        source: str | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """New vehicle registrations: releases.

        New vehicle registrations, as a feed: every reading in the Vehicle Registrations dataset published in
        a date window, for every covered company in a region. Each row is one reading of one series for one
        entity a company is reported under (named in ``entityRef``), with its ORTEX company id beside it.

        Built for enterprise consumers who keep their own copy: uncharged, windowed on the publication date so
        an incremental pull is complete, and joinable onto the rest of ORTEX on ``ortexCid``.

        ``GET /api/v11/enterprise/bulk/altdata/vehicle_registrations_published/``. Not charged. Plans:
        enterprise.

        Args:
            from_date: Inclusive start of the returned date window. Format: YYYY-MM-DD.
            region: Which instruments to return: a region name, a two-character ISO-2 country code, or "ALL"
                for the whole covered universe. Defaults to "US". An unrecognized value returns 400
                invalidRegion.
            market: Restrict the response to one market. Case-insensitive. This endpoint covers: `AT`, `AU`,
                `BE`, `BG`, `CH`, `CY`, `CZ`, `DE`, `DK`, `EE`, `ES`, `EU`, `EU-EFTA-UK`, `FI`, `FR`, `GB`,
                `GR`, `HK`, `HR`, `HU`, `IE`, `IN`, `IS`, `IT`, `JP`, `KR`, `LT`, `LU`, `LV`, `MT`, `MX`,
                `MY`, `NL`, `NO`, `NZ`, `PL`, `PT`, `RO`, `SE`, `SG`, `SI`, `SK`, `UA`, `US`, `US-CA`,
                `US-CO`, `US-CT`, `US-ME`, `US-MN`, `US-MO`, `US-MT`, `US-NJ`, `US-NM`, `US-NY`, `US-OR`,
                `US-TN`, `US-WA`. Omit it to receive every market at once - the rows carry their own `market`,
                so one request is enough to chart all of them. An unrecognized value returns `400
                invalidMarket` naming the accepted set.
            to_date: Inclusive end of the returned date window (defaults to today). Format: YYYY-MM-DD.
            series: Restrict the response to one measure within this dataset. Case-insensitive. Carried here:
                `car_registrations_group_eu`, `car_registrations_group_eu_efta_uk`,
                `car_registrations_brand_eu`, `car_registrations_brand_eu_efta_uk`,
                `car_registrations_make_au_vic`, `car_registrations_be`, `zev_sales_make_us_ca`,
                `car_registrations_pl`, `car_registrations_make_ch`, `car_registrations_ie`,
                `car_registrations_bev_ie`, `car_registrations_cz` (and 96 more - see the Alt Data catalog).
                Omit it to receive every measure. A slug is unique within a publisher rather than globally, so
                where several publishers in this dataset use the same one, pair it with `market` or `source` -
                an ambiguous slug returns `400 invalidSeries` naming the alternatives rather than guessing
                which country you meant.
            source: Restrict the response to one publisher. Case-insensitive. Feeding this endpoint:
                `acea_registrations`, `au_registrations`, `be_registrations`, `ca_zev_sales`,
                `cepik_registrations`, `ch_registrations`, `cso_registrations`, `cz_registrations`,
                `dft_registrations`, `dgt_registrations`, `ee_registrations`, `eea_registrations`,
                `gr_registrations`, `hk_registrations`, `inegi_vehicle_sales`, `jada_registrations`,
                `kba_registrations`, `lu_registrations`, `lv_registrations`, `mit_registrations`,
                `my_registrations`, `nz_registrations`, `rdw_registrations`, `sg_registrations`,
                `statistik_austria_registrations`, `traficom_registrations`, `ua_registrations`,
                `us_oem_sales`, `us_state_registrations`, `atlas_ev_registrations`, `vahan_registrations`,
                `krx_auto_sales`, `bse_auto_sales`, `us_state_ev_fleet_make`. Most useful as the disambiguator
                for a series slug more than one publisher uses. An unrecognized value returns `400
                invalidSource` naming the accepted set.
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
            An ``OrtexResponse`` whose rows carry ``company``, ``entityRef``, ``frequency``, ``market``,
            ``ortexCid``, ``periodDate``, ``publishedAt``, ``publisher``, ``retrievedAt``, ``seriesName``,
            ``seriesSlug``, ``sourceName``, ``sourceOrganization``, ``sourceReportUrl``, ``sourceSlug``,
            ``sourceUrl``, ``unit``, ``value``, ``valueText``, ``valueType``.
        """
        return self._call(
            "GET",
            "vehicle_registrations_published/",
            params={
                "from_date": date_param(from_date),
                "region": region,
                "market": market,
                "to_date": date_param(to_date),
                "series": series,
                "source": source,
                "page": page,
                "page_size": page_size,
            },
            metered=False,
        )

    def vehicle_safety(
        self,
        *,
        region: str | None = None,
        market: str | None = None,
        date: DateLike | None = None,
        series: str | None = None,
        source: str | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """Vehicle safety complaints, recalls and investigations: snapshot.

        Vehicle safety complaints, recalls and investigations, for every covered company in a region, as it
        was known on one date. One request replaces a per-ticker fan-out over the Vehicle Safety dataset: each
        row is one company's latest published reading of one series for one entity it is reported under (a
        marque, a trial, a plant - named in ``entityRef``), with its ORTEX company id beside it. A company
        reported under several entities has one row per entity.

        Built for enterprise consumers: uncharged, and every row joins onto the rest of ORTEX on ``ortexCid``.

        ``GET /api/v11/enterprise/bulk/altdata/vehicle_safety/``. Not charged. Plans: enterprise.

        Args:
            region: Which instruments to return: a region name, a two-character ISO-2 country code, or "ALL"
                for the whole covered universe. Defaults to "US". An unrecognized value returns 400
                invalidRegion.
            market: Restrict the response to one market. Case-insensitive. This endpoint covers: `US`. Omit it
                to receive every market at once - the rows carry their own `market`, so one request is enough
                to chart all of them. An unrecognized value returns `400 invalidMarket` naming the accepted
                set.
            date: The single date to return data for (defaults to the latest available). Format: YYYY-MM-DD.
            series: Restrict the response to one measure within this dataset. Case-insensitive. Carried here:
                `complaints`, `complaints_crash_fire_injury`, `recall_campaigns`, `recall_units`,
                `investigations_opened`. Omit it to receive every measure. A slug is unique within a publisher
                rather than globally, so where several publishers in this dataset use the same one, pair it
                with `market` or `source` - an ambiguous slug returns `400 invalidSeries` naming the
                alternatives rather than guessing which country you meant.
            source: Restrict the response to one publisher. Case-insensitive. Feeding this endpoint:
                `nhtsa_complaints`. Most useful as the disambiguator for a series slug more than one publisher
                uses. An unrecognized value returns `400 invalidSource` naming the accepted set.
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
            An ``OrtexResponse`` whose rows carry ``company``, ``date``, ``entityRef``, ``frequency``,
            ``market``, ``ortexCid``, ``periodDate``, ``publishedAt``, ``publisher``, ``retrievedAt``,
            ``seriesName``, ``seriesSlug``, ``sourceName``, ``sourceOrganization``, ``sourceReportUrl``,
            ``sourceSlug``, ``sourceUrl``, ``unit``, ``value``, ``valueText``, ``valueType``.
        """
        return self._call(
            "GET",
            "vehicle_safety/",
            params={
                "region": region,
                "market": market,
                "date": date_param(date),
                "series": series,
                "source": source,
                "page": page,
                "page_size": page_size,
            },
            metered=False,
        )

    def vehicle_safety_published(
        self,
        *,
        from_date: DateLike,
        region: str | None = None,
        market: str | None = None,
        to_date: DateLike | None = None,
        series: str | None = None,
        source: str | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """Vehicle safety complaints, recalls and investigations: releases.

        Vehicle safety complaints, recalls and investigations, as a feed: every reading in the Vehicle Safety
        dataset published in a date window, for every covered company in a region. Each row is one reading of
        one series for one entity a company is reported under (named in ``entityRef``), with its ORTEX company
        id beside it.

        Built for enterprise consumers who keep their own copy: uncharged, windowed on the publication date so
        an incremental pull is complete, and joinable onto the rest of ORTEX on ``ortexCid``.

        ``GET /api/v11/enterprise/bulk/altdata/vehicle_safety_published/``. Not charged. Plans: enterprise.

        Args:
            from_date: Inclusive start of the returned date window. Format: YYYY-MM-DD.
            region: Which instruments to return: a region name, a two-character ISO-2 country code, or "ALL"
                for the whole covered universe. Defaults to "US". An unrecognized value returns 400
                invalidRegion.
            market: Restrict the response to one market. Case-insensitive. This endpoint covers: `US`. Omit it
                to receive every market at once - the rows carry their own `market`, so one request is enough
                to chart all of them. An unrecognized value returns `400 invalidMarket` naming the accepted
                set.
            to_date: Inclusive end of the returned date window (defaults to today). Format: YYYY-MM-DD.
            series: Restrict the response to one measure within this dataset. Case-insensitive. Carried here:
                `complaints`, `complaints_crash_fire_injury`, `recall_campaigns`, `recall_units`,
                `investigations_opened`. Omit it to receive every measure. A slug is unique within a publisher
                rather than globally, so where several publishers in this dataset use the same one, pair it
                with `market` or `source` - an ambiguous slug returns `400 invalidSeries` naming the
                alternatives rather than guessing which country you meant.
            source: Restrict the response to one publisher. Case-insensitive. Feeding this endpoint:
                `nhtsa_complaints`. Most useful as the disambiguator for a series slug more than one publisher
                uses. An unrecognized value returns `400 invalidSource` naming the accepted set.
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
            An ``OrtexResponse`` whose rows carry ``company``, ``entityRef``, ``frequency``, ``market``,
            ``ortexCid``, ``periodDate``, ``publishedAt``, ``publisher``, ``retrievedAt``, ``seriesName``,
            ``seriesSlug``, ``sourceName``, ``sourceOrganization``, ``sourceReportUrl``, ``sourceSlug``,
            ``sourceUrl``, ``unit``, ``value``, ``valueText``, ``valueType``.
        """
        return self._call(
            "GET",
            "vehicle_safety_published/",
            params={
                "from_date": date_param(from_date),
                "region": region,
                "market": market,
                "to_date": date_param(to_date),
                "series": series,
                "source": source,
                "page": page,
                "page_size": page_size,
            },
            metered=False,
        )


class BulkBonds(Resource):
    """``/api/v11/enterprise/bulk/bonds/``."""

    def reference(
        self,
        *,
        region: str | None = None,
        since: DateTimeLike | None = None,
        ortex_cid: int | None = None,
        currency: str | None = None,
        status: str | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """Bonds.

        The ORTEX bond master: one row per bond, tied to its issuer and, where ORTEX covers the issuer's
        shares, to the same ortexCid our equity endpoints use. Each row carries the bond's terms, its current
        credit ratings, Eurosystem collateral eligibility, and two borrowing indicators ORTEX derives for it:
        the share of the issue on loan and whether the bond is special.

        Terms are resolved from several sources, strongest first: the bond's own offering document (read by
        rules and by a model, and stored only where the quoted text is in the document and the two readings
        agree), national official databases, ESMA FIRDS, the issuer's offering announcement, and the security
        record. fieldSources names the source of every resolved term, so you can see why a value is what it
        is.

        The borrowing indicators are ORTEX estimates, as of lendingAsOf. A bond on loan is not the same as a
        short position: much bond borrowing finances dealer inventory. isSpecial marks the bonds that are both
        among the most expensive to borrow that day and in short supply, the combination research finds
        informative.

        Built for enterprise consumers: page through a region once, then pull incrementally with since,
        feeding back the largest updatedAt you hold. CSV downloads return every matching row in one file, so
        they require ortex_cid or since; use the bulk files for a full-universe copy. The response is
        uncharged (no credits).

        ``GET /api/v11/enterprise/bulk/bonds/reference/``. Not charged. Plans: enterprise.

        Args:
            region: Which instruments to return: a region name, a two-character ISO-2 country code, or "ALL"
                for the whole covered universe. Defaults to "US". An unrecognized value returns 400
                invalidRegion.
            since: Return only rows whose own timestamp is **after** this instant, for incremental pulls:
                `updatedAt` on snapshot endpoints, `publishedAt` on content feeds. ISO 8601; a value with no
                timezone offset is read as UTC. Feed back the largest such timestamp you have already stored.
                On a snapshot endpoint, when `since` is supplied and `date` is not, the response spans every
                date rather than the default day, so a restated figure for an earlier date reaches you. A
                value that is not a timestamp returns 400 invalidSince.
            ortex_cid: Return only the bonds of the company with this ORTEX company id (the ortexCid on our
                equity endpoints): bonds it issued itself and bonds issued by subsidiaries that GLEIF
                consolidates into it (parentOrtexCid).
            currency: Return only bonds denominated in this ISO 4217 currency (case-insensitive).
            status: Return only bonds in this lifecycle state: active, matured, called, defaulted, inactive.
                Omit it for every state. Any other value returns 400 invalidSelection.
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
            An ``OrtexResponse`` whose rows carry ``businessDayConvention``, ``callSchedule``, ``cfi``,
            ``couponFrequency``, ``couponRate``, ``couponType``, ``currency``, ``dayCount``, ``denomination``,
            ``ecbEligible``, ``ecbHaircutPct``, ``features``, ``fieldSources``, ``figi``, ``firstCouponDate``,
            ``floatingIndex``, ``floatingSpreadBp``, ``governingLaw``, ``guarantorName``, ``isPerpetual``,
            ``isSpecial``, ``isin``, ``issueDate``, ``issuePrice``, ``issuedAmount``, ``issuerCountry``,
            ``issuerLei``, ``issuerName``, ``lendingAsOf``, ``makeWholeSpreadBp``, ``maturityDate``, ``name``,
            ``ortexBid``, ``ortexCid``, ``parentOrtexCid``, ``pctOfIssueOnLoan``, ``putSchedule``,
            ``ratingFitch``, ``ratingMoodys``, ``ratingSp``, ``securityType``, ``seniority``, ``status``,
            ``updatedAt``, ``venues``.
        """
        return self._call(
            "GET",
            "reference/",
            params={
                "region": region,
                "since": datetime_param(since),
                "ortex_cid": ortex_cid,
                "currency": currency,
                "status": status,
                "page": page,
                "page_size": page_size,
            },
            metered=False,
        )

    def short_interest(
        self,
        *,
        region: str | None = None,
        date: DateLike | None = None,
        ortex_cid: int | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """Bond short interest.

        Estimated short interest for every bond with securities lending on one date: one row per bond, keyed
        on ortexBid and tied to the issuer's ortexCid where ORTEX covers its shares.

        Bond short interest at ORTEX is an estimate: the face value of a bond on loan as a share of the amount
        issued, from the daily securities lending data ORTEX receives. It is not modeled like our equity short
        interest estimate. No regulator publishes bond short interest to calibrate a model against: FINRA
        short interest covers equities only, and TRACE reports trades, not positions. Bond borrowing also
        finances dealer inventory, so the estimate overstates outright short positions. Read isSpecial beside
        it.

        region selects on the issuer's country, as on the bond reference endpoint; ortex_cid keeps one
        company's bonds and those of subsidiaries rolled up to it (parentOrtexCid). date defaults to the
        latest lending file date; history starts on 2012-01-03.

        This is a bond dataset, separate from the equity short interest endpoints: the figures here are never
        part of an equity short interest estimate, and the equity estimates are never derived from them.

        ``GET /api/v11/enterprise/bulk/bonds/short_interest/``. Not charged. Plans: enterprise.

        Args:
            region: Which instruments to return: a region name, a two-character ISO-2 country code, or "ALL"
                for the whole covered universe. Defaults to "US". An unrecognized value returns 400
                invalidRegion.
            date: The single date to return data for (defaults to the latest available). Format: YYYY-MM-DD.
            ortex_cid: Return only the bonds of the company with this ORTEX company id (the ortexCid on our
                equity endpoints): bonds it issued itself and bonds issued by subsidiaries that GLEIF
                consolidates into it (parentOrtexCid).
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
            An ``OrtexResponse`` whose rows carry ``amountIssued``, ``currency``, ``date``, ``isSpecial``,
            ``isin``, ``issuer``, ``ortexBid``, ``ortexCid``, ``parentOrtexCid``,
            ``shortInterestPctOfIssueEst``.
        """
        return self._call(
            "GET",
            "short_interest/",
            params={
                "region": region,
                "date": date_param(date),
                "ortex_cid": ortex_cid,
                "page": page,
                "page_size": page_size,
            },
            metered=False,
        )


class BulkBuybacks(Resource):
    """``/api/v11/enterprise/bulk/buybacks/``."""

    def executions(
        self,
        *,
        from_date: DateLike,
        region: str | None = None,
        to_date: DateLike | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """Buybacks.

        Region-wide executed share buybacks over a period-date window. One request returns every filed quarter
        of repurchase activity, for every listing in the requested region, whose fiscal quarter ends inside
        the window - the same rows the single-stock buybacks endpoint serves, without a per-ticker fan-out.

        This API returns what a company actually spent repurchasing its own stock, per fiscal quarter,
        together with the number of shares repurchased and how much repurchase authorization remains. Figures
        are read from the company's own filings.

        This is executed activity, not an announcement. A buyback authorization is a statement of intent, and
        a large share of announced programmes are never fully executed, so a company with a large announced
        programme may appear here with little or no spend. Announced programmes are served by the Corporate
        Actions events endpoint.

        Built for enterprise consumers: the response is uncharged (no credits), and every row carries the full
        instrument-identity block so it can be joined straight onto your own security master.

        ``GET /api/v11/enterprise/bulk/buybacks/executions/``. Not charged. Plans: enterprise.

        Args:
            from_date: Inclusive start of the returned date window. Format: YYYY-MM-DD.
            region: Which instruments to return: a region name, a two-character ISO-2 country code, or "ALL"
                for the whole covered universe. Defaults to "US". An unrecognized value returns 400
                invalidRegion.
            to_date: Inclusive end of the returned date window (defaults to today). Format: YYYY-MM-DD.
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
            An ``OrtexResponse`` whose rows carry ``company``, ``exchange``, ``exchangeCountry``, ``figi``,
            ``isin``, ``mainTid``, ``mic``, ``operatingMic``, ``ortexCid``, ``ortexSid``, ``ortexTid``,
            ``periodDate``, ``publishedAt``, ``remainingAuthorization``, ``shareClassFigi``, ``shares``,
            ``sourceRef``, ``ticker``, ``tidCurrency``, ``value``.
        """
        return self._call(
            "GET",
            "executions/",
            params={
                "from_date": date_param(from_date),
                "region": region,
                "to_date": date_param(to_date),
                "page": page,
                "page_size": page_size,
            },
            metered=False,
        )


class BulkCorporateActions(Resource):
    """``/api/v11/enterprise/bulk/corporate_actions/``."""

    def events(
        self,
        *,
        from_date: DateLike,
        region: str | None = None,
        to_date: DateLike | None = None,
        types: str | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """Corporate actions.

        Region-wide corporate-action events over a date window. One request returns the typed corporate-action
        feed - splits, dividends, M&A deals, spin-offs, buyback programs, index constituent changes and
        lock-up expiries - for every listing in the requested region, the same rows the single-stock corporate
        actions endpoint serves, without the deal roles and counterparties.

        Built for enterprise consumers: the response is uncharged (no credits), and every row carries the full
        instrument-identity block so it can be joined straight onto your own security master.

        ``GET /api/v11/enterprise/bulk/corporate_actions/events/``. Not charged. Plans: enterprise.

        Args:
            from_date: Inclusive start of the returned date window. Format: YYYY-MM-DD.
            region: Which instruments to return: a region name, a two-character ISO-2 country code, or "ALL"
                for the whole covered universe. Defaults to "US". An unrecognized value returns 400
                invalidRegion.
            to_date: Inclusive end of the returned date window (defaults to today). Format: YYYY-MM-DD.
            types: Comma-separated list of action types to include. Valid values: split, dividend, deal,
                spinoff, buyback, index_change, lockup_expiry. Omit to include every action type.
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
            An ``OrtexResponse`` whose rows carry ``actionType``, ``amount``, ``announcedDate``, ``company``,
            ``currency``, ``date``, ``description``, ``exDate``, ``exchange``, ``exchangeCountry``, ``figi``,
            ``isForward``, ``isSpecial``, ``isin``, ``mainTid``, ``mic``, ``operatingMic``, ``ortexCid``,
            ``ortexSid``, ``ortexTid``, ``payDate``, ``ratio``, ``recordDate``, ``shareClassFigi``,
            ``ticker``, ``tidCurrency``.
        """
        return self._call(
            "GET",
            "events/",
            params={
                "from_date": date_param(from_date),
                "region": region,
                "to_date": date_param(to_date),
                "types": types,
                "page": page,
                "page_size": page_size,
            },
            metered=False,
        )


class BulkDividends(Resource):
    """``/api/v11/enterprise/bulk/dividends/``."""

    def declarations(
        self,
        *,
        from_date: DateLike,
        region: str | None = None,
        to_date: DateLike | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """Dividend declarations.

        Dividend declarations as companies announce them, for every listing in the requested region, announced
        inside the window. Every row is one declaration from one source document: the same dividend usually
        arrives more than once (a US company's SEC filing, then the listing venue's file, then S&P Capital
        IQ), and each arrival is its own row, so you can see which source published it first. Join rows on the
        ORTEX ids and the ex-date to group the arrivals of one dividend.

        Built for enterprise consumers: the response is uncharged, and every row carries the full instrument
        identity block.

        ``GET /api/v11/enterprise/bulk/dividends/declarations/``. Not charged. Plans: enterprise.

        Args:
            from_date: Inclusive start of the returned date window. Format: YYYY-MM-DD.
            region: Which instruments to return: a region name, a two-character ISO-2 country code, or "ALL"
                for the whole covered universe. Defaults to "US". An unrecognized value returns 400
                invalidRegion.
            to_date: Inclusive end of the returned date window (defaults to today). Format: YYYY-MM-DD.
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
            An ``OrtexResponse`` whose rows carry ``amount``, ``announcedAt``, ``company``, ``currency``,
            ``declaredDate``, ``exDate``, ``exchange``, ``exchangeCountry``, ``figi``, ``frequency``,
            ``isin``, ``kind``, ``mainTid``, ``mic``, ``operatingMic``, ``ortexCid``, ``ortexSid``,
            ``ortexTid``, ``payDate``, ``recordDate``, ``shareClassFigi``, ``source``, ``statedChangePct``,
            ``ticker``, ``tidCurrency``.
        """
        return self._call(
            "GET",
            "declarations/",
            params={
                "from_date": date_param(from_date),
                "region": region,
                "to_date": date_param(to_date),
                "page": page,
                "page_size": page_size,
            },
            metered=False,
        )

    def forecast_vintage(
        self,
        *,
        region: str | None = None,
        date: DateLike | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """Dividend forecast vintage.

        One complete forecast vintage: every ORTEX dividend forecast, for every listing in the requested
        region, as the forecast run on or before the requested date made it. Use it to rebuild what the
        forecasts said on a past date, for research or back-testing, without the later revisions.

        An ORTEX dividend forecast is our expectation for one future dividend of one listing: when it will be
        declared, its ex-date, record date and pay date, and how much it will be. ORTEX forecasts every
        dividend-paying listing it covers and updates the forecasts every day from the listing's own payment
        history, its reported results and the market it trades in. Once the company declares the dividend, the
        row shows the declared amount, and the forecast it replaced in forecastBeforeDeclaration.

        ``GET /api/v11/enterprise/bulk/dividends/forecast_vintage/``. Not charged. Plans: enterprise.

        Args:
            region: Which instruments to return: a region name, a two-character ISO-2 country code, or "ALL"
                for the whole covered universe. Defaults to "US". An unrecognized value returns 400
                invalidRegion.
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
            An ``OrtexResponse`` whose rows carry ``amountP10``, ``amountP50``, ``amountP90``, ``baseAmount``,
            ``changePct``, ``company``, ``companyAmountP50``, ``companyCurrency``, ``currency``,
            ``dateConfidence``, ``daysLate``, ``declarationBandDays``, ``declarationDate``,
            ``declaredAmount``, ``declaredAt``, ``declaredCurrency``, ``declaredVsForecast``, ``eventKey``,
            ``exBandDays``, ``exDate``, ``exchange``, ``exchangeCountry``, ``figi``, ``forecastAsOf``,
            ``forecastBeforeDeclaration``, ``frequency``, ``fxAsOf``, ``fxIndicative``, ``fxRate``,
            ``holdingsAmount``, ``holdingsAsOf``, ``holdingsCoveragePct``, ``isin``, ``kind``, ``mainTid``,
            ``mic``, ``operatingMic``, ``optionsImplied``, ``origin``, ``ortexCid``, ``ortexSid``,
            ``ortexTid``, ``outcome``, ``outcomeProbability``, ``pCut``, ``pHold``, ``pOmit``, ``pRaise``,
            ``pSpecial``, ``paidAmountP10``, ``paidAmountP50``, ``paidAmountP90``, ``paidCurrency``,
            ``payDate``, ``period``, ``recordDate``, ``reviewed``, ``sequence``, ``shareClassFigi``,
            ``status``, ``ticker``, ``tidCurrency``.
        """
        return self._call(
            "GET",
            "forecast_vintage/",
            params={
                "region": region,
                "date": date_param(date),
                "page": page,
                "page_size": page_size,
            },
            metered=False,
        )

    def forecasts(
        self,
        *,
        from_date: DateLike,
        region: str | None = None,
        to_date: DateLike | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """Dividend forecasts.

        An ORTEX dividend forecast is our expectation for one future dividend of one listing: when it will be
        declared, its ex-date, record date and pay date, and how much it will be. ORTEX forecasts every
        dividend-paying listing it covers and updates the forecasts every day from the listing's own payment
        history, its reported results and the market it trades in. Once the company declares the dividend, the
        row shows the declared amount, and the forecast it replaced in forecastBeforeDeclaration.

        This feed returns every current forecast, for every listing in the requested region, whose expected
        ex-date falls inside the window. Every row carries the full instrument identity block so it can be
        joined onto your own security master. The response is uncharged.

        ``GET /api/v11/enterprise/bulk/dividends/forecasts/``. Not charged. Plans: enterprise.

        Args:
            from_date: Inclusive start of the returned date window. Format: YYYY-MM-DD.
            region: Which instruments to return: a region name, a two-character ISO-2 country code, or "ALL"
                for the whole covered universe. Defaults to "US". An unrecognized value returns 400
                invalidRegion.
            to_date: Inclusive end of the returned date window (defaults to today). Format: YYYY-MM-DD.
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
            An ``OrtexResponse`` whose rows carry ``amountP10``, ``amountP50``, ``amountP90``, ``baseAmount``,
            ``changePct``, ``company``, ``companyAmountP50``, ``companyCurrency``, ``currency``,
            ``dateConfidence``, ``daysLate``, ``declarationBandDays``, ``declarationDate``,
            ``declaredAmount``, ``declaredAt``, ``declaredCurrency``, ``declaredVsForecast``, ``eventKey``,
            ``exBandDays``, ``exDate``, ``exchange``, ``exchangeCountry``, ``figi``, ``forecastAsOf``,
            ``forecastBeforeDeclaration``, ``frequency``, ``fxAsOf``, ``fxIndicative``, ``fxRate``,
            ``holdingsAmount``, ``holdingsAsOf``, ``holdingsCoveragePct``, ``isin``, ``kind``, ``mainTid``,
            ``mic``, ``operatingMic``, ``optionsImplied``, ``ortexCid``, ``ortexSid``, ``ortexTid``,
            ``outcome``, ``outcomeProbability``, ``pCut``, ``pHold``, ``pOmit``, ``pRaise``, ``pSpecial``,
            ``paidAmountP10``, ``paidAmountP50``, ``paidAmountP90``, ``paidCurrency``, ``payDate``,
            ``period``, ``recordDate``, ``reviewed``, ``sequence``, ``shareClassFigi``, ``status``,
            ``ticker``, ``tidCurrency``.
        """
        return self._call(
            "GET",
            "forecasts/",
            params={
                "from_date": date_param(from_date),
                "region": region,
                "to_date": date_param(to_date),
                "page": page,
                "page_size": page_size,
            },
            metered=False,
        )

    def history(
        self,
        *,
        from_date: DateLike,
        region: str | None = None,
        to_date: DateLike | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """Dividends.

        Region-wide dividend events over a date window. One request returns every dividend event, for every
        listing in the requested region, whose ex-date falls inside the window - the same rows the
        single-stock dividends endpoint serves, without a per-ticker fan-out.

        Built for enterprise consumers: the response is uncharged (no credits), and every row carries the full
        instrument-identity block so it can be joined straight onto your own security master. Announced future
        dividends are included.

        ``GET /api/v11/enterprise/bulk/dividends/history/``. Not charged. Plans: enterprise.

        Args:
            from_date: Inclusive start of the returned date window. Format: YYYY-MM-DD.
            region: Which instruments to return: a region name, a two-character ISO-2 country code, or "ALL"
                for the whole covered universe. Defaults to "US". An unrecognized value returns 400
                invalidRegion.
            to_date: Inclusive end of the returned date window (defaults to today). Format: YYYY-MM-DD.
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
            An ``OrtexResponse`` whose rows carry ``amount``, ``announcedDate``, ``company``, ``currency``,
            ``declaredAt``, ``dividendType``, ``exDate``, ``exchange``, ``exchangeCountry``, ``figi``,
            ``frequency``, ``grossAmount``, ``isSpecial``, ``isin``, ``mainTid``, ``mic``, ``netAmount``,
            ``operatingMic``, ``ortexCid``, ``ortexSid``, ``ortexTid``, ``payDate``, ``recordDate``,
            ``shareClassFigi``, ``source``, ``splitAdjustedAmount``, ``ticker``, ``tidCurrency``.
        """
        return self._call(
            "GET",
            "history/",
            params={
                "from_date": date_param(from_date),
                "region": region,
                "to_date": date_param(to_date),
                "page": page,
                "page_size": page_size,
            },
            metered=False,
        )


class BulkEstimates(Resource):
    """``/api/v11/enterprise/bulk/estimates/``."""

    def analyst_actions(
        self,
        *,
        from_date: DateLike,
        region: str | None = None,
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

        ``GET /api/v11/enterprise/bulk/estimates/analyst_actions/``. Not charged. Plans: enterprise.

        Args:
            from_date: Inclusive start of the returned date window. Format: YYYY-MM-DD.
            region: Which instruments to return: a region name, a two-character ISO-2 country code, or "ALL"
                for the whole covered universe. Defaults to "US". An unrecognized value returns 400
                invalidRegion.
            to_date: Inclusive end of the returned date window (defaults to today). Format: YYYY-MM-DD.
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
            ``currency``, ``date``, ``exchange``, ``exchangeCountry``, ``figi``, ``firm``, ``isin``,
            ``mainTid``, ``mic``, ``newPriceTarget``, ``newRating``, ``newRatingBucket``, ``operatingMic``,
            ``ortexCid``, ``ortexSid``, ``ortexTid``, ``priceTargetAction``, ``priceTargetChange``,
            ``priorPriceTarget``, ``priorRating``, ``priorRatingBucket``, ``shareClassFigi``, ``ticker``,
            ``tidCurrency``, ``time``, ``updatedAt``.
        """
        return self._call(
            "GET",
            "analyst_actions/",
            params={
                "from_date": date_param(from_date),
                "region": region,
                "to_date": date_param(to_date),
                "page": page,
                "page_size": page_size,
            },
            metered=False,
        )

    def consensus(
        self,
        *,
        region: str | None = None,
        date: DateLike | None = None,
        period_type: Literal["annual", "calendar_year", "quarterly"] | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """Consensus estimates.

        Region-wide analyst consensus estimates for a single date. One request returns, for every covered
        instrument in the requested region, the consensus EPS, revenue and EBITDA for each open forecast
        period - up to four fiscal years, eight fiscal quarters and four calendar years ahead, and any period
        awaiting its results - as it stood on the snapshot date.

        Built for enterprise consumers: a single call replaces a per-ticker fan-out, the response is uncharged
        (no credits), and every row carries the full instrument-identity block so it can be joined straight
        onto your own security master.

        A response holds several rows per date, one per open forecast period - up to four fiscal years, eight
        fiscal quarters and four calendar years ahead, and any period that has ended but is not yet reported.
        Every row states its period on both the fiscal and the calendar basis, because the two disagree for
        most companies: the quarter ending 31 December 2026 is Apple's fiscal FY27 Q1 and Microsoft's fiscal
        FY27 Q2. Use the calendar columns to compare across companies and the fiscal ones to line up against a
        company's own reporting; the period end date is the unambiguous key either way.

        ``GET /api/v11/enterprise/bulk/estimates/consensus/``. Not charged. Plans: enterprise.

        Args:
            region: Which instruments to return: a region name, a two-character ISO-2 country code, or "ALL"
                for the whole covered universe. Defaults to "US". An unrecognized value returns 400
                invalidRegion.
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
            An ``OrtexResponse`` whose rows carry ``calendarQuarter``, ``calendarYear``, ``company``,
            ``currency``, ``date``, ``ebitdaConsensusHigh``, ``ebitdaConsensusLow``, ``ebitdaConsensusMean``,
            ``ebitdaConsensusMedian``, ``ebitdaNumEstimates``, ``ebitdaStandardDeviation``,
            ``epsConsensusHigh``, ``epsConsensusLow``, ``epsConsensusMean``, ``epsConsensusMedian``,
            ``epsNumEstimates``, ``epsStandardDeviation``, ``estimateAsOf``, ``exchange``,
            ``exchangeCountry``, ``figi``, ``fiscalQuarter``, ``fiscalYear``, ``isin``, ``mainTid``, ``mic``,
            ``operatingMic``, ``ortexCid``, ``ortexSid``, ``ortexTid``, ``periodEndDate``, ``periodType``,
            ``revenueConsensusHigh``, ``revenueConsensusLow``, ``revenueConsensusMean``,
            ``revenueConsensusMedian``, ``revenueNumEstimates``, ``revenueStandardDeviation``,
            ``shareClassFigi``, ``ticker``, ``tidCurrency``.
        """
        return self._call(
            "GET",
            "consensus/",
            params={
                "region": region,
                "date": date_param(date),
                "period_type": period_type,
                "page": page,
                "page_size": page_size,
            },
            metered=False,
        )

    def reported_results(
        self,
        *,
        region: str | None = None,
        date: DateLike | None = None,
        period_type: Literal["annual", "calendar_year", "quarterly"] | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """Reported results.

        Reported results for a whole region on one report date. One request returns, for every covered
        instrument in the region, each fiscal period whose results were published on the date, with its
        reported EPS, revenue and EBITDA and the time of publication.

        The figures are on the same basis as the Consensus Estimates endpoints (EPS normalized, not GAAP, and
        adjusted for later share splits). Built for enterprise consumers: a single call replaces a per-ticker
        fan-out, the response is uncharged, and every row carries the full instrument-identity block.

        ``GET /api/v11/enterprise/bulk/estimates/reported_results/``. Not charged. Plans: enterprise.

        Args:
            region: Which instruments to return: a region name, a two-character ISO-2 country code, or "ALL"
                for the whole covered universe. Defaults to "US". An unrecognized value returns 400
                invalidRegion.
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
            An ``OrtexResponse`` whose rows carry ``calendarQuarter``, ``calendarYear``, ``company``,
            ``currency``, ``date``, ``ebitdaActual``, ``epsActual``, ``exchange``, ``exchangeCountry``,
            ``figi``, ``fiscalQuarter``, ``fiscalYear``, ``isin``, ``mainTid``, ``mic``, ``operatingMic``,
            ``ortexCid``, ``ortexSid``, ``ortexTid``, ``periodEndDate``, ``periodType``, ``reportedAt``,
            ``revenueActual``, ``shareClassFigi``, ``ticker``, ``tidCurrency``.
        """
        return self._call(
            "GET",
            "reported_results/",
            params={
                "region": region,
                "date": date_param(date),
                "period_type": period_type,
                "page": page,
                "page_size": page_size,
            },
            metered=False,
        )


class BulkEtf(Resource):
    """``/api/v11/enterprise/bulk/etf/``."""

    def daily(
        self,
        *,
        region: str | None = None,
        date: DateLike | None = None,
        since: DateTimeLike | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """ETF daily figures.

        Every covered fund's net asset value, shares outstanding, net assets and daily flow for one date,
        sourced from the issuer or the listing exchange rather than a vendor feed. One request returns the
        whole region for the day.

        Built for the quant desk loading a daily table: a single call replaces a per-fund fan-out, the
        response is uncharged (no credits), every row carries the fund identity block, and the since parameter
        turns the endpoint into an incremental feed.

        Provenance is a column, not a footnote. Each figure says whether the issuer reported it, ORTEX derived
        it, or a vendor backfill supplied it, because a share count derived from rounded assets is a different
        quality of number from one the issuer published, and your aggregation may want to weight them
        differently.

        ``GET /api/v11/enterprise/bulk/etf/daily/``. Not charged. Plans: enterprise.

        Args:
            region: Which instruments to return: a region name, a two-character ISO-2 country code, or "ALL"
                for the whole covered universe. Defaults to "US". An unrecognized value returns 400
                invalidRegion.
            date: The single date to return data for (defaults to the latest available). Format: YYYY-MM-DD.
            since: Return only rows whose own timestamp is **after** this instant, for incremental pulls:
                `updatedAt` on snapshot endpoints, `publishedAt` on content feeds. ISO 8601; a value with no
                timezone offset is read as UTC. Feed back the largest such timestamp you have already stored.
                On a snapshot endpoint, when `since` is supplied and `date` is not, the response spans every
                date rather than the default day, so a restated figure for an earlier date reaches you. A
                value that is not a timestamp returns 400 invalidSince.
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
            An ``OrtexResponse`` whose rows carry ``assetsOrigin``, ``country``, ``currency``, ``dataSource``,
            ``date``, ``exchange``, ``flow``, ``isin``, ``nav``, ``navOrigin``, ``netAssets``,
            ``ortexFundId``, ``sharesOrigin``, ``sharesOutstanding``, ``ticker``, ``updatedAt``.
        """
        return self._call(
            "GET",
            "daily/",
            params={
                "region": region,
                "date": date_param(date),
                "since": datetime_param(since),
                "page": page,
                "page_size": page_size,
            },
            metered=False,
        )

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

        Built for dashboards and macro work: one call returns a whole window rather than one day, the response
        is uncharged (no credits), and every figure is in USD so groups and regions compare directly.

        A fund's daily flow is its NAV times the change in its shares outstanding, converted to USD on the
        day. Flows are summed per category over the share classes that carry the label; share-class assets are
        counted once, never alongside their parent fund. A day is written the morning after, and
        late-reporting funds keep landing for a day or two, so the most recent dates can still be filling in.

        ``GET /api/v11/enterprise/bulk/etf/flows/``. Not charged. Plans: enterprise.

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
            metered=False,
        )

    def holdings(
        self,
        *,
        region: str | None = None,
        date: DateLike | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """ETF holdings, region.

        Every exchange-traded fund's holdings in a region on a date: for each fund listed in the region, every
        line of its holdings file on the date, with the fund's identity on each row.

        Uncharged. ``date`` defaults to today, which serves each fund's latest file.

        ``GET /api/v11/enterprise/bulk/etf/holdings/``. Not charged. Plans: enterprise.

        Args:
            region: Which instruments to return: a region name, a two-character ISO-2 country code, or "ALL"
                for the whole covered universe. Defaults to "US". An unrecognized value returns 400
                invalidRegion.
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
            An ``OrtexResponse`` whose rows carry ``asOfDate``, ``assetClass``, ``compositeFigi``,
            ``country``, ``currency``, ``dataSource``, ``exchange``, ``fetchedAt``, ``figi``,
            ``holdingCompositeFigi``, ``holdingExchange``, ``holdingFigi``, ``holdingIsin``, ``holdingMic``,
            ``holdingName``, ``holdingShareClassFigi``, ``holdingTicker``, ``isin``, ``marketValue``,
            ``ortexCid``, ``ortexFundId``, ``ortexSid``, ``ortexTid``, ``sector``, ``shareClassFigi``,
            ``shares``, ``ticker``, ``weight``.
        """
        return self._call(
            "GET",
            "holdings/",
            params={
                "region": region,
                "date": date_param(date),
                "page": page,
                "page_size": page_size,
            },
            metered=False,
        )

    def implied_demand(
        self,
        *,
        region: str | None = None,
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

        Region-wide for one date: every stock with ETF flows on the date whose most liquid listing trades in
        the requested region, with the full instrument-identity block on every row. Uncharged.

        ``GET /api/v11/enterprise/bulk/etf/implied_demand/``. Not charged. Plans: enterprise.

        Args:
            region: Which instruments to return: a region name, a two-character ISO-2 country code, or "ALL"
                for the whole covered universe. Defaults to "US". An unrecognized value returns 400
                invalidRegion.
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
            An ``OrtexResponse`` whose rows carry ``advShares``, ``avgHoldingsAgeDays``, ``company``,
            ``date``, ``exchange``, ``exchangeCountry``, ``figi``, ``fundCount``, ``impliedBuyUsd``,
            ``impliedNetShares``, ``impliedNetUsd``, ``impliedSellUsd``, ``isin``, ``mainTid``,
            ``maxHoldingsAgeDays``, ``mic``, ``operatingMic``, ``ortexCid``, ``ortexSid``, ``ortexTid``,
            ``pctAdv``, ``pctSharesOutstanding``, ``priceUsd``, ``shareBasedFundCount``, ``shareClassFigi``,
            ``sharesOutstanding``, ``staleFundCount``, ``ticker``, ``tidCurrency``.
        """
        return self._call(
            "GET",
            "implied_demand/",
            params={
                "region": region,
                "date": date_param(date),
                "page": page,
                "page_size": page_size,
            },
            metered=False,
        )


class BulkEvents(Resource):
    """``/api/v11/enterprise/bulk/events/``."""

    def earnings(
        self,
        *,
        from_date: DateLike,
        region: str | None = None,
        to_date: DateLike | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """Earnings Calendar.

        Upcoming and recent earnings announcements for a region's listings, with the announcement time where
        the company has published one. Each row carries the full enterprise identity block of the listing it
        is reported against.

        ``GET /api/v11/enterprise/bulk/events/earnings/``. Not charged. Plans: enterprise.

        Args:
            from_date: Inclusive start of the returned date window. Format: YYYY-MM-DD.
            region: Which instruments to return: a region name, a two-character ISO-2 country code, or "ALL"
                for the whole covered universe. Defaults to "US". An unrecognized value returns 400
                invalidRegion.
            to_date: Inclusive end of the returned date window (defaults to today). Format: YYYY-MM-DD.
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
            ``estimatedDate``, ``eventTypeName``, ``exchange``, ``exchangeCountry``, ``figi``, ``isin``,
            ``mainTid``, ``mic``, ``operatingMic``, ``ortexCid``, ``ortexSid``, ``ortexTid``,
            ``shareClassFigi``, ``ticker``, ``tidCurrency``, ``title``.
        """
        return self._call(
            "GET",
            "earnings/",
            params={
                "from_date": date_param(from_date),
                "region": region,
                "to_date": date_param(to_date),
                "page": page,
                "page_size": page_size,
            },
            metered=False,
        )

    def government_trades(
        self,
        *,
        from_date: DateLike,
        region: str | None = None,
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

        ``GET /api/v11/enterprise/bulk/events/government_trades/``. Not charged. Plans: enterprise.

        Args:
            from_date: Inclusive start of the returned date window. Format: YYYY-MM-DD.
            region: Which instruments to return: a region name, a two-character ISO-2 country code, or "ALL"
                for the whole covered universe. Defaults to "US". An unrecognized value returns 400
                invalidRegion.
            to_date: Inclusive end of the returned date window (defaults to today). Format: YYYY-MM-DD.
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
            ``exchange``, ``exchangeCountry``, ``figi``, ``filerName``, ``filerPhoto``, ``filerWebsite``,
            ``isin``, ``mainTid``, ``mic``, ``operatingMic``, ``ortexCid``, ``ortexSid``, ``ortexTid``,
            ``party``, ``publishedAt``, ``reportDate``, ``shareClassFigi``, ``ticker``, ``tidCurrency``,
            ``transactionDate``, ``transactionType``, ``usdValue``.
        """
        return self._call(
            "GET",
            "government_trades/",
            params={
                "from_date": date_param(from_date),
                "region": region,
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
            metered=False,
        )


class BulkIndexRebalance(Resource):
    """``/api/v11/enterprise/bulk/index_rebalance/``."""

    def detail(
        self,
        *,
        indices: str,
        date: DateLike | None = None,
        vintage: Literal["first", "latest"] | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """Forecasts.

        ORTEX's forecast of the constituent changes in upcoming index reviews and corporate actions: one row
        per security per review, for the indices you name, as of a forecast date.

        For each review of each requested index (reviews announced up to 30 days before date onward), the
        latest forecast on or before date is returned.

        A live forecast is frozen at the European open of its date. A change ORTEX makes to it later is a
        correction: served by default with its revision and correctedAt, while vintage=first returns every
        forecast as first published. A forecast that says a review has no change, or that the model withdrew
        an event, ends what is served for that review or event from its date: a date on such a forecast
        answers an empty result with emptyReason noChangeForecast, while noDataAvailableForInstrument means
        the date is before the index's forecast history.

        ``GET /api/v11/enterprise/bulk/index_rebalance/detail/``. Not charged. Plans: enterprise.

        Args:
            indices: Comma-separated index identifiers, e.g. US500, matched case-insensitively. Use the index
                values the index_list endpoint returns; for an index with no identifier yet, its indexName. An
                index ORTEX does not forecast is rejected with 404 indexNotFound.
            date: Returns the most recent snapshot on or before this date (format `yyyy-mm-dd`; defaults to
                the latest available). On a stock path, a ticker resolves to the listing that held it on this
                date, so a renamed or reused ticker names the company it named then.
            vintage: Which revision of each forecast to return. latest (the default): the current one,
                corrections included. first: each forecast as ORTEX first published it, before any correction.
                A live forecast is frozen at the European open of its date (08:00 London); a later change is a
                correction, served with revision 1 or more and its correctedAt. For a point-in-time backtest
                use first and keep rows whose calculatedAt is before the open. Any other value is rejected
                with 400 invalidVintage.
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
            An ``OrtexResponse`` whose rows carry ``action``, ``announcementDate``, ``asOfDate``,
            ``bandHitRate``, ``bandN``, ``calculatedAt``, ``calibrationVersion``, ``company``,
            ``convictionLevel``, ``convictionProbability``, ``correctedAt``, ``crossingProbability``,
            ``effectiveDate``, ``event``, ``finalAnnouncement``, ``impactAdv``, ``impactShares``,
            ``impactUsd``, ``index``, ``indexName``, ``isin``, ``marketCapUsd``, ``moveToLinePct``,
            ``offcycleEventKey``, ``ortexCid``, ``ortexSid``, ``ortexTid``, ``preliminaryAnnouncementW1``,
            ``preliminaryAnnouncementW2``, ``rank``, ``rankCutoff``, ``rankDate``, ``reason``, ``replayed``,
            ``revision``, ``ruleVersion``, ``ticker``, ``tradeDate``.
        """
        return self._call(
            "GET",
            "detail/",
            params={
                "indices": indices,
                "date": date_param(date),
                "vintage": vintage,
                "page": page,
                "page_size": page_size,
            },
            metered=False,
        )

    def digest(
        self,
        *,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """Weekly digest.

        The ORTEX weekly Index Rebalance digest: one article a week on the index reviews ahead, the largest
        expected flows, the names still in play, what changed over the week, and the changes announced in the
        week before. Written for a professional reader from ORTEX's own rebalance forecasts, the same figures
        the Index Rebalance overview and detail endpoints return.

        Issues are returned newest first. An issue appears once ORTEX has approved it, normally on the Monday
        of its week.

        ``GET /api/v11/enterprise/bulk/index_rebalance/digest/``. Not charged. Plans: enterprise.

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
            An ``OrtexResponse`` whose rows carry ``body``, ``forecastDate``, ``headline``, ``publishedAt``,
            ``summary``, ``weekStartDate``.
        """
        return self._call(
            "GET",
            "digest/",
            params={
                "page": page,
                "page_size": page_size,
            },
            metered=False,
        )

    def overview(
        self,
        *,
        from_date: DateLike,
        to_date: DateLike | None = None,
        indices: str | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """Overview.

        The upcoming index review events ORTEX forecasts: one row per index per scheduled review or off-cycle
        (corporate-action) event, with its calendar, the ETF assets tracking the index, and the index's
        classification.

        Every review and event the detail endpoint serves a forecast for today, still ahead of its effective
        date, is returned. This is a view of what is coming, regenerated as reviews pass, not a history.

        ``GET /api/v11/enterprise/bulk/index_rebalance/overview/``. Not charged. Plans: enterprise.

        Args:
            from_date: Inclusive earliest trade date. Format: YYYY-MM-DD. Events whose trade date is not yet
                scheduled are always included.
            to_date: Inclusive latest trade date. Format: YYYY-MM-DD. Defaults to three months after
                from_date.
            indices: Comma-separated index identifiers, e.g. US500, matched case-insensitively. Use the index
                values the index_list endpoint returns; for an index with no identifier yet, its indexName.
                Omit it for every forecast index. An index ORTEX does not forecast is rejected with 400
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
            An ``OrtexResponse`` whose rows carry ``announcementDate``, ``availableAsOfDates``, ``comments``,
            ``country``, ``effectiveDate``, ``etfAum``, ``etfCount``, ``flagship``, ``index``,
            ``indexFamily``, ``indexName``, ``indexProvider``, ``market``, ``rankDate``, ``region``,
            ``sector``, ``size``, ``status``, ``strategy``, ``style``, ``theme``, ``tradeDate``.
        """
        return self._call(
            "GET",
            "overview/",
            params={
                "from_date": date_param(from_date),
                "to_date": date_param(to_date),
                "indices": indices,
                "page": page,
                "page_size": page_size,
            },
            metered=False,
        )


class BulkIndices(Resource):
    """``/api/v11/enterprise/bulk/indices/``."""

    def changes(
        self,
        *,
        index: str | None = None,
        from_date: DateLike | None = None,
        to_date: DateLike | None = None,
        since: DateTimeLike | None = None,
        action: Literal["add", "delete", "initial"] | None = None,
        date_basis: Literal["announced", "effective"] | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """Index membership changes.

        The announced additions to and deletions from an index, with their effective and announcement dates,
        the review they belong to and the reason. Omit index for every index your key is entitled to.

        Poll it incrementally with since: feed back the largest updatedAt you have stored. A since pull also
        returns changes withdrawn from the history, with withdrawn true, so you can delete them.

        ``GET /api/v11/enterprise/bulk/indices/changes/``. Not charged. Plans: enterprise.

        Args:
            index: The ORTEX index identifier, e.g. `UK100` or `UK250`. Matching ignores case. Only indices
                listed by GET /api/v11/enterprise/reference/indices/membership_coverage/ have a membership
                history; any other identifier returns 404 indexNotFound. An index your key is not entitled to
                returns 403 addOnRequired. Omit it for every index your key is entitled to; the others are
                left out rather than refused.
            from_date: Inclusive earliest date (the effective date, or the announcement date with
                date_basis=announced). Format: YYYY-MM-DD. Omit it to start at the beginning of the history.
            to_date: Inclusive latest date (the effective date, or the announcement date with
                date_basis=announced) (defaults to today). Format: YYYY-MM-DD.
            since: Return only rows whose own timestamp is **after** this instant, for incremental pulls:
                `updatedAt` on snapshot endpoints, `publishedAt` on content feeds. ISO 8601; a value with no
                timezone offset is read as UTC. Feed back the largest such timestamp you have already stored.
                On a snapshot endpoint, when `since` is supplied and `date` is not, the response spans every
                date rather than the default day, so a restated figure for an earlier date reaches you. A
                value that is not a timestamp returns 400 invalidSince.
            action: Only changes of this kind: add (joined the index), delete (left it) or initial (a member
                on the first date of the history, which is not an announced change). Omit it for all three.
                Any other value returns 400 invalidSelection.
            date_basis: Which date from_date and to_date filter on: effective (default), the first trading day
                the change applies, or announced, the day it was announced. A change with no known
                announcement date falls outside every announced window. Any other value returns 400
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
            An ``OrtexResponse`` whose rows carry ``action``, ``announcedDate``, ``announcedDatePrecision``,
            ``confidence``, ``effectiveDate``, ``index``, ``isin``, ``linkConfidence``, ``linkStatus``,
            ``memberKey``, ``nameAtEvent``, ``ortexCid``, ``ortexSid``, ``ortexTid``, ``reason``, ``review``,
            ``sedol``, ``sourceTypes``, ``tickerAtEvent``, ``updatedAt``, ``withdrawn``.
        """
        return self._call(
            "GET",
            "changes/",
            params={
                "index": index,
                "from_date": date_param(from_date),
                "to_date": date_param(to_date),
                "since": datetime_param(since),
                "action": action,
                "date_basis": date_basis,
                "page": page,
                "page_size": page_size,
            },
            metered=False,
        )

    def membership(
        self,
        *,
        index: str,
        date: DateLike | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """Index membership on a date.

        The members of an index on a date, from the provider's announced changes rather than from a tracking
        fund's holdings: daily-precise, and reaching back to the index's launch (the FTSE 100 from 1984, the
        FTSE 250 from 1992).

        A date before the history starts returns an empty page with emptyReason
        requestedRangeOutsideAvailableData, never today's members.

        ``GET /api/v11/enterprise/bulk/indices/membership/``. Not charged. Plans: enterprise.

        Args:
            index: The ORTEX index identifier, e.g. `UK100` or `UK250`. Matching ignores case. Only indices
                listed by GET /api/v11/enterprise/reference/indices/membership_coverage/ have a membership
                history; any other identifier returns 404 indexNotFound. An index your key is not entitled to
                returns 403 addOnRequired.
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
            An ``OrtexResponse`` whose rows carry ``date``, ``index``, ``isin``, ``linkConfidence``,
            ``linkStatus``, ``memberKey``, ``memberSince``, ``name``, ``ortexCid``, ``ortexSid``,
            ``ortexTid``, ``sedol``, ``ticker``.
        """
        return self._call(
            "GET",
            "membership/",
            params={
                "index": index,
                "date": date_param(date),
                "page": page,
                "page_size": page_size,
            },
            metered=False,
        )

    def spells(
        self,
        *,
        index: str,
        from_date: DateLike | None = None,
        to_date: DateLike | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """Index membership periods.

        Every period a member spent in an index, one row per stint: a company that left and rejoined has two.
        Narrow it to the periods overlapping a window with from_date and to_date.

        ``GET /api/v11/enterprise/bulk/indices/spells/``. Not charged. Plans: enterprise.

        Args:
            index: The ORTEX index identifier, e.g. `UK100` or `UK250`. Matching ignores case. Only indices
                listed by GET /api/v11/enterprise/reference/indices/membership_coverage/ have a membership
                history; any other identifier returns 404 indexNotFound. An index your key is not entitled to
                returns 403 addOnRequired.
            from_date: Inclusive earliest date a membership period must overlap. Format: YYYY-MM-DD. Omit it
                to start at the beginning of the history.
            to_date: Inclusive latest date a membership period must overlap (defaults to today). Format:
                YYYY-MM-DD.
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
            An ``OrtexResponse`` whose rows carry ``endDate``, ``endReason``, ``index``, ``isin``,
            ``linkConfidence``, ``linkStatus``, ``memberKey``, ``name``, ``ortexCid``, ``ortexSid``,
            ``ortexTid``, ``sedol``, ``startDate``, ``startReason``.
        """
        return self._call(
            "GET",
            "spells/",
            params={
                "index": index,
                "from_date": date_param(from_date),
                "to_date": date_param(to_date),
                "page": page,
                "page_size": page_size,
            },
            metered=False,
        )


class BulkInsiders(Resource):
    """``/api/v11/enterprise/bulk/insiders/``."""

    def form144(
        self,
        *,
        from_date: DateLike,
        region: str | None = None,
        to_date: DateLike | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """Form 144 proposed sales.

        SEC Form 144 notices of proposed sales on issuers listed in a region, over a filed-date window, newest
        filing first.

        The response is uncharged, and every row carries the full identity block of the issuer's listing, so
        it can be joined straight onto your own security master.

        ``GET /api/v11/enterprise/bulk/insiders/form144/``. Not charged. Plans: enterprise.

        Args:
            from_date: Inclusive start of the returned date window. Format: YYYY-MM-DD.
            region: Which instruments to return: a region name, a two-character ISO-2 country code, or "ALL"
                for the whole covered universe. Defaults to "US". An unrecognized value returns 400
                invalidRegion.
            to_date: Inclusive end of the returned date window (defaults to today). Format: YYYY-MM-DD.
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
            ``brokerName``, ``company``, ``exchange``, ``exchangeCountry``, ``figi``, ``filedDate``,
            ``formType``, ``isin``, ``mainTid``, ``mic``, ``operatingMic``, ``ortexCid``, ``ortexSid``,
            ``ortexTid``, ``pctOfSharesOutstanding``, ``proceedsPast3Months``, ``relationship``,
            ``saleExchange``, ``secUrl``, ``securityClass``, ``sellerName``, ``shareClassFigi``,
            ``sharesOutstanding``, ``sharesSoldPast3Months``, ``sharesToSell``, ``ticker``, ``tidCurrency``.
        """
        return self._call(
            "GET",
            "form144/",
            params={
                "from_date": date_param(from_date),
                "region": region,
                "to_date": date_param(to_date),
                "page": page,
                "page_size": page_size,
            },
            metered=False,
        )

    def global_transactions(
        self,
        *,
        from_date: DateLike,
        region: str | None = None,
        to_date: DateLike | None = None,
        transaction_type: str | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """Global insider transactions.

        Insider transactions from official registers and exchanges in 35+ markets outside the United States
        and Canada, on the listings of a region over a date window - the same rows as the global insider
        transactions feed, with the enterprise identity block on every row.

        Built for enterprise consumers: the response is uncharged (no credits). The US Form 3/4/5 stream is
        the insider transactions feed.

        ``GET /api/v11/enterprise/bulk/insiders/global_transactions/``. Not charged. Plans: enterprise.

        Args:
            from_date: Inclusive start of the returned date window. Format: YYYY-MM-DD.
            region: Which instruments to return: a region name, a two-character ISO-2 country code, or "ALL"
                for the whole covered universe. Defaults to "US". An unrecognized value returns 400
                invalidRegion.
            to_date: Inclusive end of the returned date window (defaults to today). Format: YYYY-MM-DD.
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
            ``currency``, ``date``, ``evidence``, ``exchange``, ``exchangeCountry``, ``figi``,
            ``granularity``, ``insiderName``, ``insiderRole``, ``instrumentType``, ``isAmendment``, ``isin``,
            ``issuerLei``, ``mainTid``, ``mic``, ``natureCode``, ``natureDescription``, ``operatingMic``,
            ``ortexCid``, ``ortexSid``, ``ortexTid``, ``publishedAt``, ``shareClassFigi``, ``significance``,
            ``sourceCode``, ``ticker``, ``tidCurrency``, ``totalValue``, ``transactionDate``,
            ``transactionType``, ``unitPrice``, ``venue``, ``volume``.
        """
        return self._call(
            "GET",
            "global_transactions/",
            params={
                "from_date": date_param(from_date),
                "region": region,
                "to_date": date_param(to_date),
                "transaction_type": transaction_type,
                "page": page,
                "page_size": page_size,
            },
            metered=False,
        )

    def holdings(
        self,
        *,
        region: str | None = None,
        date: DateLike | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """Insider holdings.

        Insider positions - what a director, officer or major holder holds in an issuer - on the listings of a
        region on one date, from the same official venues as the global insider transactions feed: each
        insider's latest stated position per issuer on or before date.

        Built for enterprise consumers: the response is uncharged (no credits), and every row carries the
        enterprise identity block of the issuer's listing.

        ``GET /api/v11/enterprise/bulk/insiders/holdings/``. Not charged. Plans: enterprise.

        Args:
            region: Which instruments to return: a region name or a two-character ISO-2 country code. Defaults
                to "US". Unlike the other enterprise endpoints, "ALL" is not available here: it returns 400
                invalidRegion, as does an unrecognized value.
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
            An ``OrtexResponse`` whose rows carry ``asOfDate``, ``basis``, ``closelyAssociated``, ``company``,
            ``country``, ``exchange``, ``exchangeCountry``, ``figi``, ``insiderName``, ``insiderRole``,
            ``instrumentType``, ``isin``, ``mainTid``, ``mic``, ``operatingMic``, ``ortexCid``, ``ortexSid``,
            ``ortexTid``, ``percentHeld``, ``publishedAt``, ``shareClassFigi``, ``sharesBefore``,
            ``sharesHeld``, ``sharesPledged``, ``sourceCode``, ``ticker``, ``tidCurrency``.
        """
        return self._call(
            "GET",
            "holdings/",
            params={
                "region": region,
                "date": date_param(date),
                "page": page,
                "page_size": page_size,
            },
            metered=False,
        )

    def insider_history(
        self,
        *,
        insider_cik: str | None = None,
        insider_name: str | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """Insider history.

        The full US transaction history of one insider, newest first, across every company they are an insider
        of - the same rows as the retail insider history.

        Address the insider by their SEC CIK (exact - as returned by the insider transactions feed) or by
        name, in which case the most active matching insider is selected. EDGAR names read SURNAME FIRSTNAME
        (e.g. HUANG JEN HSUN). The response is uncharged (no credits).

        ``GET /api/v11/enterprise/bulk/insiders/insider_history/``. Not charged. Plans: enterprise.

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
            metered=False,
        )

    def transactions(
        self,
        *,
        from_date: DateLike,
        region: str | None = None,
        to_date: DateLike | None = None,
        transaction_code: str | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """Insider transactions.

        Region-wide US insider transactions from SEC Form 3, 4 and 5 filings over a filed-date window - the
        same transaction lines as the insider transactions feed, restricted to issuers listed in the requested
        region.

        Built for enterprise consumers: the response is uncharged (no credits), and every row carries the full
        instrument-identity block of the issuer's listing, so it can be joined straight onto your own security
        master.

        ``GET /api/v11/enterprise/bulk/insiders/transactions/``. Not charged. Plans: enterprise.

        Args:
            from_date: Inclusive start of the returned date window. Format: YYYY-MM-DD.
            region: Which instruments to return: a region name, a two-character ISO-2 country code, or "ALL"
                for the whole covered universe. Defaults to "US". An unrecognized value returns 400
                invalidRegion.
            to_date: Inclusive end of the returned date window (defaults to today). Format: YYYY-MM-DD.
            transaction_code: SEC transaction code. P = open-market purchase, S = open-market sale, A =
                grant/award, M = option exercise, F = tax withholding, G = gift.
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
            ``exchange``, ``exchangeCountry``, ``figi``, ``filedDate``, ``formType``, ``insiderCik``,
            ``insiderName``, ``is10b51Plan``, ``isDerivative``, ``isDirector``, ``isOfficer``,
            ``isTenPercentOwner``, ``isin``, ``mainTid``, ``mic``, ``officerTitle``, ``operatingMic``,
            ``ortexCid``, ``ortexSid``, ``ortexTid``, ``pricePerShare``, ``secUrl``, ``securityTitle``,
            ``shareClassFigi``, ``shares``, ``sharesOwnedAfter``, ``significance``, ``ticker``,
            ``tidCurrency``, ``transactionCode``, ``transactionDate``, ``value``.
        """
        return self._call(
            "GET",
            "transactions/",
            params={
                "from_date": date_param(from_date),
                "region": region,
                "to_date": date_param(to_date),
                "transaction_code": transaction_code,
                "page": page,
                "page_size": page_size,
            },
            metered=False,
        )


class BulkMarketIntelligence(Resource):
    """``/api/v11/enterprise/bulk/market_intelligence/``."""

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

        ``GET /api/v11/enterprise/bulk/market_intelligence/content/``. Not charged. Plans: enterprise.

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

    def stock_reports(
        self,
        *,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """Stock Reports.

        Weekly per-company Stock Reports - long-form analytical write-ups generated from ORTEX data, delivered
        as Markdown. Returns the published feed, newest first. One company's report is
        /api/v11/enterprise/stock/{namespace}/{identifier}/market_intelligence/stock_reports/.

        Enterprise keys receive the full article body. There is no premium gate and no truncation on this
        surface.

        ``GET /api/v11/enterprise/bulk/market_intelligence/stock_reports/``. Not charged. Plans: enterprise.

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
            An ``OrtexResponse`` whose rows carry ``body``, ``companyName``, ``exchange``, ``headline``,
            ``id``, ``identifiers``, ``ortexCid``, ``provenance``, ``publishedAt``, ``summary``, ``ticker``,
            ``version``.
        """
        return self._call(
            "GET",
            "stock_reports/",
            params={
                "page": page,
                "page_size": page_size,
            },
            metered=False,
        )


class BulkOptions(Resource):
    """``/api/v11/enterprise/bulk/options/``."""

    def flow(
        self,
        *,
        region: str | None = None,
        date: DateLike | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """Options Flow.

        Every options flow print in a region on one session date: one request returns each sweep, block and
        large print across all US-listed underlyings, with the quote it traded against and whether the buyer
        or the seller initiated it.

        Built for enterprise consumers: the response is uncharged (no credits), and every row carries the full
        instrument-identity block of the underlying so it can be joined straight onto your own security
        master.

        ``GET /api/v11/enterprise/bulk/options/flow/``. Not charged. Plans: enterprise.

        Args:
            region: Which instruments to return: a region name, a two-character ISO-2 country code, or "ALL"
                for the whole covered universe. Defaults to "US". An unrecognized value returns 400
                invalidRegion.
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
            An ``OrtexResponse`` whose rows carry ``aggressor``, ``askAtExecution``, ``averagePrice``,
            ``bidAtExecution``, ``breakEven``, ``company``, ``contract``, ``daysToExpiry``, ``exchange``,
            ``exchangeCountry``, ``executionSide``, ``expiry``, ``figi``, ``fillPosition``, ``isin``,
            ``mainTid``, ``mic``, ``operatingMic``, ``optionType``, ``ortexBetDirection``, ``ortexCid``,
            ``ortexSid``, ``ortexTid``, ``premiumUsd``, ``printType``, ``sentiment``, ``shareClassFigi``,
            ``sizeContracts``, ``spreadAtExecution``, ``strike``, ``ticker``, ``tidCurrency``, ``timestamp``,
            ``tradeDate``, ``underlyingPrice``.
        """
        return self._call(
            "GET",
            "flow/",
            params={
                "region": region,
                "date": date_param(date),
                "page": page,
                "page_size": page_size,
            },
            metered=False,
        )

    def flow_open_interest(
        self,
        *,
        region: str | None = None,
        date: DateLike | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """Options Flow Open Interest.

        Open interest and volume for every option contract that had an options flow print in a region on one
        session date: one row per contract, by strike, expiry and call or put.

        It is the companion of the region options flow endpoint. Each row's ``contract`` is the same symbol
        the flow prints carry, so a print joins to its contract's open interest on that field, for example to
        show a print's size, or the contract's volume, against open interest.

        Built for enterprise consumers: the response is uncharged (no credits), and every row carries the full
        instrument-identity block of the underlying so it can be joined straight onto your own security
        master.

        ``GET /api/v11/enterprise/bulk/options/flow_open_interest/``. Not charged. Plans: enterprise.

        Args:
            region: Which instruments to return: a region name, a two-character ISO-2 country code, or "ALL"
                for the whole covered universe. Defaults to "US". An unrecognized value returns 400
                invalidRegion.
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
            An ``OrtexResponse`` whose rows carry ``company``, ``contract``, ``exchange``,
            ``exchangeCountry``, ``expiry``, ``figi``, ``isin``, ``mainTid``, ``mic``, ``openInterest``,
            ``operatingMic``, ``optionType``, ``ortexCid``, ``ortexSid``, ``ortexTid``, ``shareClassFigi``,
            ``strike``, ``ticker``, ``tidCurrency``, ``tradeDate``, ``volume``.
        """
        return self._call(
            "GET",
            "flow_open_interest/",
            params={
                "region": region,
                "date": date_param(date),
                "page": page,
                "page_size": page_size,
            },
            metered=False,
        )

    def flow_summary(
        self,
        *,
        region: str | None = None,
        date: DateLike | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """Options Flow Summary.

        The options flow of every US-listed underlying on one session, one row each: print counts by type,
        premium, the buyer, seller and sentiment shares of premium, and the ORTEX directional flow score.

        Built for enterprise consumers: the response is uncharged (no credits), and every row carries the full
        instrument-identity block so it can be joined straight onto your own security master.

        ``GET /api/v11/enterprise/bulk/options/flow_summary/``. Not charged. Plans: enterprise.

        Args:
            region: Which instruments to return: a region name, a two-character ISO-2 country code, or "ALL"
                for the whole covered universe. Defaults to "US". An unrecognized value returns 400
                invalidRegion.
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
            An ``OrtexResponse`` whose rows carry ``bearishPremiumPct``, ``blocks``, ``bullishPremiumPct``,
            ``buyerPremiumPct``, ``company``, ``exchange``, ``exchangeCountry``, ``figi``, ``isin``,
            ``large``, ``mainTid``, ``mic``, ``midPremiumPct``, ``operatingMic``, ``ortexBullishPremiumPct``,
            ``ortexBullishPrintsPct``, ``ortexCid``, ``ortexFlowScore``, ``ortexSid``, ``ortexTid``,
            ``premiumUsd``, ``prints``, ``sellerPremiumPct``, ``shareClassFigi``, ``sweeps``, ``ticker``,
            ``tidCurrency``, ``tradeDate``, ``unusualSweeps``.
        """
        return self._call(
            "GET",
            "flow_summary/",
            params={
                "region": region,
                "date": date_param(date),
                "page": page,
                "page_size": page_size,
            },
            metered=False,
        )

    def pcr_ts(
        self,
        *,
        region: str | None = None,
        date: DateLike | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """Option PCR.

        Region-wide daily put/call ratios. One request returns the put/call ratio, by open interest and by
        traded volume, for every optionable US listing in the requested region - the same daily reading the
        single-stock PCR timeseries endpoint serves, one row per listing.

        Built for enterprise consumers: the response is uncharged (no credits), and every row carries the full
        instrument-identity block so it can be joined straight onto your own security master.

        ``GET /api/v11/enterprise/bulk/options/pcr_ts/``. Not charged. Plans: enterprise.

        Args:
            region: Which instruments to return: a region name, a two-character ISO-2 country code, or "ALL"
                for the whole covered universe. Defaults to "US". An unrecognized value returns 400
                invalidRegion.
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
            An ``OrtexResponse`` whose rows carry ``company``, ``date``, ``exchange``, ``exchangeCountry``,
            ``figi``, ``isin``, ``mainTid``, ``mic``, ``operatingMic``, ``ortexCid``, ``ortexSid``,
            ``ortexTid``, ``pcr``, ``pcrVolume``, ``shareClassFigi``, ``ticker``, ``tidCurrency``.
        """
        return self._call(
            "GET",
            "pcr_ts/",
            params={
                "region": region,
                "date": date_param(date),
                "page": page,
                "page_size": page_size,
            },
            metered=False,
        )


class BulkReference(Resource):
    """``/api/v11/enterprise/bulk/reference/``."""

    def closing_prices(
        self,
        *,
        region: str | None = None,
        date: DateLike | None = None,
        split_adjusted: bool | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """Closing Prices.

        Region-wide closing prices for a single date. One request returns the open, high, low, close and
        volume of every covered listing in the requested region, each carrying the full instrument-identity
        block so it joins straight onto your own security master.

        Each listing reports its last trading day on or before the requested date, looking back up to a week,
        and the row's date says which day that was - so a listing that did not trade on the date (a local
        holiday, a halt) is still present, and visibly so.

        The universe is point-in-time: a historical date includes the listings that have been delisted since,
        so a backtest is not limited to today's survivors. Their identifiers are the listing's last recorded
        ones, and the ISIN is null where the security no longer has an active one.

        Prices and volume are restated into today's terms by default, so a price from before a split is
        directly comparable with a current one. Pass split_adjusted=false to receive them as they actually
        traded on the day.

        ``GET /api/v11/enterprise/bulk/reference/closing_prices/``. Not charged. Plans: enterprise.

        Args:
            region: Which instruments to return: a region name, a two-character ISO-2 country code, or "ALL"
                for the whole covered universe. Defaults to "US". An unrecognized value returns 400
                invalidRegion.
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
            An ``OrtexResponse`` whose rows carry ``close``, ``company``, ``date``, ``exchange``,
            ``exchangeCountry``, ``figi``, ``high``, ``isin``, ``low``, ``mainTid``, ``mic``, ``open``,
            ``operatingMic``, ``ortexCid``, ``ortexSid``, ``ortexTid``, ``shareClassFigi``, ``ticker``,
            ``tidCurrency``, ``volume``.
        """
        return self._call(
            "GET",
            "closing_prices/",
            params={
                "region": region,
                "date": date_param(date),
                "split_adjusted": split_adjusted,
                "page": page,
                "page_size": page_size,
            },
            metered=False,
        )

    def constituents(
        self,
        *,
        region: str | None = None,
        date: DateLike | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """Constituents.

        Every listing in a region on a single date, with the full instrument-identity block.

        Built for enterprise consumers: one call gives the universe a region request covers, the response is
        uncharged (no credits), and every row can be joined straight onto your own security master.

        ``GET /api/v11/enterprise/bulk/reference/constituents/``. Not charged. Plans: enterprise.

        Args:
            region: Which instruments to return: a region name, a two-character ISO-2 country code, or "ALL"
                for the whole covered universe. Defaults to "US". An unrecognized value returns 400
                invalidRegion.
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
            An ``OrtexResponse`` whose rows carry ``company``, ``date``, ``exchange``, ``exchangeCountry``,
            ``figi``, ``isin``, ``mainTid``, ``mic``, ``operatingMic``, ``ortexCid``, ``ortexSid``,
            ``ortexTid``, ``shareClassFigi``, ``ticker``, ``tidCurrency``.
        """
        return self._call(
            "GET",
            "constituents/",
            params={
                "region": region,
                "date": date_param(date),
                "page": page,
                "page_size": page_size,
            },
            metered=False,
        )

    def free_float(
        self,
        *,
        region: str | None = None,
        date: DateLike | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """Free Float.

        Region-wide share capital for a single date. One request returns, for every covered listing in the
        requested region, the total shares outstanding alongside the portion that trades freely - so you can
        size positions and compute float-based ratios across a whole market without a per-ticker fan-out.

        Share counts are reported as they stood on the snapshot date, not restated for later splits, so a row
        is on the same basis as the per-stock free-float endpoint called with split_adjusted=false. The
        figures can still differ slightly: this snapshot is built from the daily short-interest dataset's
        float source, the per-stock series from ORTEX's change-point float history.

        Built for enterprise consumers: the response is uncharged (no credits), and every row carries the full
        instrument-identity block so it can be joined straight onto your own security master.

        ``GET /api/v11/enterprise/bulk/reference/free_float/``. Not charged. Plans: enterprise.

        Args:
            region: Which instruments to return: a region name, a two-character ISO-2 country code, or "ALL"
                for the whole covered universe. Defaults to "US". An unrecognized value returns 400
                invalidRegion.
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
            An ``OrtexResponse`` whose rows carry ``company``, ``date``, ``exchange``, ``exchangeCountry``,
            ``figi``, ``freeFloatPct``, ``freeFloatShares``, ``isin``, ``mainTid``, ``mic``, ``operatingMic``,
            ``ortexCid``, ``ortexSid``, ``ortexTid``, ``shareClassFigi``, ``sharesOutstanding``, ``ticker``,
            ``tidCurrency``.
        """
        return self._call(
            "GET",
            "free_float/",
            params={
                "region": region,
                "date": date_param(date),
                "page": page,
                "page_size": page_size,
            },
            metered=False,
        )

    def market_cap(
        self,
        *,
        region: str | None = None,
        date: DateLike | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """Market Cap.

        Region-wide market capitalization for a single date. One request returns the total market value of
        every covered listing in the requested region, in its own trading currency and, where an exchange rate
        is available, in US dollars - so a whole market can be ranked or bucketed by size on one scale.

        Each listing reports its latest market cap on or before the snapshot date, however old: a listing
        whose market cap has not been updated recently still appears, with that last value (the same behavior
        as v1). Built for enterprise consumers: the response is uncharged (no credits), and every row carries
        the full instrument-identity block so it can be joined straight onto your own security master.

        ``GET /api/v11/enterprise/bulk/reference/market_cap/``. Not charged. Plans: enterprise.

        Args:
            region: Which instruments to return: a region name, a two-character ISO-2 country code, or "ALL"
                for the whole covered universe. Defaults to "US". An unrecognized value returns 400
                invalidRegion.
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
            An ``OrtexResponse`` whose rows carry ``company``, ``date``, ``exchange``, ``exchangeCountry``,
            ``figi``, ``isin``, ``mainTid``, ``marketCap``, ``marketCapUsd``, ``mic``, ``operatingMic``,
            ``ortexCid``, ``ortexSid``, ``ortexTid``, ``shareClassFigi``, ``ticker``, ``tidCurrency``.
        """
        return self._call(
            "GET",
            "market_cap/",
            params={
                "region": region,
                "date": date_param(date),
                "page": page,
                "page_size": page_size,
            },
            metered=False,
        )


class BulkScores(Resource):
    """``/api/v11/enterprise/bulk/scores/``."""

    def stock_scores(
        self,
        *,
        region: str | None = None,
        date: DateLike | None = None,
        weights: str | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """Stock Scores.

        Region-wide ORTEX Stock Scores for a single date. One request returns the five scores for every
        covered company listed in the requested region, so a single call replaces a per-ticker fan-out. The
        response is uncharged, and every row carries the company's ORTEX Company ID so it can be joined onto
        any other ORTEX dataset.

        ORTEX Stock Scores condense a wide set of fundamental and market indicators into five scores from 0 to
        100, so you can see at a glance how a stock stands on quality, value, momentum and growth, and
        overall. Each score is built from factor percentiles (a stock's rank on each underlying metric against
        the rest of the covered universe), weighted within its family and normalized so that 100 is the best.

        The date resolves to the latest score computation on or before it, and each row's date is that
        computation's date; the envelope's scope.date echoes the date you asked for. Scores describe a
        company, not a listing, so there is one row per company however many of its listings trade in the
        region, and no listing or security ids. A company not scored in that computation is absent; a company
        scored with no component data carries null scores.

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

        ``GET /api/v11/enterprise/bulk/scores/stock_scores/``. Not charged. Plans: enterprise.

        Args:
            region: Which instruments to return: a region name, a two-character ISO-2 country code, or "ALL"
                for the whole covered universe. Defaults to "US". An unrecognized value returns 400
                invalidRegion.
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
            An ``OrtexResponse`` whose rows carry ``company``, ``date``, ``growth``, ``momentum``,
            ``ortexCid``, ``quality``, ``total``, ``value``.
        """
        return self._call(
            "GET",
            "stock_scores/",
            params={
                "region": region,
                "date": date_param(date),
                "weights": weights,
                "page": page,
                "page_size": page_size,
            },
            metered=False,
        )


class BulkShort(Resource):
    """``/api/v11/enterprise/bulk/short/``."""

    def availability(
        self,
        *,
        region: str | None = None,
        date: DateLike | None = None,
        split_adjusted: bool | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """Availability.

        Region-wide short-availability snapshot for a single date. One request returns, for every covered
        instrument in the requested region, how many shares are still available to borrow for short selling
        (shares already on loan are excluded) - helping you assess market liquidity and borrowing pressure at
        scale.

        Built for enterprise consumers: a single call replaces a per-ticker fan-out, the response is uncharged
        (no credits), and every row carries the full instrument-identity block so it can be joined straight
        onto your own security master.

        ``GET /api/v11/enterprise/bulk/short/availability/``. Not charged. Plans: enterprise.

        Args:
            region: Which instruments to return: a region name, a two-character ISO-2 country code, or "ALL"
                for the whole covered universe. Defaults to "US". An unrecognized value returns 400
                invalidRegion.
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
            An ``OrtexResponse`` whose rows carry ``company``, ``date``, ``exchange``, ``exchangeCountry``,
            ``figi``, ``isin``, ``mainTid``, ``mic``, ``operatingMic``, ``ortexCid``, ``ortexSid``,
            ``ortexTid``, ``shareClassFigi``, ``shortAvailabilityPct``, ``shortAvailabilityShares``,
            ``splitRatio``, ``ticker``, ``tidCurrency``.
        """
        return self._call(
            "GET",
            "availability/",
            params={
                "region": region,
                "date": date_param(date),
                "split_adjusted": split_adjusted,
                "page": page,
                "page_size": page_size,
            },
            metered=False,
        )

    def ctb(
        self,
        *,
        region: str | None = None,
        date: DateLike | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """CTB.

        Region-wide cost-to-borrow snapshot for a single date. One request returns the cost to borrow for
        every covered instrument in the requested region - both the all-loans and new-loans rates in every
        row - giving a clear view of the security-lending fees associated with short selling across the
        market.

        Built for enterprise consumers: a single call replaces a per-ticker fan-out, the response is uncharged
        (no credits), and every row carries the full instrument-identity block so it can be joined straight
        onto your own security master.

        Either rate (``costToBorrowAll``, ``costToBorrowNew``) can be ``null`` on a date the other is
        available for.

        ``GET /api/v11/enterprise/bulk/short/ctb/``. Not charged. Plans: enterprise.

        Args:
            region: Which instruments to return: a region name, a two-character ISO-2 country code, or "ALL"
                for the whole covered universe. Defaults to "US". An unrecognized value returns 400
                invalidRegion.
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
            An ``OrtexResponse`` whose rows carry ``company``, ``costToBorrowAll``, ``costToBorrowNew``,
            ``date``, ``exchange``, ``exchangeCountry``, ``figi``, ``isin``, ``mainTid``, ``mic``,
            ``operatingMic``, ``ortexCid``, ``ortexSid``, ``ortexTid``, ``shareClassFigi``, ``ticker``,
            ``tidCurrency``.
        """
        return self._call(
            "GET",
            "ctb/",
            params={
                "region": region,
                "date": date_param(date),
                "page": page,
                "page_size": page_size,
            },
            metered=False,
        )

    def dtc(
        self,
        *,
        region: str | None = None,
        date: DateLike | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """Days to Cover.

        Region-wide days-to-cover snapshot for a single date. Days to Cover (DTC) estimates how many trading
        days it would take, based on average daily volume, for all short positions to be covered (i.e., bought
        back).

        Built for enterprise consumers: a single call replaces a per-ticker fan-out, the response is uncharged
        (no credits), and every row carries the full instrument-identity block so it can be joined straight
        onto your own security master.

        ``GET /api/v11/enterprise/bulk/short/dtc/``. Not charged. Plans: enterprise.

        Args:
            region: Which instruments to return: a region name, a two-character ISO-2 country code, or "ALL"
                for the whole covered universe. Defaults to "US". An unrecognized value returns 400
                invalidRegion.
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
            An ``OrtexResponse`` whose rows carry ``company``, ``date``, ``daysToCover``, ``exchange``,
            ``exchangeCountry``, ``figi``, ``isin``, ``mainTid``, ``mic``, ``operatingMic``, ``ortexCid``,
            ``ortexSid``, ``ortexTid``, ``shareClassFigi``, ``ticker``, ``tidCurrency``.
        """
        return self._call(
            "GET",
            "dtc/",
            params={
                "region": region,
                "date": date_param(date),
                "page": page,
                "page_size": page_size,
            },
            metered=False,
        )

    def esma_positions(
        self,
        *,
        region: str | None = None,
        date: DateLike | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """ESMA positions.

        Region-wide disclosed short positions: every position open on a single date across the requested
        region, one row per holder per listing.

        Under the European short-selling regime, a holder whose net short position in a company reaches 0.5%
        of its issued share capital must disclose it publicly, and disclose again at every 0.1% step until it
        falls back below 0.5%. These are those public disclosures, one row per holder per position - disclosed
        figures, not a model, and not the ORTEX short-interest estimate.

        Positions below the 0.5% threshold are never disclosed, so the sum of these positions is a floor on
        the short interest in a stock, not the total.

        Since 13 July 2026 the UK regulator publishes a single aggregated net short position per issuer
        instead of per-holder positions; UK listings therefore show one "All Holders (Aggregate)" position.

        ``GET /api/v11/enterprise/bulk/short/esma_positions/``. Not charged. Plans: enterprise.

        Args:
            region: Which instruments to return: a region name, a two-character ISO-2 country code, or "ALL"
                for the whole covered universe. Defaults to "US". An unrecognized value returns 400
                invalidRegion.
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
            An ``OrtexResponse`` whose rows carry ``company``, ``exchange``, ``exchangeCountry``, ``figi``,
            ``holder``, ``isin``, ``mainTid``, ``mic``, ``operatingMic``, ``ortexCid``, ``ortexSid``,
            ``ortexTid``, ``positionEndDate``, ``positionStartDate``, ``publishedDate``, ``shareClassFigi``,
            ``shortInterestPc``, ``ticker``, ``tidCurrency``.
        """
        return self._call(
            "GET",
            "esma_positions/",
            params={
                "region": region,
                "date": date_param(date),
                "page": page,
                "page_size": page_size,
            },
            metered=False,
        )

    def ftd(
        self,
        *,
        region: str | None = None,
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

        One request returns every US listing for a single settlement date, each carrying the full
        instrument-identity block.

        A snapshot reports the latest settlement date that was published on or before the requested date
        (today if omitted), and every row's date says which settlement date that is. Shares and price are
        split-adjusted to today's terms by default; pass split_adjusted=false for them as reported.

        Inside the period the SEC files cover, a trading day with no reported fails is returned as zero,
        because the files list every security with reportable fails. Outside that period nothing is returned.
        Before 16 September 2008 the SEC reported only fails of 10,000 shares or more, so a zero before then
        means below that threshold.

        The universe is point in time: a historical date includes listings delisted since.

        US listings only: region=US and region=ALL return the same rows, and any region without US listings is
        rejected with a message saying so.

        ``GET /api/v11/enterprise/bulk/short/ftd/``. Not charged. Plans: enterprise.

        Args:
            region: Which instruments to return: a region name, a two-character ISO-2 country code, or "ALL"
                for the whole covered universe. Defaults to "US". An unrecognized value returns 400
                invalidRegion.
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
            An ``OrtexResponse`` whose rows carry ``company``, ``date``, ``exchange``, ``exchangeCountry``,
            ``figi``, ``ftdPctFreeFloat``, ``ftdShares``, ``ftdValueUsd``, ``isin``, ``mainTid``, ``mic``,
            ``operatingMic``, ``ortexCid``, ``ortexSid``, ``ortexTid``, ``price``, ``publishedDate``,
            ``shareClassFigi``, ``ticker``, ``tidCurrency``.
        """
        return self._call(
            "GET",
            "ftd/",
            params={
                "region": region,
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
        region: str | None = None,
        date: DateLike | None = None,
        split_adjusted: bool | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """Official short interest.

        Region-wide official short interest: the most recent official report for every listing in the
        requested region, as of a single date.

        Official short interest is the short position reported by the exchange or regulator for a settlement
        date - FINRA in the United States, and the equivalent official feeds for Canada, Australia and Hong
        Kong. It is a disclosed figure, not a model.

        It is not the ORTEX short-interest estimate served by the Short Interest endpoint. The estimate is
        daily and current; the official figure is published only on the market's reporting schedule (twice a
        month in the United States and Canada) and reaches the public roughly a week or more after the
        settlement date it describes. The two routinely differ, and a gap between them is information, not an
        error.

        ``GET /api/v11/enterprise/bulk/short/official_short_interest/``. Not charged. Plans: enterprise.

        Args:
            region: Which instruments to return: a region name, a two-character ISO-2 country code, or "ALL"
                for the whole covered universe. Defaults to "US". An unrecognized value returns 400
                invalidRegion.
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
            An ``OrtexResponse`` whose rows carry ``company``, ``exchange``, ``exchangeCountry``, ``figi``,
            ``isin``, ``mainTid``, ``mic``, ``officialAvgDailyVolume``, ``officialDaysToCover``,
            ``officialSiShares``, ``operatingMic``, ``ortexCid``, ``ortexSid``, ``ortexTid``,
            ``publishedDate``, ``settlementDate``, ``shareClassFigi``, ``ticker``, ``tidCurrency``.
        """
        return self._call(
            "GET",
            "official_short_interest/",
            params={
                "region": region,
                "date": date_param(date),
                "split_adjusted": split_adjusted,
                "page": page,
                "page_size": page_size,
            },
            metered=False,
        )

    def short_interest(
        self,
        *,
        region: str | None = None,
        date: DateLike | None = None,
        split_adjusted: bool | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """Short interest.

        Region-wide short-interest snapshot for a single date. One request returns the short-interest estimate
        for every covered instrument in the requested region.

        Built for enterprise consumers: a single call replaces a per-ticker fan-out, the response is uncharged
        (no credits), and every row carries the full instrument-identity block so it can be joined straight
        onto your own security master.

        ``GET /api/v11/enterprise/bulk/short/short_interest/``. Not charged. Plans: enterprise.

        Args:
            region: Which instruments to return: a region name, a two-character ISO-2 country code, or "ALL"
                for the whole covered universe. Defaults to "US". An unrecognized value returns 400
                invalidRegion.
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
            An ``OrtexResponse`` whose rows carry ``company``, ``date``, ``daysToCover``, ``exchange``,
            ``exchangeCountry``, ``figi``, ``isin``, ``mainTid``, ``mic``, ``operatingMic``, ``ortexCid``,
            ``ortexSid``, ``ortexTid``, ``shareClassFigi``, ``siPctFreeFloat``, ``siPctFreeFloatLowerBound``,
            ``siPctFreeFloatUpperBound``, ``siShares``, ``siSharesLowerBound``, ``siSharesUpperBound``,
            ``siValueUsd``, ``splitRatio``, ``ticker``, ``tidCurrency``, ``updatedAt``.
        """
        return self._call(
            "GET",
            "short_interest/",
            params={
                "region": region,
                "date": date_param(date),
                "split_adjusted": split_adjusted,
                "page": page,
                "page_size": page_size,
            },
            metered=False,
        )

    def short_interest_intraday(
        self,
        *,
        region: str | None = None,
        at: DateTimeLike | None = None,
        market_cap: str | None = None,
        market_cap_min: float | None = None,
        market_cap_max: float | None = None,
        cost_to_borrow: bool | None = None,
        split_adjusted: bool | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """Intraday short interest.

        Live intraday short interest for every covered stock in a region, as of one instant. Pass at (or omit
        it for now) and, for every stock with live coverage, the response carries the intraday short-interest
        estimate in effect at that instant, with the full instrument identity block so it joins straight onto
        your security master.

        This is the region-wide companion to the per-stock intraday timeseries. Built for enterprise
        consumers: the response is uncharged (no credits).

        ``GET /api/v11/enterprise/bulk/short/short_interest_intraday/``. Not charged. Plans: enterprise.

        Args:
            region: Which instruments to return: a region name, a two-character ISO-2 country code, or "ALL"
                for the whole covered universe. Defaults to "US". An unrecognized value returns 400
                invalidRegion.
            at: The instant to take the snapshot as of, ISO 8601 (a value with no timezone offset is read as
                UTC). Each row carries the intraday short interest in effect at that instant. Defaults to now.
                A value that is not a timestamp returns 400 invalidAt.
            market_cap: Keep only stocks in these market-cap bands: a comma-separated list of nano, micro,
                small, mid, large and mega (case-insensitive). An unknown band returns 400 invalidMarketCap,
                whose message lists the valid ones.
            market_cap_min: Keep only stocks with a market cap of at least this many million USD (inclusive).
                A negative or non-numeric value returns 400 invalidMarketCap.
            market_cap_max: Keep only stocks with a market cap below this many million USD (exclusive). A
                negative or non-numeric value, or one below market_cap_min, returns 400 invalidMarketCap.
            cost_to_borrow: Pass true to add each stock's cost to borrow as published at the snapshot instant
                (costToBorrow and costToBorrowAt), null before 2022-03-21 12:00 UTC. Off by default. Any value
                other than true or false returns 400 invalidCostToBorrow.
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
            An ``OrtexResponse`` whose rows carry ``company``, ``costToBorrow``, ``costToBorrowAt``,
            ``exchangeCountry``, ``figi``, ``isin``, ``mainTid``, ``mic``, ``operatingMic``, ``ortexCid``,
            ``ortexSid``, ``ortexTid``, ``shareClassFigi``, ``siAt``, ``siPctFreeFloat``, ``siShares``,
            ``siValueUsd``, ``ticker``, ``tidCurrency``.
        """
        return self._call(
            "GET",
            "short_interest_intraday/",
            params={
                "region": region,
                "at": datetime_param(at),
                "market_cap": market_cap,
                "market_cap_min": market_cap_min,
                "market_cap_max": market_cap_max,
                "cost_to_borrow": cost_to_borrow,
                "split_adjusted": split_adjusted,
                "page": page,
                "page_size": page_size,
            },
            metered=False,
        )

    def short_score(
        self,
        *,
        region: str | None = None,
        date: DateLike | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """Short score.

        Region-wide short-score snapshot for a single date. One request returns ORTEX's proprietary composite
        short score (0-100) for every covered instrument in the requested region, indicating the relative
        intensity of short-selling pressure across the market.

        Built for enterprise consumers: a single call replaces a per-ticker fan-out, the response is uncharged
        (no credits), and every row carries the full instrument-identity block so it can be joined straight
        onto your own security master.

        ``GET /api/v11/enterprise/bulk/short/short_score/``. Not charged. Plans: enterprise.

        Args:
            region: Which instruments to return: a region name, a two-character ISO-2 country code, or "ALL"
                for the whole covered universe. Defaults to "US". An unrecognized value returns 400
                invalidRegion.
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
            An ``OrtexResponse`` whose rows carry ``company``, ``date``, ``exchange``, ``exchangeCountry``,
            ``figi``, ``isin``, ``mainTid``, ``mic``, ``operatingMic``, ``ortexCid``, ``ortexSid``,
            ``ortexTid``, ``shareClassFigi``, ``shortScore``, ``ticker``, ``tidCurrency``.
        """
        return self._call(
            "GET",
            "short_score/",
            params={
                "region": region,
                "date": date_param(date),
                "page": page,
                "page_size": page_size,
            },
            metered=False,
        )

    def threshold_list(
        self,
        *,
        region: str | None = None,
        date: DateLike | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """Reg SHO Threshold List.

        A security goes on a Reg SHO threshold list when fails to deliver in it stay large (at least 10,000
        shares and 0.5% of shares outstanding) for five consecutive settlement days. US venues publish their
        lists every trading evening. A long stay on the list signals persistent settlement stress, and after
        13 consecutive settlement days Reg SHO requires brokers to close out the fails.

        One request returns every US listing for a single list date, each carrying the full
        instrument-identity block.

        A snapshot reports the latest list dated on or before the requested date (today if omitted), and every
        row's date says which list that is.

        Consecutive days counts the list dates in a row, up to and including this one, that the listing was on
        the list, including days before your window. It is zero when the listing is off the list.

        The universe is point in time: a historical date includes listings delisted since.

        US listings only: region=US and region=ALL return the same rows, and any region without US listings is
        rejected with a message saying so.

        ``GET /api/v11/enterprise/bulk/short/threshold_list/``. Not charged. Plans: enterprise.

        Args:
            region: Which instruments to return: a region name, a two-character ISO-2 country code, or "ALL"
                for the whole covered universe. Defaults to "US". An unrecognized value returns 400
                invalidRegion.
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
            An ``OrtexResponse`` whose rows carry ``company``, ``consecutiveDaysOnList``, ``date``,
            ``exchange``, ``exchangeCountry``, ``figi``, ``isin``, ``mainTid``, ``mic``, ``onThresholdList``,
            ``operatingMic``, ``ortexCid``, ``ortexSid``, ``ortexTid``, ``publishedDate``, ``shareClassFigi``,
            ``ticker``, ``tidCurrency``.
        """
        return self._call(
            "GET",
            "threshold_list/",
            params={
                "region": region,
                "date": date_param(date),
                "page": page,
                "page_size": page_size,
            },
            metered=False,
        )


class BulkVolatility(Resource):
    """``/api/v11/enterprise/bulk/volatility/``."""

    def historic(
        self,
        *,
        region: str | None = None,
        date: DateLike | None = None,
        adjust_for_split: bool | None = None,
        adjust_for_dividend: bool | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """Historic Volatility.

        Region-wide historic volatility for a single date. One request returns how much every covered
        instrument in the requested region has actually been moving, across six trailing windows in every row.
        Historic volatility - also called realized volatility - is the annualized standard deviation of daily
        logarithmic returns, quoted in percent.

        Built for enterprise consumers: a single call replaces a per-ticker fan-out, the response is uncharged
        (no credits), and every row carries the full instrument-identity block so it can be joined straight
        onto your own security master.

        The 5- and 10-day windows react within days of a move and are the ones to compare against short-dated
        implied volatility; the longer windows say whether that reading is unusual for the stock. Because a
        5-day window holds only five returns it is expected to be spiky - that responsiveness is the point of
        it, not noise in the data.

        ``GET /api/v11/enterprise/bulk/volatility/historic/``. Not charged. Plans: enterprise.

        Args:
            region: Which instruments to return: a region name, a two-character ISO-2 country code, or "ALL"
                for the whole covered universe. Defaults to "US". An unrecognized value returns 400
                invalidRegion.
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
            An ``OrtexResponse`` whose rows carry ``company``, ``date``, ``exchange``, ``exchangeCountry``,
            ``figi``, ``hv10d``, ``hv20d``, ``hv30d``, ``hv5d``, ``hv60d``, ``hv90d``, ``isin``, ``mainTid``,
            ``mic``, ``operatingMic``, ``ortexCid``, ``ortexSid``, ``ortexTid``, ``shareClassFigi``,
            ``ticker``, ``tidCurrency``.
        """
        return self._call(
            "GET",
            "historic/",
            params={
                "region": region,
                "date": date_param(date),
                "adjust_for_split": adjust_for_split,
                "adjust_for_dividend": adjust_for_dividend,
                "page": page,
                "page_size": page_size,
            },
            metered=False,
        )

    def implied(
        self,
        *,
        region: str | None = None,
        date: DateLike | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """Implied Volatility.

        Implied volatility and skew for every US-listed stock and ETF with listed options, on a single date.

        Built for enterprise consumers: a single call replaces a per-ticker fan-out, the response is uncharged
        (no credits), and every row carries the full instrument-identity block so it can be joined straight
        onto your own security master. ``region=US`` and ``region=ALL`` return the same rows; a region without
        the US is rejected.

        Track what the options market expects a stock to do. Implied volatility is the volatility that, put
        into an option pricing model, reproduces the market price of the stock's listed options. It is
        annualized and quoted in percent, so it compares directly with historic (realized) volatility.

        Every row carries at-the-money implied volatility at three constant maturities (30, 60 and 90 calendar
        days) and four readings of the 30-day smile: the 25-delta put and call volatilities, their difference
        (the 25-delta skew), and the volatility at strikes of 90% and 110% of the stock price.

        ``GET /api/v11/enterprise/bulk/volatility/implied/``. Not charged. Plans: enterprise.

        Args:
            region: Which instruments to return: a region name, a two-character ISO-2 country code, or "ALL"
                for the whole covered universe. Defaults to "US". An unrecognized value returns 400
                invalidRegion.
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
            An ``OrtexResponse`` whose rows carry ``company``, ``date``, ``exchange``, ``exchangeCountry``,
            ``figi``, ``isin``, ``iv110Moneyness30d``, ``iv30d``, ``iv60d``, ``iv90Moneyness30d``, ``iv90d``,
            ``ivCall25d30d``, ``ivPut25d30d``, ``mainTid``, ``mic``, ``operatingMic``, ``ortexCid``,
            ``ortexSid``, ``ortexTid``, ``shareClassFigi``, ``skew25d30d``, ``ticker``, ``tidCurrency``.
        """
        return self._call(
            "GET",
            "implied/",
            params={
                "region": region,
                "date": date_param(date),
                "page": page,
                "page_size": page_size,
            },
            metered=False,
        )


class BulkVolume(Resource):
    """``/api/v11/enterprise/bulk/volume/``."""

    def average(
        self,
        *,
        region: str | None = None,
        date: DateLike | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """Average Volume.

        Region-wide average traded volume for a single date. One request returns the trailing average daily
        volume for every covered instrument in the requested region, over two short windows, alongside the
        volume the instrument traded on the snapshot date itself.

        Built for enterprise consumers: a single call replaces a per-ticker fan-out, the response is uncharged
        (no credits), and every row carries the full instrument-identity block so it can be joined straight
        onto your own security master.

        The windows count trading sessions, not calendar days. A 5-day average is the mean of the last five
        sessions the instrument actually traded, so a week containing a market holiday still averages five
        real sessions rather than four sessions and a gap. This is the convention volume vendors quote average
        daily volume on, and it is what makes the figure comparable across markets whose holiday calendars
        differ.

        ``GET /api/v11/enterprise/bulk/volume/average/``. Not charged. Plans: enterprise.

        Args:
            region: Which instruments to return: a region name, a two-character ISO-2 country code, or "ALL"
                for the whole covered universe. Defaults to "US". An unrecognized value returns 400
                invalidRegion.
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
            An ``OrtexResponse`` whose rows carry ``avgVolume10d``, ``avgVolume5d``, ``company``, ``date``,
            ``exchange``, ``exchangeCountry``, ``figi``, ``isin``, ``mainTid``, ``mic``, ``operatingMic``,
            ``ortexCid``, ``ortexSid``, ``ortexTid``, ``shareClassFigi``, ``ticker``, ``tidCurrency``,
            ``volume``.
        """
        return self._call(
            "GET",
            "average/",
            params={
                "region": region,
                "date": date_param(date),
                "page": page,
                "page_size": page_size,
            },
            metered=False,
        )
