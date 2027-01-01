"""Generated from the vendored v11 specs by tools/generate.py. Do not edit; regenerate instead."""

from __future__ import annotations

from typing import TYPE_CHECKING, Literal

from ortex._core.instrument import StockHandle
from ortex._core.instrument import StockSelector as _StockSelector
from ortex._core.params import DateLike, date_param
from ortex._core.resource import Resource

if TYPE_CHECKING:
    from ortex._core.response import OrtexResponse


class Stock(StockHandle):
    """An instrument on the enterprise stock tree, with its resource groups."""

    __slots__ = ()

    @property
    def activist(self) -> StockActivist:
        """The ``activist`` endpoints.

        ``/api/v11/enterprise/stock/{namespace}/{identifier}/activist/``.
        """
        return StockActivist(self._client, self.path + "activist/")

    @property
    def altdata(self) -> StockAltdata:
        """The ``altdata`` endpoints.

        ``/api/v11/enterprise/stock/{namespace}/{identifier}/altdata/``.
        """
        return StockAltdata(self._client, self.path + "altdata/")

    @property
    def bonds(self) -> StockBonds:
        """The ``bonds`` endpoints.

        ``/api/v11/enterprise/stock/{namespace}/{identifier}/bonds/``.
        """
        return StockBonds(self._client, self.path + "bonds/")

    @property
    def buybacks(self) -> StockBuybacks:
        """The ``buybacks`` endpoints.

        ``/api/v11/enterprise/stock/{namespace}/{identifier}/buybacks/``.
        """
        return StockBuybacks(self._client, self.path + "buybacks/")

    @property
    def corporate_actions(self) -> StockCorporateActions:
        """The ``corporate_actions`` endpoints.

        ``/api/v11/enterprise/stock/{namespace}/{identifier}/corporate_actions/``.
        """
        return StockCorporateActions(self._client, self.path + "corporate_actions/")

    @property
    def dividends(self) -> StockDividends:
        """The ``dividends`` endpoints.

        ``/api/v11/enterprise/stock/{namespace}/{identifier}/dividends/``.
        """
        return StockDividends(self._client, self.path + "dividends/")

    @property
    def estimates(self) -> StockEstimates:
        """The ``estimates`` endpoints.

        ``/api/v11/enterprise/stock/{namespace}/{identifier}/estimates/``.
        """
        return StockEstimates(self._client, self.path + "estimates/")

    @property
    def etf(self) -> StockEtf:
        """The ``etf`` endpoints.

        ``/api/v11/enterprise/stock/{namespace}/{identifier}/etf/``.
        """
        return StockEtf(self._client, self.path + "etf/")

    @property
    def events(self) -> StockEvents:
        """The ``events`` endpoints.

        ``/api/v11/enterprise/stock/{namespace}/{identifier}/events/``.
        """
        return StockEvents(self._client, self.path + "events/")

    @property
    def fundamentals(self) -> StockFundamentals:
        """The ``fundamentals`` endpoints.

        ``/api/v11/enterprise/stock/{namespace}/{identifier}/fundamentals/``.
        """
        return StockFundamentals(self._client, self.path + "fundamentals/")

    @property
    def insiders(self) -> StockInsiders:
        """The ``insiders`` endpoints.

        ``/api/v11/enterprise/stock/{namespace}/{identifier}/insiders/``.
        """
        return StockInsiders(self._client, self.path + "insiders/")

    @property
    def institutional(self) -> StockInstitutional:
        """The ``institutional`` endpoints.

        ``/api/v11/enterprise/stock/{namespace}/{identifier}/institutional/``.
        """
        return StockInstitutional(self._client, self.path + "institutional/")

    @property
    def market_intelligence(self) -> StockMarketIntelligence:
        """The ``market_intelligence`` endpoints.

        ``/api/v11/enterprise/stock/{namespace}/{identifier}/market_intelligence/``.
        """
        return StockMarketIntelligence(self._client, self.path + "market_intelligence/")

    @property
    def options(self) -> StockOptions:
        """The ``options`` endpoints.

        ``/api/v11/enterprise/stock/{namespace}/{identifier}/options/``.
        """
        return StockOptions(self._client, self.path + "options/")

    @property
    def peers(self) -> StockPeers:
        """The ``peers`` endpoints.

        ``/api/v11/enterprise/stock/{namespace}/{identifier}/peers/``.
        """
        return StockPeers(self._client, self.path + "peers/")

    @property
    def reference(self) -> StockReference:
        """The ``reference`` endpoints.

        ``/api/v11/enterprise/stock/{namespace}/{identifier}/reference/``.
        """
        return StockReference(self._client, self.path + "reference/")

    @property
    def scores(self) -> StockScores:
        """The ``scores`` endpoints.

        ``/api/v11/enterprise/stock/{namespace}/{identifier}/scores/``.
        """
        return StockScores(self._client, self.path + "scores/")

    @property
    def short(self) -> StockShort:
        """The ``short`` endpoints.

        ``/api/v11/enterprise/stock/{namespace}/{identifier}/short/``.
        """
        return StockShort(self._client, self.path + "short/")

    @property
    def themes(self) -> StockThemes:
        """The ``themes`` endpoints.

        ``/api/v11/enterprise/stock/{namespace}/{identifier}/themes/``.
        """
        return StockThemes(self._client, self.path + "themes/")

    @property
    def volatility(self) -> StockVolatility:
        """The ``volatility`` endpoints.

        ``/api/v11/enterprise/stock/{namespace}/{identifier}/volatility/``.
        """
        return StockVolatility(self._client, self.path + "volatility/")

    @property
    def volume(self) -> StockVolume:
        """The ``volume`` endpoints.

        ``/api/v11/enterprise/stock/{namespace}/{identifier}/volume/``.
        """
        return StockVolume(self._client, self.path + "volume/")


class StockActivist(Resource):
    """``/api/v11/enterprise/stock/{namespace}/{identifier}/activist/``."""

    def filings(
        self,
        *,
        from_date: DateLike,
        to_date: DateLike,
        filing_type: str | None = None,
        filer_kind: str | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """Activist Filings.

        Schedule 13D and 13G filings (and their amendments) whose subject is the company behind one listing,
        newest first: who crossed 5% of a share class, with what stake and intent. Every listing of the
        company answers with the same filings.

        ``GET /api/v11/enterprise/stock/{namespace}/{identifier}/activist/filings/``. Not charged. Plans:
        enterprise.

        Args:
            from_date: Inclusive start of the returned date window. Required - a missing value returns 400
                invalidDateRange. Also anchors instrument resolution: the instrument that owned the ticker at
                this date is the one the whole response describes. Format: YYYY-MM-DD.
            to_date: Inclusive end of the returned date window. Required - a missing value returns 400
                invalidDateRange. Format: YYYY-MM-DD.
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
                "filer_kind": filer_kind,
                "page": page,
                "page_size": page_size,
            },
            metered=False,
        )


class StockAltdata(Resource):
    """``/api/v11/enterprise/stock/{namespace}/{identifier}/altdata/``."""

    def ai_compute_capacity(
        self,
        *,
        from_date: DateLike,
        to_date: DateLike,
        market: str | None = None,
        series: str | None = None,
        source: str | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """AI compute capacity of a listed company: chip sales, clusters and data centers.

        The per-company view of Epoch AI's compute estimates: the AI chips a listed designer sells per
        quarter, and the GPU clusters and AI data centers a listed company owns, in units, megawatts, dollars
        and H100 equivalents.

        A row belongs to a company only where Epoch names it as the designer or the sole owner. A data center
        whose owner Epoch marks as likely or speculative, a cluster with joint owners, and everything owned by
        an unlisted company or a public laboratory belong to no listing.

        These are the same observations as in the full list, served by the market-level ai_compute_capacity
        endpoint, which also carries every unlisted owner and the all-owners total.

        ``GET /api/v11/enterprise/stock/{namespace}/{identifier}/altdata/ai_compute_capacity/``. Not charged.
        Plans: enterprise.

        Args:
            from_date: Inclusive start of the returned date window. Required - a missing value returns 400
                invalidDateRange. Also anchors instrument resolution: the instrument that owned the ticker at
                this date is the one the whole response describes. Format: YYYY-MM-DD.
            to_date: Inclusive end of the returned date window. Required - a missing value returns 400
                invalidDateRange. Format: YYYY-MM-DD.
            market: Restrict the response to one market. Case-insensitive. This endpoint covers: `GLOBAL`.
                Omit it to receive every market at once - the rows carry their own `market`, so one request is
                enough to chart all of them. An unrecognized value returns `400 invalidMarket` naming the
                accepted set.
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
            An ``OrtexResponse`` whose rows carry ``entityRef``, ``frequency``, ``market``, ``periodDate``,
            ``publishedAt``, ``publisher``, ``retrievedAt``, ``seriesName``, ``seriesSlug``, ``sourceName``,
            ``sourceOrganization``, ``sourceReportUrl``, ``sourceSlug``, ``sourceUrl``, ``unit``, ``value``,
            ``valueText``, ``valueType``.
        """
        return self._call(
            "GET",
            "ai_compute_capacity/",
            params={
                "from_date": date_param(from_date),
                "to_date": date_param(to_date),
                "market": market,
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
        from_date: DateLike,
        to_date: DateLike,
        market: str | None = None,
        series: str | None = None,
        source: str | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """Airline and airport traffic.

        Airline and airport traffic from the aviation authorities that collect it, in thirteen markets:
        passengers, capacity, load-factor inputs, cargo, fuel and punctuality per airline, and passengers,
        movements and freight per airport. The UK Civil Aviation Authority, Spain's Aena, France's DGAC,
        Turkey's DHMI, Eurostat, the US Bureau of Transportation Statistics, Statistics Canada, Mexico's AFAC,
        Brazil's ANAC, India's DGCA, Australia's BITRE, Taiwan's Civil Aeronautics Administration and Peru's
        Ministry of Transport and Communications.

        Every airline files these returns with its regulator, and most regulators publish them long before the
        airline's quarter is reported. Jet2 publishes no monthly traffic at all, and the CAA's table is the
        only monthly read on it. IndiGo's domestic passengers and seat-kilometres are out about two weeks
        after the month; Azul's and GOL's fuel burn is in ANAC's file, which almost no other regulator
        publishes. For an airport operator (Aena, TAV Havalimanlari) the traffic tables are close to the
        revenue line itself.

        Request it for one listing and you get every regulator that counts that company, each row naming its
        own source and market, so an airline flying into several of these markets is covered in one call.

        ``GET /api/v11/enterprise/stock/{namespace}/{identifier}/altdata/air_traffic/``. Not charged. Plans:
        enterprise.

        Args:
            from_date: Inclusive start of the returned date window. Required - a missing value returns 400
                invalidDateRange. Also anchors instrument resolution: the instrument that owned the ticker at
                this date is the one the whole response describes. Format: YYYY-MM-DD.
            to_date: Inclusive end of the returned date window. Required - a missing value returns 400
                invalidDateRange. Format: YYYY-MM-DD.
            market: Restrict the response to one market. Case-insensitive. This endpoint covers: `AT`, `AU`,
                `BR`, `CA`, `CH`, `ES`, `EUROPE`, `FR`, `GB`, `IE`, `IN`, `KR`, `MX`, `NL`, `NO`, `PE`, `SE`,
                `TR`, `TW`, `US`. Omit it to receive every market at once - the rows carry their own `market`,
                so one request is enough to chart all of them. An unrecognized value returns `400
                invalidMarket` naming the accepted set.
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
            An ``OrtexResponse`` whose rows carry ``entityRef``, ``frequency``, ``market``, ``periodDate``,
            ``publishedAt``, ``publisher``, ``retrievedAt``, ``seriesName``, ``seriesSlug``, ``sourceName``,
            ``sourceOrganization``, ``sourceReportUrl``, ``sourceSlug``, ``sourceUrl``, ``unit``, ``value``,
            ``valueText``, ``valueType``.
        """
        return self._call(
            "GET",
            "air_traffic/",
            params={
                "from_date": date_param(from_date),
                "to_date": date_param(to_date),
                "market": market,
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
        from_date: DateLike,
        to_date: DateLike,
        market: str | None = None,
        series: str | None = None,
        source: str | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """Restaurant and bar alcohol sales by operator.

        What a restaurant or bar operator took in alcohol sales in Texas each month, from the mixed beverage
        returns every permit holder files with the Texas Comptroller: liquor, wine and beer receipts, the
        locations reporting, and same-location growth against the year before.

        Texas is a tenth to a fifth of the restaurants of several listed casual-dining chains, the returns are
        due on the 20th of the following month, and every location is in them. So a chain's Texas same-store
        alcohol sales for the last month of a quarter are public about three weeks after the quarter ends,
        before the company reports it.

        A chain files under beverage subsidiaries, often one per brand: Darden files as Olive Garden,
        LongHorn, Cheddar's, Yard House and more. Request a listing and you get ORTEX's sum over every entity
        mapped to it (``ortex_texas_chain_alcohol_sales``, the row to read first) and each filing entity on
        its own (``texas_mixed_beverage``).

        ``GET /api/v11/enterprise/stock/{namespace}/{identifier}/altdata/alcohol_sales/``. Not charged. Plans:
        enterprise.

        Args:
            from_date: Inclusive start of the returned date window. Required - a missing value returns 400
                invalidDateRange. Also anchors instrument resolution: the instrument that owned the ticker at
                this date is the one the whole response describes. Format: YYYY-MM-DD.
            to_date: Inclusive end of the returned date window. Required - a missing value returns 400
                invalidDateRange. Format: YYYY-MM-DD.
            market: Restrict the response to one market. Case-insensitive. This endpoint covers: `US-TX`. Omit
                it to receive every market at once - the rows carry their own `market`, so one request is
                enough to chart all of them. An unrecognized value returns `400 invalidMarket` naming the
                accepted set.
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
            An ``OrtexResponse`` whose rows carry ``entityRef``, ``frequency``, ``market``, ``periodDate``,
            ``publishedAt``, ``publisher``, ``retrievedAt``, ``seriesName``, ``seriesSlug``, ``sourceName``,
            ``sourceOrganization``, ``sourceReportUrl``, ``sourceSlug``, ``sourceUrl``, ``unit``, ``value``,
            ``valueText``, ``valueType``.
        """
        return self._call(
            "GET",
            "alcohol_sales/",
            params={
                "from_date": date_param(from_date),
                "to_date": date_param(to_date),
                "market": market,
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
        from_date: DateLike,
        to_date: DateLike,
        market: str | None = None,
        series: str | None = None,
        source: str | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """Autonomous-vehicle crash reports and driverless trips by company.

        How often automated vehicles crash and how much driverless service they provide, from the three
        regulators that publish it. The US National Highway Traffic Safety Administration requires every crash
        with an automated driving system or a driver-assistance system in use to be reported, California's
        Public Utilities Commission requires every robotaxi permit holder to report its trips and miles, and
        California's Department of Motor Vehicles requires every manufacturer testing on its roads to report
        its autonomous miles.

        Robotaxi fleets are valued on how fast they scale and whether they can do it safely, and neither
        number is in a company's filings. Waymo's California deployment report shows 1.27 million paid
        driverless trips in July 2026 and 1.53 million in September; the crash reports for the same months are
        the other half of the picture.

        Request it for Alphabet and you get Waymo, for Amazon Zoox, for General Motors Cruise and Super
        Cruise, for Tesla its driver-assistance and robotaxi reports, each row naming the reporting company.

        ``GET /api/v11/enterprise/stock/{namespace}/{identifier}/altdata/autonomous_vehicles/``. Not charged.
        Plans: enterprise.

        Args:
            from_date: Inclusive start of the returned date window. Required - a missing value returns 400
                invalidDateRange. Also anchors instrument resolution: the instrument that owned the ticker at
                this date is the one the whole response describes. Format: YYYY-MM-DD.
            to_date: Inclusive end of the returned date window. Required - a missing value returns 400
                invalidDateRange. Format: YYYY-MM-DD.
            market: Restrict the response to one market. Case-insensitive. This endpoint covers: `US`,
                `US-CA`. Omit it to receive every market at once - the rows carry their own `market`, so one
                request is enough to chart all of them. An unrecognized value returns `400 invalidMarket`
                naming the accepted set.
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
            An ``OrtexResponse`` whose rows carry ``entityRef``, ``frequency``, ``market``, ``periodDate``,
            ``publishedAt``, ``publisher``, ``retrievedAt``, ``seriesName``, ``seriesSlug``, ``sourceName``,
            ``sourceOrganization``, ``sourceReportUrl``, ``sourceSlug``, ``sourceUrl``, ``unit``, ``value``,
            ``valueText``, ``valueType``.
        """
        return self._call(
            "GET",
            "autonomous_vehicles/",
            params={
                "from_date": date_param(from_date),
                "to_date": date_param(to_date),
                "market": market,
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
        from_date: DateLike,
        to_date: DateLike,
        market: str | None = None,
        series: str | None = None,
        source: str | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """Bank balance sheets, fundamentals and enforcement actions.

        Bank balance sheets from the prudential regulators, per institution: quarterly call reports from every
        FDIC-insured bank in the United States, and the monthly returns every Australian deposit-taker files
        with APRA and every Canadian bank files with OSFI. Assets, deposits, loans, net income and returns for
        the US; housing loans split owner-occupied against investor, credit cards, lending and household
        deposits for Australia; insured against uninsured mortgages, personal and business lending and
        personal deposits for Canada.

        For a listed bank, that is the balance sheet ahead of the balance sheet. The US call report lands
        about 30 days after quarter end, before the holding company's earnings release describes the same
        quarter. The Australian and Canadian majors report twice a year and quarterly respectively, and their
        regulators publish the months in between: mortgage share, deposit growth and the investor lending mix
        are public weeks before a results presentation.

        Institutions map to the listed group that owns them, so a request for one ticker returns every filing
        entity ORTEX attributes to it. Read a bank's own book directly, or read its unlisted competitors'
        books, which is what tells you whether a move was idiosyncratic or the whole market.

        ``GET /api/v11/enterprise/stock/{namespace}/{identifier}/altdata/bank_fundamentals/``. Not charged.
        Plans: enterprise.

        Args:
            from_date: Inclusive start of the returned date window. Required - a missing value returns 400
                invalidDateRange. Also anchors instrument resolution: the instrument that owned the ticker at
                this date is the one the whole response describes. Format: YYYY-MM-DD.
            to_date: Inclusive end of the returned date window. Required - a missing value returns 400
                invalidDateRange. Format: YYYY-MM-DD.
            market: Restrict the response to one market. Case-insensitive. This endpoint covers: `AU`, `CA`,
                `US`. Omit it to receive every market at once - the rows carry their own `market`, so one
                request is enough to chart all of them. An unrecognized value returns `400 invalidMarket`
                naming the accepted set.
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
            An ``OrtexResponse`` whose rows carry ``entityRef``, ``frequency``, ``market``, ``periodDate``,
            ``publishedAt``, ``publisher``, ``retrievedAt``, ``seriesName``, ``seriesSlug``, ``sourceName``,
            ``sourceOrganization``, ``sourceReportUrl``, ``sourceSlug``, ``sourceUrl``, ``unit``, ``value``,
            ``valueText``, ``valueType``.
        """
        return self._call(
            "GET",
            "bank_fundamentals/",
            params={
                "from_date": date_param(from_date),
                "to_date": date_param(to_date),
                "market": market,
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
        from_date: DateLike,
        to_date: DateLike,
        market: str | None = None,
        series: str | None = None,
        source: str | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """Capital expenditure by company.

        Quarterly capital expenditure as filed with the SEC, for the companies building AI capacity:
        Microsoft, Alphabet, Amazon, Meta and Oracle, and twelve companies read beside them (chip makers, GPU
        clouds, data center operators, and Apple, Tesla and IBM). Taken from the XBRL facts in each company's
        10-Q and 10-K.

        Cash capital expenditure understates a build-out that is partly leased, so the dataset also carries
        the finance lease assets added in the quarter and the two together - the figure Microsoft reports as
        capital expenditures including finance leases - wherever a company tags both.

        Every quarter is a discrete quarter. Companies file these lines cumulatively from the start of their
        fiscal year, and ORTEX differences consecutive year-to-date totals so that a fourth quarter is not a
        full year.

        ``GET /api/v11/enterprise/stock/{namespace}/{identifier}/altdata/capital_expenditure/``. Not charged.
        Plans: enterprise.

        Args:
            from_date: Inclusive start of the returned date window. Required - a missing value returns 400
                invalidDateRange. Also anchors instrument resolution: the instrument that owned the ticker at
                this date is the one the whole response describes. Format: YYYY-MM-DD.
            to_date: Inclusive end of the returned date window. Required - a missing value returns 400
                invalidDateRange. Format: YYYY-MM-DD.
            market: Restrict the response to one market. Case-insensitive. This endpoint covers: `US`. Omit it
                to receive every market at once - the rows carry their own `market`, so one request is enough
                to chart all of them. An unrecognized value returns `400 invalidMarket` naming the accepted
                set.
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
            An ``OrtexResponse`` whose rows carry ``entityRef``, ``frequency``, ``market``, ``periodDate``,
            ``publishedAt``, ``publisher``, ``retrievedAt``, ``seriesName``, ``seriesSlug``, ``sourceName``,
            ``sourceOrganization``, ``sourceReportUrl``, ``sourceSlug``, ``sourceUrl``, ``unit``, ``value``,
            ``valueText``, ``valueType``.
        """
        return self._call(
            "GET",
            "capital_expenditure/",
            params={
                "from_date": date_param(from_date),
                "to_date": date_param(to_date),
                "market": market,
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
        from_date: DateLike,
        to_date: DateLike,
        market: str | None = None,
        series: str | None = None,
        source: str | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """Captive finance loan books.

        The loan books of the finance companies behind General Motors, Ford, Toyota, Honda, Caterpillar,
        Deere, PACCAR and CNH, from the 10-Q and 10-K each finance arm files with the SEC in its own name
        because its bonds are registered there.

        The parent folds its finance arm into one segment line. The arm's own filing itemises the book:
        receivables 30 and 60 days past due, write-offs and recoveries, the provision, how much new lending it
        bought in the quarter, and the vehicles and equipment it owns on lease. That is where a carmaker's or
        an equipment maker's credit cycle shows first, in public, alongside the parent's own quarterly report.

        Each arm maps to its listed parent, so a request for GM returns GM Financial's book.

        ``GET /api/v11/enterprise/stock/{namespace}/{identifier}/altdata/captive_finance/``. Not charged.
        Plans: enterprise.

        Args:
            from_date: Inclusive start of the returned date window. Required - a missing value returns 400
                invalidDateRange. Also anchors instrument resolution: the instrument that owned the ticker at
                this date is the one the whole response describes. Format: YYYY-MM-DD.
            to_date: Inclusive end of the returned date window. Required - a missing value returns 400
                invalidDateRange. Format: YYYY-MM-DD.
            market: Restrict the response to one market. Case-insensitive. This endpoint covers: `US`. Omit it
                to receive every market at once - the rows carry their own `market`, so one request is enough
                to chart all of them. An unrecognized value returns `400 invalidMarket` naming the accepted
                set.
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
            An ``OrtexResponse`` whose rows carry ``entityRef``, ``frequency``, ``market``, ``periodDate``,
            ``publishedAt``, ``publisher``, ``retrievedAt``, ``seriesName``, ``seriesSlug``, ``sourceName``,
            ``sourceOrganization``, ``sourceReportUrl``, ``sourceSlug``, ``sourceUrl``, ``unit``, ``value``,
            ``valueText``, ``valueType``.
        """
        return self._call(
            "GET",
            "captive_finance/",
            params={
                "from_date": date_param(from_date),
                "to_date": date_param(to_date),
                "market": market,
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
        from_date: DateLike,
        to_date: DateLike,
        market: str | None = None,
        series: str | None = None,
        source: str | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """Clinical trial progress.

        Clinical trial progress for listed drug developers, taken from the public registry every sponsor is
        legally required to keep current. Status changes, phase, enrolment counts and - the one that moves a
        stock - the primary completion date, tracked as the sponsor edits it.

        A pharmaceutical company does not put out a press release when a trial slips. It quietly updates the
        completion date on the registry entry it is obliged to maintain, and the change is public the same
        day. The interesting event here is a date moving, not a trial existing: a primary completion date
        pushed out by six months is a readout pushed out by six months, and it is visible long before the
        guidance catches up.

        Trials map to the listed sponsor that runs them, so a request for one ticker returns every
        industry-sponsored trial ORTEX saw change for that company, plus the rolled-up counts of how many of
        its trials are active and how many are in phase 3 or later.

        ``GET /api/v11/enterprise/stock/{namespace}/{identifier}/altdata/clinical_trials/``. Not charged.
        Plans: enterprise.

        Args:
            from_date: Inclusive start of the returned date window. Required - a missing value returns 400
                invalidDateRange. Also anchors instrument resolution: the instrument that owned the ticker at
                this date is the one the whole response describes. Format: YYYY-MM-DD.
            to_date: Inclusive end of the returned date window. Required - a missing value returns 400
                invalidDateRange. Format: YYYY-MM-DD.
            market: Restrict the response to one market. Case-insensitive. This endpoint covers: `GLOBAL`.
                Omit it to receive every market at once - the rows carry their own `market`, so one request is
                enough to chart all of them. An unrecognized value returns `400 invalidMarket` naming the
                accepted set.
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
            An ``OrtexResponse`` whose rows carry ``entityRef``, ``frequency``, ``market``, ``periodDate``,
            ``publishedAt``, ``publisher``, ``retrievedAt``, ``seriesName``, ``seriesSlug``, ``sourceName``,
            ``sourceOrganization``, ``sourceReportUrl``, ``sourceSlug``, ``sourceUrl``, ``unit``, ``value``,
            ``valueText``, ``valueType``.
        """
        return self._call(
            "GET",
            "clinical_trials/",
            params={
                "from_date": date_param(from_date),
                "to_date": date_param(to_date),
                "market": market,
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
        from_date: DateLike,
        to_date: DateLike,
        market: str | None = None,
        series: str | None = None,
        source: str | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """Consumer financial complaints.

        Complaints US consumers filed with the Consumer Financial Protection Bureau about the largest listed
        card issuers, banks, credit bureaus, student-loan servicers and fintech lenders, counted per company
        per day, by product, with the share the company answered on time and the share still unanswered.

        Complaints are how customers say they were treated, and a sustained rise in one product - mortgage
        servicing at a bank, cards at an issuer, a payment app - tends to come before enforcement actions,
        remediation costs and lost customers rather than after them. The Bureau publishes each complaint
        within 15 days of receiving it, long before any company reports on conduct.

        Companies map from the name the Bureau files them under - often a bank subsidiary such as Citibank,
        N.A. - to the listed parent.

        ``GET /api/v11/enterprise/stock/{namespace}/{identifier}/altdata/consumer_complaints/``. Not charged.
        Plans: enterprise.

        Args:
            from_date: Inclusive start of the returned date window. Required - a missing value returns 400
                invalidDateRange. Also anchors instrument resolution: the instrument that owned the ticker at
                this date is the one the whole response describes. Format: YYYY-MM-DD.
            to_date: Inclusive end of the returned date window. Required - a missing value returns 400
                invalidDateRange. Format: YYYY-MM-DD.
            market: Restrict the response to one market. Case-insensitive. This endpoint covers: `US`. Omit it
                to receive every market at once - the rows carry their own `market`, so one request is enough
                to chart all of them. An unrecognized value returns `400 invalidMarket` naming the accepted
                set.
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
            An ``OrtexResponse`` whose rows carry ``entityRef``, ``frequency``, ``market``, ``periodDate``,
            ``publishedAt``, ``publisher``, ``retrievedAt``, ``seriesName``, ``seriesSlug``, ``sourceName``,
            ``sourceOrganization``, ``sourceReportUrl``, ``sourceSlug``, ``sourceUrl``, ``unit``, ``value``,
            ``valueText``, ``valueType``.
        """
        return self._call(
            "GET",
            "consumer_complaints/",
            params={
                "from_date": date_param(from_date),
                "to_date": date_param(to_date),
                "market": market,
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
        from_date: DateLike,
        to_date: DateLike,
        market: str | None = None,
        series: str | None = None,
        source: str | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """Consumer credit performance.

        Credit-card and auto-loan performance for the large US lenders, reported monthly by the securitisation
        trusts they fund those loans through. Delinquencies, charge-offs, payment rates, portfolio yield and
        excess spread - measured on the actual loan book, and filed with the SEC roughly six weeks before the
        lender's own earnings.

        A bank does not pre-announce a bad quarter. Its card trust files a Form 10-D every month regardless,
        because the bondholders require it, and that filing states what the receivables actually did. Consumer
        credit deteriorates in the trust data first, in public, on a monthly clock - while the issuer is still
        a quarter away from having to talk about it.

        Trusts map to the sponsoring lender, so a request for one ticker returns every trust ORTEX attributes
        to it. This is the dataset behind most credit-normalisation calls, and it is free, structured and
        public - it has simply never been collected, mapped to tickers and served.

        ``GET /api/v11/enterprise/stock/{namespace}/{identifier}/altdata/consumer_credit/``. Not charged.
        Plans: enterprise.

        Args:
            from_date: Inclusive start of the returned date window. Required - a missing value returns 400
                invalidDateRange. Also anchors instrument resolution: the instrument that owned the ticker at
                this date is the one the whole response describes. Format: YYYY-MM-DD.
            to_date: Inclusive end of the returned date window. Required - a missing value returns 400
                invalidDateRange. Format: YYYY-MM-DD.
            market: Restrict the response to one market. Case-insensitive. This endpoint covers: `US`. Omit it
                to receive every market at once - the rows carry their own `market`, so one request is enough
                to chart all of them. An unrecognized value returns `400 invalidMarket` naming the accepted
                set.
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
            An ``OrtexResponse`` whose rows carry ``entityRef``, ``frequency``, ``market``, ``periodDate``,
            ``publishedAt``, ``publisher``, ``retrievedAt``, ``seriesName``, ``seriesSlug``, ``sourceName``,
            ``sourceOrganization``, ``sourceReportUrl``, ``sourceSlug``, ``sourceUrl``, ``unit``, ``value``,
            ``valueText``, ``valueType``.
        """
        return self._call(
            "GET",
            "consumer_credit/",
            params={
                "from_date": date_param(from_date),
                "to_date": date_param(to_date),
                "market": market,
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
        from_date: DateLike,
        to_date: DateLike,
        market: str | None = None,
        series: str | None = None,
        source: str | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """US defense contract announcements and arms sale notifications.

        What the US government announced for each defense contractor, the day it was announced: the Pentagon's
        daily list of contracts worth $7.5 million or more, and the Defense Security Cooperation Agency's
        notifications to Congress of proposed foreign arms sales that name the company as principal
        contractor.

        Both arrive well before the money does. The Pentagon's own contract records reach the federal spending
        ledger 90 days after the award, and a foreign sale is notified a year or more before a contract is
        placed, so this is the earliest official read on new business for the defense primes, shipbuilders and
        government services firms.

        ``GET /api/v11/enterprise/stock/{namespace}/{identifier}/altdata/defense_awards/``. Not charged.
        Plans: enterprise.

        Args:
            from_date: Inclusive start of the returned date window. Required - a missing value returns 400
                invalidDateRange. Also anchors instrument resolution: the instrument that owned the ticker at
                this date is the one the whole response describes. Format: YYYY-MM-DD.
            to_date: Inclusive end of the returned date window. Required - a missing value returns 400
                invalidDateRange. Format: YYYY-MM-DD.
            market: Restrict the response to one market. Case-insensitive. This endpoint covers: `US`. Omit it
                to receive every market at once - the rows carry their own `market`, so one request is enough
                to chart all of them. An unrecognized value returns `400 invalidMarket` naming the accepted
                set.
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
            An ``OrtexResponse`` whose rows carry ``entityRef``, ``frequency``, ``market``, ``periodDate``,
            ``publishedAt``, ``publisher``, ``retrievedAt``, ``seriesName``, ``seriesSlug``, ``sourceName``,
            ``sourceOrganization``, ``sourceReportUrl``, ``sourceSlug``, ``sourceUrl``, ``unit``, ``value``,
            ``valueText``, ``valueType``.
        """
        return self._call(
            "GET",
            "defense_awards/",
            params={
                "from_date": date_param(from_date),
                "to_date": date_param(to_date),
                "market": market,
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
        from_date: DateLike,
        to_date: DateLike,
        market: str | None = None,
        series: str | None = None,
        source: str | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """Shelf registrations, prospectus supplements and at-the-market programs.

        The SEC filings a US company makes before it can sell new shares, and the position they leave it in,
        one reading per company, kind and day: shelf registrations (Forms S-3 and F-3, and the automatic
        S-3ASR and F-3ASR of the largest issuers), the SEC declaring a shelf effective, prospectus supplements
        filed under Rule 424(b) to sell from it, and at-the-market programs, through which a company sells
        shares into the market a few at a time through a broker acting as its sales agent.

        Two series carry the standing state: ``shelf_open`` (the company's open shelves: effective, less than
        three years old and not replaced) and ``atm_prospectus_on_file``. Each is a weekly reading, on the
        last trading day of each week while it holds, plus a reading on the trading day it starts or changes
        and a single 0 on the day it stops holding.

        ``GET /api/v11/enterprise/stock/{namespace}/{identifier}/altdata/dilution_filings/``. Not charged.
        Plans: enterprise.

        Args:
            from_date: Inclusive start of the returned date window. Required - a missing value returns 400
                invalidDateRange. Also anchors instrument resolution: the instrument that owned the ticker at
                this date is the one the whole response describes. Format: YYYY-MM-DD.
            to_date: Inclusive end of the returned date window. Required - a missing value returns 400
                invalidDateRange. Format: YYYY-MM-DD.
            market: Restrict the response to one market. Case-insensitive. This endpoint covers: `US`. Omit it
                to receive every market at once - the rows carry their own `market`, so one request is enough
                to chart all of them. An unrecognized value returns `400 invalidMarket` naming the accepted
                set.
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
            An ``OrtexResponse`` whose rows carry ``entityRef``, ``frequency``, ``market``, ``periodDate``,
            ``publishedAt``, ``publisher``, ``retrievedAt``, ``seriesName``, ``seriesSlug``, ``sourceName``,
            ``sourceOrganization``, ``sourceReportUrl``, ``sourceSlug``, ``sourceUrl``, ``unit``, ``value``,
            ``valueText``, ``valueType``.
        """
        return self._call(
            "GET",
            "dilution_filings/",
            params={
                "from_date": date_param(from_date),
                "to_date": date_param(to_date),
                "market": market,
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
        from_date: DateLike,
        to_date: DateLike,
        market: str | None = None,
        series: str | None = None,
        source: str | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """Generic drug acquisition prices by manufacturer.

        What US pharmacies pay for generic medicines, week by week, grouped by the company that makes them,
        from the National Average Drug Acquisition Cost survey the Centers for Medicare & Medicaid Services
        run across retail pharmacies: the median move in a manufacturer's generic prices against the week
        before, how many of its prices rose and how many fell, and how many of its products were priced.

        Generic price deflation is the number that drives guidance cuts at Teva, Viatris, Sandoz and the
        Indian exporters, and here it is per manufacturer, weekly, from the buyer's side of the counter rather
        than the seller's. A manufacturer whose median keeps falling faster than the market index is losing
        pricing power on its portfolio months before it says so; a week with more increases than decreases is
        a shortage, or a supplier leaving a molecule.

        The all-manufacturer index the same survey produces is served by the market-level drug_prices
        endpoint, so a company's reading can be set against the market's for the same week.

        ``GET /api/v11/enterprise/stock/{namespace}/{identifier}/altdata/drug_prices/``. Not charged. Plans:
        enterprise.

        Args:
            from_date: Inclusive start of the returned date window. Required - a missing value returns 400
                invalidDateRange. Also anchors instrument resolution: the instrument that owned the ticker at
                this date is the one the whole response describes. Format: YYYY-MM-DD.
            to_date: Inclusive end of the returned date window. Required - a missing value returns 400
                invalidDateRange. Format: YYYY-MM-DD.
            market: Restrict the response to one market. Case-insensitive. This endpoint covers: `US`. Omit it
                to receive every market at once - the rows carry their own `market`, so one request is enough
                to chart all of them. An unrecognized value returns `400 invalidMarket` naming the accepted
                set.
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
            An ``OrtexResponse`` whose rows carry ``entityRef``, ``frequency``, ``market``, ``periodDate``,
            ``publishedAt``, ``publisher``, ``retrievedAt``, ``seriesName``, ``seriesSlug``, ``sourceName``,
            ``sourceOrganization``, ``sourceReportUrl``, ``sourceSlug``, ``sourceUrl``, ``unit``, ``value``,
            ``valueText``, ``valueType``.
        """
        return self._call(
            "GET",
            "drug_prices/",
            params={
                "from_date": date_param(from_date),
                "to_date": date_param(to_date),
                "market": market,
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
        from_date: DateLike,
        to_date: DateLike,
        market: str | None = None,
        series: str | None = None,
        source: str | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """Electricity retail connections and market share by retailer.

        Every New Zealand electricity retailer's metered connections at month end and its share of the
        national total, at parent-company level, from the Electricity Authority's market information reports.

        Retail connection share is the central argument about New Zealand's four listed gentailers, Mercury,
        Genesis Energy, Contact Energy and Meridian Energy, and the Authority publishes it weeks before any of
        them reports a half.

        Each share is recomputed from the counts and checked against the share the Authority prints beside it,
        so a published value is one that reconciles.

        For Japan, the electricity each retail business supplied each month and the national total, from the
        Electric Power Survey of the Agency for Natural Resources and Energy: TEPCO's, Kansai's and Chubu's
        retail arms against Tokyo Gas, Osaka Gas, ENEOS and the telecom groups' retailers.

        ``GET /api/v11/enterprise/stock/{namespace}/{identifier}/altdata/electricity_retail_share/``. Not
        charged. Plans: enterprise.

        Args:
            from_date: Inclusive start of the returned date window. Required - a missing value returns 400
                invalidDateRange. Also anchors instrument resolution: the instrument that owned the ticker at
                this date is the one the whole response describes. Format: YYYY-MM-DD.
            to_date: Inclusive end of the returned date window. Required - a missing value returns 400
                invalidDateRange. Format: YYYY-MM-DD.
            market: Restrict the response to one market. Case-insensitive. This endpoint covers: `JP`, `NZ`.
                Omit it to receive every market at once - the rows carry their own `market`, so one request is
                enough to chart all of them. An unrecognized value returns `400 invalidMarket` naming the
                accepted set.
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
            An ``OrtexResponse`` whose rows carry ``entityRef``, ``frequency``, ``market``, ``periodDate``,
            ``publishedAt``, ``publisher``, ``retrievedAt``, ``seriesName``, ``seriesSlug``, ``sourceName``,
            ``sourceOrganization``, ``sourceReportUrl``, ``sourceSlug``, ``sourceUrl``, ``unit``, ``value``,
            ``valueText``, ``valueType``.
        """
        return self._call(
            "GET",
            "electricity_retail_share/",
            params={
                "from_date": date_param(from_date),
                "to_date": date_param(to_date),
                "market": market,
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
        from_date: DateLike,
        to_date: DateLike,
        market: str | None = None,
        series: str | None = None,
        source: str | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """Retail electricity sales, revenue and customers by utility.

        What each US investor-owned electric utility sold to its own customers each month: megawatt-hours,
        revenue and customer counts for residential, commercial and industrial customers and in total, from
        the Energy Information Administration's monthly Form EIA-861M.

        A regulated utility's quarter is volumes times rates, and the volumes are here about eight weeks after
        each month ends: Florida Power & Light's September megawatt-hours are published in late November,
        against a fourth-quarter report in late January. Customer counts show service-territory growth, and in
        a state without retail choice commercial and industrial megawatt-hours show new large load, data
        centers included.

        Request it for one listing and you get every operating utility ORTEX attributes to that parent, each
        row naming the utility by its EIA number, so Duke Energy returns its Carolinas, Progress, Florida and
        Indiana utilities separately.

        ``GET /api/v11/enterprise/stock/{namespace}/{identifier}/altdata/electricity_sales/``. Not charged.
        Plans: enterprise.

        Args:
            from_date: Inclusive start of the returned date window. Required - a missing value returns 400
                invalidDateRange. Also anchors instrument resolution: the instrument that owned the ticker at
                this date is the one the whole response describes. Format: YYYY-MM-DD.
            to_date: Inclusive end of the returned date window. Required - a missing value returns 400
                invalidDateRange. Format: YYYY-MM-DD.
            market: Restrict the response to one market. Case-insensitive. This endpoint covers: `US`. Omit it
                to receive every market at once - the rows carry their own `market`, so one request is enough
                to chart all of them. An unrecognized value returns `400 invalidMarket` naming the accepted
                set.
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
            An ``OrtexResponse`` whose rows carry ``entityRef``, ``frequency``, ``market``, ``periodDate``,
            ``publishedAt``, ``publisher``, ``retrievedAt``, ``seriesName``, ``seriesSlug``, ``sourceName``,
            ``sourceOrganization``, ``sourceReportUrl``, ``sourceSlug``, ``sourceUrl``, ``unit``, ``value``,
            ``valueText``, ``valueType``.
        """
        return self._call(
            "GET",
            "electricity_sales/",
            params={
                "from_date": date_param(from_date),
                "to_date": date_param(to_date),
                "market": market,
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
        from_date: DateLike,
        to_date: DateLike,
        market: str | None = None,
        series: str | None = None,
        source: str | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """FDA complete response letters, warning letters and first generics.

        Regulatory events that happen to a named drug company on a named day, from the US Food and Drug
        Administration: Complete Response Letters refusing to approve an application as filed, warning letters
        about how a plant is run, and first generic approvals against a brand-name medicine, with the brand's
        exposure recorded against the company that loses exclusivity.

        A Complete Response Letter is the hardest single negative event a drug developer can receive, and
        until the FDA began publishing them in 2025 the only account of one was the sponsor's own press
        release. A warning letter precedes import alerts and delayed approvals at the named site. A first
        generic is the day a brand's US revenue starts to erode.

        Each reading is an event count on its date for the company named, so a request for one ticker is that
        company's regulatory history in a single call.

        ``GET /api/v11/enterprise/stock/{namespace}/{identifier}/altdata/fda_regulatory_events/``. Not
        charged. Plans: enterprise.

        Args:
            from_date: Inclusive start of the returned date window. Required - a missing value returns 400
                invalidDateRange. Also anchors instrument resolution: the instrument that owned the ticker at
                this date is the one the whole response describes. Format: YYYY-MM-DD.
            to_date: Inclusive end of the returned date window. Required - a missing value returns 400
                invalidDateRange. Format: YYYY-MM-DD.
            market: Restrict the response to one market. Case-insensitive. This endpoint covers: `US`. Omit it
                to receive every market at once - the rows carry their own `market`, so one request is enough
                to chart all of them. An unrecognized value returns `400 invalidMarket` naming the accepted
                set.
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
            An ``OrtexResponse`` whose rows carry ``entityRef``, ``frequency``, ``market``, ``periodDate``,
            ``publishedAt``, ``publisher``, ``retrievedAt``, ``seriesName``, ``seriesSlug``, ``sourceName``,
            ``sourceOrganization``, ``sourceReportUrl``, ``sourceSlug``, ``sourceUrl``, ``unit``, ``value``,
            ``valueText``, ``valueType``.
        """
        return self._call(
            "GET",
            "fda_regulatory_events/",
            params={
                "from_date": date_param(from_date),
                "to_date": date_param(to_date),
                "market": market,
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
        from_date: DateLike,
        to_date: DateLike,
        market: str | None = None,
        series: str | None = None,
        source: str | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """US federal contract and grant awards.

        Federal money obligated to each corporate group every day, from USAspending.gov: net contract
        obligations and the number of new contracts, and separately net grant obligations and the number of
        new grants, summed across every subsidiary the government records under the same parent.

        An obligation is the government committing money to a contractor, which the contractor books as
        revenue as it performs. This is backlog arriving, weeks to a quarter before the company reports it,
        for defence primes, government IT and services firms, government health contractors and federal
        construction names.

        ``GET /api/v11/enterprise/stock/{namespace}/{identifier}/altdata/federal_awards/``. Not charged.
        Plans: enterprise.

        Args:
            from_date: Inclusive start of the returned date window. Required - a missing value returns 400
                invalidDateRange. Also anchors instrument resolution: the instrument that owned the ticker at
                this date is the one the whole response describes. Format: YYYY-MM-DD.
            to_date: Inclusive end of the returned date window. Required - a missing value returns 400
                invalidDateRange. Format: YYYY-MM-DD.
            market: Restrict the response to one market. Case-insensitive. This endpoint covers: `US`. Omit it
                to receive every market at once - the rows carry their own `market`, so one request is enough
                to chart all of them. An unrecognized value returns `400 invalidMarket` naming the accepted
                set.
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
            An ``OrtexResponse`` whose rows carry ``entityRef``, ``frequency``, ``market``, ``periodDate``,
            ``publishedAt``, ``publisher``, ``retrievedAt``, ``seriesName``, ``seriesSlug``, ``sourceName``,
            ``sourceOrganization``, ``sourceReportUrl``, ``sourceSlug``, ``sourceUrl``, ``unit``, ``value``,
            ``valueText``, ``valueType``.
        """
        return self._call(
            "GET",
            "federal_awards/",
            params={
                "from_date": date_param(from_date),
                "to_date": date_param(to_date),
                "market": market,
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
        from_date: DateLike,
        to_date: DateLike,
        market: str | None = None,
        series: str | None = None,
        source: str | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """Late filings, SEC comment letters, delistings and red-flag 8-Ks.

        The filings a US company would rather not make, one reading per company, kind and day: notices that an
        annual or quarterly report will be late (Form 12b-25, NT 10-K and NT 10-Q), letters from the SEC's
        reviewers and the company's replies, exchange notices removing its shares from listing (Form 25-NSE),
        and 8-Ks reporting an auditor change, financial statements that can no longer be relied on, a
        listing-standard notice, an accelerated debt obligation, an impairment, a cyber incident or a
        bankruptcy.

        A late-filing notice is the cleanest single warning in the set: companies that cannot file on time
        restate, and lose their listing, far more often than their peers, and the notice is public the day the
        deadline is missed.

        ``GET /api/v11/enterprise/stock/{namespace}/{identifier}/altdata/filing_red_flags/``. Not charged.
        Plans: enterprise.

        Args:
            from_date: Inclusive start of the returned date window. Required - a missing value returns 400
                invalidDateRange. Also anchors instrument resolution: the instrument that owned the ticker at
                this date is the one the whole response describes. Format: YYYY-MM-DD.
            to_date: Inclusive end of the returned date window. Required - a missing value returns 400
                invalidDateRange. Format: YYYY-MM-DD.
            market: Restrict the response to one market. Case-insensitive. This endpoint covers: `US`. Omit it
                to receive every market at once - the rows carry their own `market`, so one request is enough
                to chart all of them. An unrecognized value returns `400 invalidMarket` naming the accepted
                set.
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
            An ``OrtexResponse`` whose rows carry ``entityRef``, ``frequency``, ``market``, ``periodDate``,
            ``publishedAt``, ``publisher``, ``retrievedAt``, ``seriesName``, ``seriesSlug``, ``sourceName``,
            ``sourceOrganization``, ``sourceReportUrl``, ``sourceSlug``, ``sourceUrl``, ``unit``, ``value``,
            ``valueText``, ``valueType``.
        """
        return self._call(
            "GET",
            "filing_red_flags/",
            params={
                "from_date": date_param(from_date),
                "to_date": date_param(to_date),
                "market": market,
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
        from_date: DateLike,
        to_date: DateLike,
        market: str | None = None,
        series: str | None = None,
        source: str | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """Futures broker capital and customer funds.

        What each registered US futures commission merchant holds, monthly, from the Commodity Futures Trading
        Commission: adjusted net capital and the excess over the regulatory minimum, customers' assets in
        segregation and the excess above what is required, the Part 30 secured amount for foreign futures, and
        cleared-swap customer collateral.

        Customers' assets in segregation is client money sitting in a broker's futures business, so this is a
        monthly, firm-level read on client balances at Interactive Brokers, Schwab's futures arm, StoneX and
        Marex weeks before any of them files a 10-Q.

        Excess net capital is the cushion over the regulatory minimum, and it is where a firm under strain
        shows first.

        ``GET /api/v11/enterprise/stock/{namespace}/{identifier}/altdata/futures_broker_financials/``. Not
        charged. Plans: enterprise.

        Args:
            from_date: Inclusive start of the returned date window. Required - a missing value returns 400
                invalidDateRange. Also anchors instrument resolution: the instrument that owned the ticker at
                this date is the one the whole response describes. Format: YYYY-MM-DD.
            to_date: Inclusive end of the returned date window. Required - a missing value returns 400
                invalidDateRange. Format: YYYY-MM-DD.
            market: Restrict the response to one market. Case-insensitive. This endpoint covers: `US`. Omit it
                to receive every market at once - the rows carry their own `market`, so one request is enough
                to chart all of them. An unrecognized value returns `400 invalidMarket` naming the accepted
                set.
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
            An ``OrtexResponse`` whose rows carry ``entityRef``, ``frequency``, ``market``, ``periodDate``,
            ``publishedAt``, ``publisher``, ``retrievedAt``, ``seriesName``, ``seriesSlug``, ``sourceName``,
            ``sourceOrganization``, ``sourceReportUrl``, ``sourceSlug``, ``sourceUrl``, ``unit``, ``value``,
            ``valueText``, ``valueType``.
        """
        return self._call(
            "GET",
            "futures_broker_financials/",
            params={
                "from_date": date_param(from_date),
                "to_date": date_param(to_date),
                "market": market,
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
        from_date: DateLike,
        to_date: DateLike,
        market: str | None = None,
        series: str | None = None,
        source: str | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """Online game license approvals by operator.

        Every online game approved for sale in mainland China, counted per operating company and per approval
        batch, from the National Press and Publication Administration's monthly approval lists. Domestic and
        imported titles are counted separately.

        An approval number is the legal prerequisite to monetize a game in China, so an operator's approvals
        are its launch pipeline: whether Tencent, NetEase, Bilibili or 37 Interactive had titles in this
        month's batch is public on the day the list is posted, quarters before any launch reaches revenue.

        Each batch's national count is the number of titles on the regulator's list, and a list is only read
        when its own row numbering runs without a gap.

        ``GET /api/v11/enterprise/stock/{namespace}/{identifier}/altdata/game_licenses/``. Not charged. Plans:
        enterprise.

        Args:
            from_date: Inclusive start of the returned date window. Required - a missing value returns 400
                invalidDateRange. Also anchors instrument resolution: the instrument that owned the ticker at
                this date is the one the whole response describes. Format: YYYY-MM-DD.
            to_date: Inclusive end of the returned date window. Required - a missing value returns 400
                invalidDateRange. Format: YYYY-MM-DD.
            market: Restrict the response to one market. Case-insensitive. This endpoint covers: `CN`. Omit it
                to receive every market at once - the rows carry their own `market`, so one request is enough
                to chart all of them. An unrecognized value returns `400 invalidMarket` naming the accepted
                set.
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
            An ``OrtexResponse`` whose rows carry ``entityRef``, ``frequency``, ``market``, ``periodDate``,
            ``publishedAt``, ``publisher``, ``retrievedAt``, ``seriesName``, ``seriesSlug``, ``sourceName``,
            ``sourceOrganization``, ``sourceReportUrl``, ``sourceSlug``, ``sourceUrl``, ``unit``, ``value``,
            ``valueText``, ``valueType``.
        """
        return self._call(
            "GET",
            "game_licenses/",
            params={
                "from_date": date_param(from_date),
                "to_date": date_param(to_date),
                "market": market,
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
        from_date: DateLike,
        to_date: DateLike,
        market: str | None = None,
        series: str | None = None,
        source: str | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """US sports betting and online casino revenue by operator.

        What each online sportsbook and online casino took from players, state by state, as the state
        regulators publish it: New Jersey's internet gaming win and online sportsbook revenue by brand, New
        York's weekly mobile sports handle and gross gaming revenue by operator, and Massachusetts's handle,
        revenue and taxable revenue by operator. Pennsylvania publishes by casino licence, not by brand, so
        its rows are served only by the market-level gaming_revenue endpoint (see coverage).

        A regulator prints these two to six weeks after the month, and New York every week, so DraftKings' and
        FanDuel's share of the two largest online states is public a quarter before either company's revenue
        line is. A brand maps to its listed parent: BetMGM to MGM Resorts and Entain in equal halves, FanDuel
        to Flutter, Caesars Sportsbook to Caesars; Fanatics, bet365 and Hard Rock have no listed parent and
        are left in the file under their own names.

        Request it for one listing and you get every state ORTEX counts that operator in, each row naming its
        own state in ``market`` (``US-NJ``, ``US-NY``, ``US-MA``) and the brand in ``entityRef``.

        ``GET /api/v11/enterprise/stock/{namespace}/{identifier}/altdata/gaming_revenue/``. Not charged.
        Plans: enterprise.

        Args:
            from_date: Inclusive start of the returned date window. Required - a missing value returns 400
                invalidDateRange. Also anchors instrument resolution: the instrument that owned the ticker at
                this date is the one the whole response describes. Format: YYYY-MM-DD.
            to_date: Inclusive end of the returned date window. Required - a missing value returns 400
                invalidDateRange. Format: YYYY-MM-DD.
            market: Restrict the response to one market. Case-insensitive. This endpoint covers: `US-MA`,
                `US-NJ`, `US-NY`, `US-PA`. Omit it to receive every market at once - the rows carry their own
                `market`, so one request is enough to chart all of them. An unrecognized value returns `400
                invalidMarket` naming the accepted set.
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
            An ``OrtexResponse`` whose rows carry ``entityRef``, ``frequency``, ``market``, ``periodDate``,
            ``publishedAt``, ``publisher``, ``retrievedAt``, ``seriesName``, ``seriesSlug``, ``sourceName``,
            ``sourceOrganization``, ``sourceReportUrl``, ``sourceSlug``, ``sourceUrl``, ``unit``, ``value``,
            ``valueText``, ``valueType``.
        """
        return self._call(
            "GET",
            "gaming_revenue/",
            params={
                "from_date": date_param(from_date),
                "to_date": date_param(to_date),
                "market": market,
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
        from_date: DateLike,
        to_date: DateLike,
        market: str | None = None,
        series: str | None = None,
        source: str | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """Shareholder counts by holding size.

        Weekly shareholder distribution for every Taiwanese listed share: how many accounts hold it, how many
        hold fewer than 50 lots (50,000 shares) and what share of the stock they own, and how many hold over
        400 and over 1,000 lots and what share those large holders own.

        It is the clearest public read on who is buying a Taiwanese stock. Accounts are counted once per
        holder, so a rising small-holder count is more people, not more trades: small holders adding while the
        price falls is retail buying the dip, and large holders adding week after week is accumulation.

        ``GET /api/v11/enterprise/stock/{namespace}/{identifier}/altdata/holder_distribution/``. Not charged.
        Plans: enterprise.

        Args:
            from_date: Inclusive start of the returned date window. Required - a missing value returns 400
                invalidDateRange. Also anchors instrument resolution: the instrument that owned the ticker at
                this date is the one the whole response describes. Format: YYYY-MM-DD.
            to_date: Inclusive end of the returned date window. Required - a missing value returns 400
                invalidDateRange. Format: YYYY-MM-DD.
            market: Restrict the response to one market. Case-insensitive. This endpoint covers: `TW`. Omit it
                to receive every market at once - the rows carry their own `market`, so one request is enough
                to chart all of them. An unrecognized value returns `400 invalidMarket` naming the accepted
                set.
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
            An ``OrtexResponse`` whose rows carry ``entityRef``, ``frequency``, ``market``, ``periodDate``,
            ``publishedAt``, ``publisher``, ``retrievedAt``, ``seriesName``, ``seriesSlug``, ``sourceName``,
            ``sourceOrganization``, ``sourceReportUrl``, ``sourceSlug``, ``sourceUrl``, ``unit``, ``value``,
            ``valueText``, ``valueType``.
        """
        return self._call(
            "GET",
            "holder_distribution/",
            params={
                "from_date": date_param(from_date),
                "to_date": date_param(to_date),
                "market": market,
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
        from_date: DateLike,
        to_date: DateLike,
        market: str | None = None,
        series: str | None = None,
        source: str | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """Insider buying and selling clusters.

        The days on which two or more officers or directors of a US company had bought its shares, or sold
        them, within the previous 30 days: how many people, how many dollars, who they are, and whether any
        buyer is buying the company for the first time in four years.

        Several insiders spending their own money in the same few weeks is the insider pattern the research
        rates most highly, and it is rarer than a single large purchase. When UnitedHealth's shares fell in
        May 2025, five insiders bought between 14 and 16 May, the chief executive alone for $25.0m: this
        endpoint reads 2 insiders on the 14th, 3 on the 15th and 5, for $31.6m, on the 16th.

        ``GET /api/v11/enterprise/stock/{namespace}/{identifier}/altdata/insider_clusters/``. Not charged.
        Plans: enterprise.

        Args:
            from_date: Inclusive start of the returned date window. Required - a missing value returns 400
                invalidDateRange. Also anchors instrument resolution: the instrument that owned the ticker at
                this date is the one the whole response describes. Format: YYYY-MM-DD.
            to_date: Inclusive end of the returned date window. Required - a missing value returns 400
                invalidDateRange. Format: YYYY-MM-DD.
            market: Restrict the response to one market. Case-insensitive. This endpoint covers: `US`. Omit it
                to receive every market at once - the rows carry their own `market`, so one request is enough
                to chart all of them. An unrecognized value returns `400 invalidMarket` naming the accepted
                set.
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
            An ``OrtexResponse`` whose rows carry ``entityRef``, ``frequency``, ``market``, ``periodDate``,
            ``publishedAt``, ``publisher``, ``retrievedAt``, ``seriesName``, ``seriesSlug``, ``sourceName``,
            ``sourceOrganization``, ``sourceReportUrl``, ``sourceSlug``, ``sourceUrl``, ``unit``, ``value``,
            ``valueText``, ``valueType``.
        """
        return self._call(
            "GET",
            "insider_clusters/",
            params={
                "from_date": date_param(from_date),
                "to_date": date_param(to_date),
                "market": market,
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
        from_date: DateLike,
        to_date: DateLike,
        market: str | None = None,
        series: str | None = None,
        source: str | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """Insurance premiums by insurer.

        Monthly premium written by every insurer licensed in India, from the regulator's own two statements:
        first-year premium, policies sold, lives covered and sum assured for the life insurers, and gross
        direct premium for the general, health and specialized insurers, each with its year-to-date market
        share.

        It is the whole listed Indian insurance sector's top line, a month at a time, seven to seventeen days
        after the month closes. HDFC Life, SBI Life, ICICI Prudential, ICICI Lombard, Star Health and New
        India Assurance report quarterly; the Insurance Regulatory and Development Authority of India
        publishes their months in between.

        The industry total is stored beside the insurers, so a company's growth can be read against the
        market's in the same call.

        ``GET /api/v11/enterprise/stock/{namespace}/{identifier}/altdata/insurance_premiums/``. Not charged.
        Plans: enterprise.

        Args:
            from_date: Inclusive start of the returned date window. Required - a missing value returns 400
                invalidDateRange. Also anchors instrument resolution: the instrument that owned the ticker at
                this date is the one the whole response describes. Format: YYYY-MM-DD.
            to_date: Inclusive end of the returned date window. Required - a missing value returns 400
                invalidDateRange. Format: YYYY-MM-DD.
            market: Restrict the response to one market. Case-insensitive. This endpoint covers: `IN`. Omit it
                to receive every market at once - the rows carry their own `market`, so one request is enough
                to chart all of them. An unrecognized value returns `400 invalidMarket` naming the accepted
                set.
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
            An ``OrtexResponse`` whose rows carry ``entityRef``, ``frequency``, ``market``, ``periodDate``,
            ``publishedAt``, ``publisher``, ``retrievedAt``, ``seriesName``, ``seriesSlug``, ``sourceName``,
            ``sourceOrganization``, ``sourceReportUrl``, ``sourceSlug``, ``sourceUrl``, ``unit``, ``value``,
            ``valueText``, ``valueType``.
        """
        return self._call(
            "GET",
            "insurance_premiums/",
            params={
                "from_date": date_param(from_date),
                "to_date": date_param(to_date),
                "market": market,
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
        from_date: DateLike,
        to_date: DateLike,
        market: str | None = None,
        series: str | None = None,
        source: str | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """WARN Act layoff and plant-closure notices.

        Advance notices of mass layoffs and plant closures that US employers must file with a state workforce
        agency under the federal WARN Act: how many notices a company filed on a date, and how many employees
        they cover, with the site, whether it is a closure or a layoff, and the date the cuts take effect.

        A WARN notice is filed at least 60 days before the jobs go, so it arrives ahead of the layoff itself,
        the unemployment claims that follow and usually any mention on an earnings call. No federal database
        of these notices exists; each state publishes its own.

        Readings are kept per state, in ``entityRef`` as the state code and the employer's name as the state
        wrote it, so a company filing in two states on one day keeps both.

        ``GET /api/v11/enterprise/stock/{namespace}/{identifier}/altdata/layoff_notices/``. Not charged.
        Plans: enterprise.

        Args:
            from_date: Inclusive start of the returned date window. Required - a missing value returns 400
                invalidDateRange. Also anchors instrument resolution: the instrument that owned the ticker at
                this date is the one the whole response describes. Format: YYYY-MM-DD.
            to_date: Inclusive end of the returned date window. Required - a missing value returns 400
                invalidDateRange. Format: YYYY-MM-DD.
            market: Restrict the response to one market. Case-insensitive. This endpoint covers: `US`. Omit it
                to receive every market at once - the rows carry their own `market`, so one request is enough
                to chart all of them. An unrecognized value returns `400 invalidMarket` naming the accepted
                set.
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
            An ``OrtexResponse`` whose rows carry ``entityRef``, ``frequency``, ``market``, ``periodDate``,
            ``publishedAt``, ``publisher``, ``retrievedAt``, ``seriesName``, ``seriesSlug``, ``sourceName``,
            ``sourceOrganization``, ``sourceReportUrl``, ``sourceSlug``, ``sourceUrl``, ``unit``, ``value``,
            ``valueText``, ``valueType``.
        """
        return self._call(
            "GET",
            "layoff_notices/",
            params={
                "from_date": date_param(from_date),
                "to_date": date_param(to_date),
                "market": market,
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
        from_date: DateLike,
        to_date: DateLike,
        market: str | None = None,
        series: str | None = None,
        source: str | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """Listing risk: exchange deficiency lists, trading halts and ORTEX listing status.

        Where a US-listed security stands on the road to delisting. A company that falls below its exchange's
        continued-listing standards is notified and then listed publicly by Nasdaq or NYSE until it cures the
        deficiency or is removed; along the way its shares may be halted by the exchange or the SEC. This
        dataset holds each step: the deficiency notices by kind, the trading halts by kind, and ORTEX's
        combined listing status and event timeline for the security.

        It is the reverse-split and delisting watchlist. A share-price deficiency starts a clock that most
        companies stop with a reverse split, and a regulatory halt that runs for weeks usually ends in a Form
        25. A halt is here within minutes of being called. A deficiency usually reaches the company's own 8-K
        first: Item 3.01 is due within four business days of the notice, and Nasdaq lists a company five
        business days after it. What the lists add is the state day by day: who is still deficient, in what
        and for how long. Neither exchange keeps a history of its list, so that state exists only from the day
        ORTEX began capturing it.

        Start with ``listing_status``: 1 on a non-compliance list, 2 under an unresumed regulatory halt, 3
        delisting notice filed by the exchange, with ``valueText`` stating every condition that holds.
        ``listing_risk_events`` is the timeline across the exchange lists, the halt feed and the company's SEC
        filings.

        ``GET /api/v11/enterprise/stock/{namespace}/{identifier}/altdata/listing_risk/``. Not charged. Plans:
        enterprise.

        Args:
            from_date: Inclusive start of the returned date window. Required - a missing value returns 400
                invalidDateRange. Also anchors instrument resolution: the instrument that owned the ticker at
                this date is the one the whole response describes. Format: YYYY-MM-DD.
            to_date: Inclusive end of the returned date window. Required - a missing value returns 400
                invalidDateRange. Format: YYYY-MM-DD.
            market: Restrict the response to one market. Case-insensitive. This endpoint covers: `US`. Omit it
                to receive every market at once - the rows carry their own `market`, so one request is enough
                to chart all of them. An unrecognized value returns `400 invalidMarket` naming the accepted
                set.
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
            An ``OrtexResponse`` whose rows carry ``entityRef``, ``frequency``, ``market``, ``periodDate``,
            ``publishedAt``, ``publisher``, ``retrievedAt``, ``seriesName``, ``seriesSlug``, ``sourceName``,
            ``sourceOrganization``, ``sourceReportUrl``, ``sourceSlug``, ``sourceUrl``, ``unit``, ``value``,
            ``valueText``, ``valueType``.
        """
        return self._call(
            "GET",
            "listing_risk/",
            params={
                "from_date": date_param(from_date),
                "to_date": date_param(to_date),
                "market": market,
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
        from_date: DateLike,
        to_date: DateLike,
        market: str | None = None,
        series: str | None = None,
        source: str | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """LLM token prices of a listed company's own models.

        The per-company view of LLM token prices: the list price on OpenRouter, per million tokens, of the
        models a listed company authored. The input, output and cached-input price and the context window of
        each model on OpenRouter's public list, the company's median and cheapest price and its model count,
        and its own API's list prices from LiteLLM's open price file.

        A model belongs to a company only where the company is its author: Google, Microsoft, Amazon, Meta,
        NVIDIA, IBM, Alibaba, Baidu, Tencent and Xiaomi. OpenAI's and Anthropic's models belong to no listing,
        whatever a listed company owns of those labs.

        For a model the company sells itself the OpenRouter price is the company's own. For an open-weight
        model (Llama, Gemma, Phi, Nemotron, Granite, the open Qwen models) it is the price of the provider
        hosting it, not one the company set; the company's own API prices are the ``list_`` series.

        These are the same observations as in the full list, served by the market-level llm_token_prices
        endpoint, which also carries every private lab's models, the price tiers and the ORTEX token price
        index. Use that endpoint for the market and this one for a company.

        ``GET /api/v11/enterprise/stock/{namespace}/{identifier}/altdata/llm_token_prices/``. Not charged.
        Plans: enterprise.

        Args:
            from_date: Inclusive start of the returned date window. Required - a missing value returns 400
                invalidDateRange. Also anchors instrument resolution: the instrument that owned the ticker at
                this date is the one the whole response describes. Format: YYYY-MM-DD.
            to_date: Inclusive end of the returned date window. Required - a missing value returns 400
                invalidDateRange. Format: YYYY-MM-DD.
            market: Restrict the response to one market. Case-insensitive. This endpoint covers: `GLOBAL`.
                Omit it to receive every market at once - the rows carry their own `market`, so one request is
                enough to chart all of them. An unrecognized value returns `400 invalidMarket` naming the
                accepted set.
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
            An ``OrtexResponse`` whose rows carry ``entityRef``, ``frequency``, ``market``, ``periodDate``,
            ``publishedAt``, ``publisher``, ``retrievedAt``, ``seriesName``, ``seriesSlug``, ``sourceName``,
            ``sourceOrganization``, ``sourceReportUrl``, ``sourceSlug``, ``sourceUrl``, ``unit``, ``value``,
            ``valueText``, ``valueType``.
        """
        return self._call(
            "GET",
            "llm_token_prices/",
            params={
                "from_date": date_param(from_date),
                "to_date": date_param(to_date),
                "market": market,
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
        from_date: DateLike,
        to_date: DateLike,
        market: str | None = None,
        series: str | None = None,
        source: str | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """LLM token volume of a listed company's own models.

        The per-company view of LLM token volume: tokens processed through OpenRouter each day by a listed
        company's own models, per model and for the company as author.

        A model belongs to a company only where the company is its author (Google, Microsoft, Amazon, Meta,
        NVIDIA, IBM, Alibaba, Baidu, Tencent, Xiaomi). These are the same observations as in the full list,
        served by the market-level llm_token_volume endpoint, which also carries every private lab's models
        and the day's total.

        ``GET /api/v11/enterprise/stock/{namespace}/{identifier}/altdata/llm_token_volume/``. Not charged.
        Plans: enterprise.

        Args:
            from_date: Inclusive start of the returned date window. Required - a missing value returns 400
                invalidDateRange. Also anchors instrument resolution: the instrument that owned the ticker at
                this date is the one the whole response describes. Format: YYYY-MM-DD.
            to_date: Inclusive end of the returned date window. Required - a missing value returns 400
                invalidDateRange. Format: YYYY-MM-DD.
            market: Restrict the response to one market. Case-insensitive. This endpoint covers: `GLOBAL`.
                Omit it to receive every market at once - the rows carry their own `market`, so one request is
                enough to chart all of them. An unrecognized value returns `400 invalidMarket` naming the
                accepted set.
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
            An ``OrtexResponse`` whose rows carry ``entityRef``, ``frequency``, ``market``, ``periodDate``,
            ``publishedAt``, ``publisher``, ``retrievedAt``, ``seriesName``, ``seriesSlug``, ``sourceName``,
            ``sourceOrganization``, ``sourceReportUrl``, ``sourceSlug``, ``sourceUrl``, ``unit``, ``value``,
            ``valueText``, ``valueType``.
        """
        return self._call(
            "GET",
            "llm_token_volume/",
            params={
                "from_date": date_param(from_date),
                "to_date": date_param(to_date),
                "market": market,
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
        from_date: DateLike,
        to_date: DateLike,
        market: str | None = None,
        series: str | None = None,
        source: str | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """Medical device clearances and recalls.

        FDA medical device clearances and recalls, weekly, by manufacturer. A 510(k) clearance is a product
        entering the US market; a recall is one leaving it, or being corrected in the field. Both are
        published by the regulator on its own schedule and neither waits for the company to mention it.

        Clearance counts are a forward read on a device maker's product cycle - approvals precede revenue by
        quarters. Recalls are the opposite: a cluster on one manufacturer is a quality problem that has
        already happened and will show up later as returns, litigation or a pulled product line.

        Devices map to the manufacturer named on the filing, so a request for one ticker returns the
        clearances and recalls ORTEX attributes to that company.

        ``GET /api/v11/enterprise/stock/{namespace}/{identifier}/altdata/medical_devices/``. Not charged.
        Plans: enterprise.

        Args:
            from_date: Inclusive start of the returned date window. Required - a missing value returns 400
                invalidDateRange. Also anchors instrument resolution: the instrument that owned the ticker at
                this date is the one the whole response describes. Format: YYYY-MM-DD.
            to_date: Inclusive end of the returned date window. Required - a missing value returns 400
                invalidDateRange. Format: YYYY-MM-DD.
            market: Restrict the response to one market. Case-insensitive. This endpoint covers: `US`. Omit it
                to receive every market at once - the rows carry their own `market`, so one request is enough
                to chart all of them. An unrecognized value returns `400 invalidMarket` naming the accepted
                set.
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
            An ``OrtexResponse`` whose rows carry ``entityRef``, ``frequency``, ``market``, ``periodDate``,
            ``publishedAt``, ``publisher``, ``retrievedAt``, ``seriesName``, ``seriesSlug``, ``sourceName``,
            ``sourceOrganization``, ``sourceReportUrl``, ``sourceSlug``, ``sourceUrl``, ``unit``, ``value``,
            ``valueText``, ``valueType``.
        """
        return self._call(
            "GET",
            "medical_devices/",
            params={
                "from_date": date_param(from_date),
                "to_date": date_param(to_date),
                "market": market,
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
        from_date: DateLike,
        to_date: DateLike,
        market: str | None = None,
        series: str | None = None,
        source: str | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """Copper and molybdenum production by mine, and US mine output and safety by company.

        Copper produced at each Chilean mine every month since January 2014, and molybdenum at each producer
        every month since January 2000, as reported to Cochilco, the Chilean state copper commission.

        Chile is roughly a quarter of world mined copper, and this is the only place its output is published
        mine by mine. That is a monthly read on the operating assets behind BHP, Anglo American, Glencore,
        Antofagasta, Lundin, Teck and Freeport, six to fourteen weeks before any of them reports the quarter.

        Molybdenum is here because it is the by-product credit that moves Antofagasta's and Freeport's unit
        costs.

        Brazil is here through its mining royalty, the CFEM: every listed miner's royalty payments each month
        since 2002, in total and per mineral with the tonnes it was paid on, from the mining agency ANM. The
        royalty is a fixed share of gross sales, so it reads as monthly sales for Vale, CSN Mineração,
        Usiminas, Anglo American's Minas-Rio and the other miners months before they report.

        ``GET /api/v11/enterprise/stock/{namespace}/{identifier}/altdata/mine_production/``. Not charged.
        Plans: enterprise.

        Args:
            from_date: Inclusive start of the returned date window. Required - a missing value returns 400
                invalidDateRange. Also anchors instrument resolution: the instrument that owned the ticker at
                this date is the one the whole response describes. Format: YYYY-MM-DD.
            to_date: Inclusive end of the returned date window. Required - a missing value returns 400
                invalidDateRange. Format: YYYY-MM-DD.
            market: Restrict the response to one market. Case-insensitive. This endpoint covers: `BR`, `CL`,
                `US`. Omit it to receive every market at once - the rows carry their own `market`, so one
                request is enough to chart all of them. An unrecognized value returns `400 invalidMarket`
                naming the accepted set.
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
            An ``OrtexResponse`` whose rows carry ``entityRef``, ``frequency``, ``market``, ``periodDate``,
            ``publishedAt``, ``publisher``, ``retrievedAt``, ``seriesName``, ``seriesSlug``, ``sourceName``,
            ``sourceOrganization``, ``sourceReportUrl``, ``sourceSlug``, ``sourceUrl``, ``unit``, ``value``,
            ``valueText``, ``valueType``.
        """
        return self._call(
            "GET",
            "mine_production/",
            params={
                "from_date": date_param(from_date),
                "to_date": date_param(to_date),
                "market": market,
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
        from_date: DateLike,
        to_date: DateLike,
        market: str | None = None,
        series: str | None = None,
        source: str | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """Monthly revenue disclosures.

        Monthly revenue disclosures from Taiwan-listed companies. Taiwanese rules require every issuer to
        publish its revenue for the prior month within ten days of month end - so a quarter's top line is
        knowable in three instalments, the first of which lands roughly seven weeks before any quarterly
        report.

        The value is mostly in the read-through. A large share of these issuers are contract manufacturers and
        component suppliers to much bigger non-Taiwanese companies, and their monthly revenue is a direct
        measurement of their customers' build rates. The Taiwan tape is where a supply chain shows its hand.

        Served with the reported level plus the year-on-year, month-on-month and cumulative-to-date figures,
        so the seasonality can be handled without recomputing it.

        ``GET /api/v11/enterprise/stock/{namespace}/{identifier}/altdata/monthly_revenue/``. Not charged.
        Plans: enterprise.

        Args:
            from_date: Inclusive start of the returned date window. Required - a missing value returns 400
                invalidDateRange. Also anchors instrument resolution: the instrument that owned the ticker at
                this date is the one the whole response describes. Format: YYYY-MM-DD.
            to_date: Inclusive end of the returned date window. Required - a missing value returns 400
                invalidDateRange. Format: YYYY-MM-DD.
            market: Restrict the response to one market. Case-insensitive. This endpoint covers: `TW`. Omit it
                to receive every market at once - the rows carry their own `market`, so one request is enough
                to chart all of them. An unrecognized value returns `400 invalidMarket` naming the accepted
                set.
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
            An ``OrtexResponse`` whose rows carry ``entityRef``, ``frequency``, ``market``, ``periodDate``,
            ``publishedAt``, ``publisher``, ``retrievedAt``, ``seriesName``, ``seriesSlug``, ``sourceName``,
            ``sourceOrganization``, ``sourceReportUrl``, ``sourceSlug``, ``sourceUrl``, ``unit``, ``value``,
            ``valueText``, ``valueType``.
        """
        return self._call(
            "GET",
            "monthly_revenue/",
            params={
                "from_date": date_param(from_date),
                "to_date": date_param(to_date),
                "market": market,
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
        from_date: DateLike,
        to_date: DateLike,
        market: str | None = None,
        series: str | None = None,
        source: str | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """VA home-loan volume by lender.

        Home loans guaranteed by the US Department of Veterans Affairs each month, per lender, split into
        purchase loans, cash-out refinances and interest-rate reduction refinances (IRRRL), with the dollar
        volume alongside.

        The VA publishes about eight days after the month closes, five to seven weeks before Rocket, UWM,
        loanDepot and the other listed originators report the same quarter, which makes it the earliest
        per-company read on US origination volume there is.

        The IRRRL column is the interesting one. A streamline refinance needs no appraisal and no income
        documents, so its volume spikes within weeks of rates falling far enough, before it shows up in
        anyone's guidance.

        ``GET /api/v11/enterprise/stock/{namespace}/{identifier}/altdata/mortgage_originations/``. Not
        charged. Plans: enterprise.

        Args:
            from_date: Inclusive start of the returned date window. Required - a missing value returns 400
                invalidDateRange. Also anchors instrument resolution: the instrument that owned the ticker at
                this date is the one the whole response describes. Format: YYYY-MM-DD.
            to_date: Inclusive end of the returned date window. Required - a missing value returns 400
                invalidDateRange. Format: YYYY-MM-DD.
            market: Restrict the response to one market. Case-insensitive. This endpoint covers: `US`. Omit it
                to receive every market at once - the rows carry their own `market`, so one request is enough
                to chart all of them. An unrecognized value returns `400 invalidMarket` naming the accepted
                set.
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
            An ``OrtexResponse`` whose rows carry ``entityRef``, ``frequency``, ``market``, ``periodDate``,
            ``publishedAt``, ``publisher``, ``retrievedAt``, ``seriesName``, ``seriesSlug``, ``sourceName``,
            ``sourceOrganization``, ``sourceReportUrl``, ``sourceSlug``, ``sourceUrl``, ``unit``, ``value``,
            ``valueText``, ``valueType``.
        """
        return self._call(
            "GET",
            "mortgage_originations/",
            params={
                "from_date": date_param(from_date),
                "to_date": date_param(to_date),
                "market": market,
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
        from_date: DateLike,
        to_date: DateLike,
        market: str | None = None,
        series: str | None = None,
        source: str | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """Nuclear power output.

        Daily operating power of every commercial nuclear reactor in the United States, as reported by the
        Nuclear Regulatory Commission each morning for the previous day, mapped to the utility that operates
        it.

        A utility does not announce an outage. The regulator publishes the reactor's output every morning
        regardless, as a percentage of rated capacity - so a unit dropping to zero is public the next day,
        months before it appears in a quarterly generation figure. Unplanned outages are the signal; scheduled
        refuelling, which happens on a known cadence in spring and autumn, is not.

        Reactors map to their operating utility, so several units roll up to one listed company and a request
        for one ticker returns the whole fleet.

        ``GET /api/v11/enterprise/stock/{namespace}/{identifier}/altdata/nuclear_output/``. Not charged.
        Plans: enterprise.

        Args:
            from_date: Inclusive start of the returned date window. Required - a missing value returns 400
                invalidDateRange. Also anchors instrument resolution: the instrument that owned the ticker at
                this date is the one the whole response describes. Format: YYYY-MM-DD.
            to_date: Inclusive end of the returned date window. Required - a missing value returns 400
                invalidDateRange. Format: YYYY-MM-DD.
            market: Restrict the response to one market. Case-insensitive. This endpoint covers: `US`. Omit it
                to receive every market at once - the rows carry their own `market`, so one request is enough
                to chart all of them. An unrecognized value returns `400 invalidMarket` naming the accepted
                set.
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
            An ``OrtexResponse`` whose rows carry ``entityRef``, ``frequency``, ``market``, ``periodDate``,
            ``publishedAt``, ``publisher``, ``retrievedAt``, ``seriesName``, ``seriesSlug``, ``sourceName``,
            ``sourceOrganization``, ``sourceReportUrl``, ``sourceSlug``, ``sourceUrl``, ``unit``, ``value``,
            ``valueText``, ``valueType``.
        """
        return self._call(
            "GET",
            "nuclear_output/",
            params={
                "from_date": date_param(from_date),
                "to_date": date_param(to_date),
                "market": market,
                "series": series,
                "source": source,
                "page": page,
                "page_size": page_size,
            },
            metered=False,
        )

    def observations(
        self,
        *,
        from_date: DateLike,
        to_date: DateLike,
        series: str,
        source: str | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """Alt Data observations.

        Raw alternative-data observations for one instrument and one series.

        ``GET /api/v11/enterprise/stock/{namespace}/{identifier}/altdata/observations/``. Not charged. Plans:
        enterprise.

        Args:
            from_date: Inclusive start of the returned date window. Required - a missing value returns 400
                invalidDateRange. Also anchors instrument resolution: the instrument that owned the ticker at
                this date is the one the whole response describes. Format: YYYY-MM-DD.
            to_date: Inclusive end of the returned date window. Required - a missing value returns 400
                invalidDateRange. Format: YYYY-MM-DD.
            series: The series to return. List every available slug with the Alt Data catalog endpoint.
                Passing an unknown slug returns `400 invalidSeries`.
            source: The publisher of the requested series. Only needed when a series slug is published by more
                than one source, which returns `400 invalidSeries` naming the alternatives. Every series'
                source is reported by the Alt Data catalog endpoint.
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
            An ``OrtexResponse`` whose rows carry ``entityRef``, ``periodDate``, ``publishedAt``,
            ``retrievedAt``, ``seriesSlug``, ``sourceOrganization``, ``sourceReportUrl``, ``sourceUrl``,
            ``value``, ``valueText``.
        """
        return self._call(
            "GET",
            "observations/",
            params={
                "from_date": date_param(from_date),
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
        from_date: DateLike,
        to_date: DateLike,
        market: str | None = None,
        series: str | None = None,
        source: str | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """Oil and gas production by operator and field.

        Monthly oil and gas production per operated asset, from two petroleum regulators that publish it: the
        US Bureau of Safety and Environmental Enforcement for the Gulf of Mexico, from the Form OGOR-A returns
        every operator files, and Norway's Offshore Directorate (Sodir) for every producing field on the
        Norwegian shelf.

        For Equinor, Aker BP, Var Energi and the other Norwegian producers this is close to revenue itself,
        field by field and monthly, against quarterly reporting. For Shell, BP, Chevron, Occidental, Talos and
        Murphy it is Gulf of Mexico volumes about two months after the month, including storm shut-ins, before
        any of them reports the quarter.

        Sodir's field production is attributed to the company that operated each field in that month from
        Sodir's own operator history, so a change of operator moves the volumes on the right date.

        ``GET /api/v11/enterprise/stock/{namespace}/{identifier}/altdata/oil_gas_production/``. Not charged.
        Plans: enterprise.

        Args:
            from_date: Inclusive start of the returned date window. Required - a missing value returns 400
                invalidDateRange. Also anchors instrument resolution: the instrument that owned the ticker at
                this date is the one the whole response describes. Format: YYYY-MM-DD.
            to_date: Inclusive end of the returned date window. Required - a missing value returns 400
                invalidDateRange. Format: YYYY-MM-DD.
            market: Restrict the response to one market. Case-insensitive. This endpoint covers: `NO`, `US`.
                Omit it to receive every market at once - the rows carry their own `market`, so one request is
                enough to chart all of them. An unrecognized value returns `400 invalidMarket` naming the
                accepted set.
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
            An ``OrtexResponse`` whose rows carry ``entityRef``, ``frequency``, ``market``, ``periodDate``,
            ``publishedAt``, ``publisher``, ``retrievedAt``, ``seriesName``, ``seriesSlug``, ``sourceName``,
            ``sourceOrganization``, ``sourceReportUrl``, ``sourceSlug``, ``sourceUrl``, ``unit``, ``value``,
            ``valueText``, ``valueType``.
        """
        return self._call(
            "GET",
            "oil_gas_production/",
            params={
                "from_date": date_param(from_date),
                "to_date": date_param(to_date),
                "market": market,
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
        from_date: DateLike,
        to_date: DateLike,
        market: str | None = None,
        series: str | None = None,
        source: str | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """Brazilian issuers' operating previews, material facts and results releases.

        The day each B3-listed company filed an operating preview, a material fact or a results release with
        Brazil's securities regulator, CVM, with a link to the document. Brazilian homebuilders publish sales
        and launch previews, oil producers monthly barrels, toll-road and airline operators traffic, insurers
        a monthly sector report, all through the same filing system and weeks before the quarter.

        When a company files is itself the signal: a preview that is late, early or missing breaks a rhythm
        the company set.

        ``GET /api/v11/enterprise/stock/{namespace}/{identifier}/altdata/operating_previews/``. Not charged.
        Plans: enterprise.

        Args:
            from_date: Inclusive start of the returned date window. Required - a missing value returns 400
                invalidDateRange. Also anchors instrument resolution: the instrument that owned the ticker at
                this date is the one the whole response describes. Format: YYYY-MM-DD.
            to_date: Inclusive end of the returned date window. Required - a missing value returns 400
                invalidDateRange. Format: YYYY-MM-DD.
            market: Restrict the response to one market. Case-insensitive. This endpoint covers: `BR`. Omit it
                to receive every market at once - the rows carry their own `market`, so one request is enough
                to chart all of them. An unrecognized value returns `400 invalidMarket` naming the accepted
                set.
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
            An ``OrtexResponse`` whose rows carry ``entityRef``, ``frequency``, ``market``, ``periodDate``,
            ``publishedAt``, ``publisher``, ``retrievedAt``, ``seriesName``, ``seriesSlug``, ``sourceName``,
            ``sourceOrganization``, ``sourceReportUrl``, ``sourceSlug``, ``sourceUrl``, ``unit``, ``value``,
            ``valueText``, ``valueType``.
        """
        return self._call(
            "GET",
            "operating_previews/",
            params={
                "from_date": date_param(from_date),
                "to_date": date_param(to_date),
                "market": market,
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
        from_date: DateLike,
        to_date: DateLike,
        market: str | None = None,
        series: str | None = None,
        source: str | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """Power plant generation and emissions by owner and operator.

        What power plants actually produced each month, in two of the largest electricity markets. For Brazil,
        the electricity generated by every plant the grid operator dispatches, in megawatt-hours, and the same
        totaled by the company that owns each plant, from the Operador Nacional do Sistema Eletrico's
        verified-generation data joined to ANEEL's plant registry. For the United States, the gross load,
        operating hours, fuel burned and carbon dioxide, sulphur dioxide and nitrogen oxides emitted by every
        fossil-fuelled generating unit above 25 MW, and gross load, carbon dioxide and capacity factor totaled
        by the company operating each unit, from the Environmental Protection Agency's Clean Air Markets
        Program Data.

        Brazil's is the earliest public read on hydro dispatch and thermal call-ups, the two things that
        decide a Brazilian generator's quarter, months before Eletrobras, Engie Brasil, CPFL, Copel and the
        other listed generators report. The EPA's is unit-level output for essentially the whole US thermal
        fleet, which no utility's own reporting breaks out: how hard Vistra's, NRG's or Duke Energy's gas and
        coal units ran, and whether a fleet is switching between them.

        For Japan, the electricity every licensed generator produced each month across its whole fleet, with
        the national total, from the Agency for Natural Resources and Energy's Electric Power Survey: a
        utility's jump is usually a nuclear unit restarting or returning from inspection.

        Brazilian ownership comes from the regulator's own registry rather than a hand-written list, so a
        plant's output attaches to the company that holds it. US units attach to the company operating them
        for the whole month, from that year's EPA register.

        ``GET /api/v11/enterprise/stock/{namespace}/{identifier}/altdata/power_generation/``. Not charged.
        Plans: enterprise.

        Args:
            from_date: Inclusive start of the returned date window. Required - a missing value returns 400
                invalidDateRange. Also anchors instrument resolution: the instrument that owned the ticker at
                this date is the one the whole response describes. Format: YYYY-MM-DD.
            to_date: Inclusive end of the returned date window. Required - a missing value returns 400
                invalidDateRange. Format: YYYY-MM-DD.
            market: Restrict the response to one market. Case-insensitive. This endpoint covers: `BR`, `JP`,
                `US`. Omit it to receive every market at once - the rows carry their own `market`, so one
                request is enough to chart all of them. An unrecognized value returns `400 invalidMarket`
                naming the accepted set.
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
            An ``OrtexResponse`` whose rows carry ``entityRef``, ``frequency``, ``market``, ``periodDate``,
            ``publishedAt``, ``publisher``, ``retrievedAt``, ``seriesName``, ``seriesSlug``, ``sourceName``,
            ``sourceOrganization``, ``sourceReportUrl``, ``sourceSlug``, ``sourceUrl``, ``unit``, ``value``,
            ``valueText``, ``valueType``.
        """
        return self._call(
            "GET",
            "power_generation/",
            params={
                "from_date": date_param(from_date),
                "to_date": date_param(to_date),
                "market": market,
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
        from_date: DateLike,
        to_date: DateLike,
        market: str | None = None,
        series: str | None = None,
        source: str | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """Medicaid prescription volumes by manufacturer.

        What US state Medicaid programs actually paid for, per drug manufacturer, every quarter:
        prescriptions, units dispensed and dollars reimbursed, from the Centers for Medicare & Medicaid
        Services' State Drug Utilization Data.

        The first five digits of a national drug code identify the labeler, the company that puts the product
        on the market, so the file aggregates cleanly to manufacturers. It is the largest free, product-level
        quantity-and-price view of the US drug market, and it front-runs GLP-1 volume, insulin share,
        biosimilar uptake and generic erosion for companies that report the same volumes much later.

        The all-manufacturer prescription total is published from the same file, so a company's Medicaid share
        is one division away.

        ``GET /api/v11/enterprise/stock/{namespace}/{identifier}/altdata/prescription_volumes/``. Not charged.
        Plans: enterprise.

        Args:
            from_date: Inclusive start of the returned date window. Required - a missing value returns 400
                invalidDateRange. Also anchors instrument resolution: the instrument that owned the ticker at
                this date is the one the whole response describes. Format: YYYY-MM-DD.
            to_date: Inclusive end of the returned date window. Required - a missing value returns 400
                invalidDateRange. Format: YYYY-MM-DD.
            market: Restrict the response to one market. Case-insensitive. This endpoint covers: `US`. Omit it
                to receive every market at once - the rows carry their own `market`, so one request is enough
                to chart all of them. An unrecognized value returns `400 invalidMarket` naming the accepted
                set.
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
            An ``OrtexResponse`` whose rows carry ``entityRef``, ``frequency``, ``market``, ``periodDate``,
            ``publishedAt``, ``publisher``, ``retrievedAt``, ``seriesName``, ``seriesSlug``, ``sourceName``,
            ``sourceOrganization``, ``sourceReportUrl``, ``sourceSlug``, ``sourceUrl``, ``unit``, ``value``,
            ``valueText``, ``valueType``.
        """
        return self._call(
            "GET",
            "prescription_volumes/",
            params={
                "from_date": date_param(from_date),
                "to_date": date_param(to_date),
                "market": market,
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
        from_date: DateLike,
        to_date: DateLike,
        market: str | None = None,
        series: str | None = None,
        source: str | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """Private placements from Form D, Regulation A and crowdfunding notices.

        Private placements by listed US companies, from the Form D, Regulation A and crowdfunding notices they
        file with the SEC: how much the company set out to raise, how much it had sold and to how many
        investors when it filed.

        A Form D is due within 15 days of the first sale, so it often surfaces a registered direct offering or
        a warrant placement before the dilution is widely priced. Can-Fite BioPharma's notice of 10 September
        2026 reports $8.3m of warrants sold to one investor, first sold on 2 September.

        ``GET /api/v11/enterprise/stock/{namespace}/{identifier}/altdata/private_offerings/``. Not charged.
        Plans: enterprise.

        Args:
            from_date: Inclusive start of the returned date window. Required - a missing value returns 400
                invalidDateRange. Also anchors instrument resolution: the instrument that owned the ticker at
                this date is the one the whole response describes. Format: YYYY-MM-DD.
            to_date: Inclusive end of the returned date window. Required - a missing value returns 400
                invalidDateRange. Format: YYYY-MM-DD.
            market: Restrict the response to one market. Case-insensitive. This endpoint covers: `US`. Omit it
                to receive every market at once - the rows carry their own `market`, so one request is enough
                to chart all of them. An unrecognized value returns `400 invalidMarket` naming the accepted
                set.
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
            An ``OrtexResponse`` whose rows carry ``entityRef``, ``frequency``, ``market``, ``periodDate``,
            ``publishedAt``, ``publisher``, ``retrievedAt``, ``seriesName``, ``seriesSlug``, ``sourceName``,
            ``sourceOrganization``, ``sourceReportUrl``, ``sourceSlug``, ``sourceUrl``, ``unit``, ``value``,
            ``valueText``, ``valueType``.
        """
        return self._call(
            "GET",
            "private_offerings/",
            params={
                "from_date": date_param(from_date),
                "to_date": date_param(to_date),
                "market": market,
                "series": series,
                "source": source,
                "page": page,
                "page_size": page_size,
            },
            metered=False,
        )

    def retail_positioning(
        self,
        *,
        from_date: DateLike,
        to_date: DateLike,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """Retail positioning.

        ORTEX Retail Positioning for one instrument, one row per trading day: how retail investors and traders
        are leaning on the stock, combined into one consensus, beside how retail traders are positioned.

        The consensus brings together how retail traders are positioned, whether the number of retail holders
        and the margin borrowed to hold the stock are growing faster than usual, and whether it is among the
        most bought or sold, each against its own history. Every figure is ORTEX's own: a consensus, a score,
        a rank or a blend of several sources, never one source's number.

        ``GET /api/v11/enterprise/stock/{namespace}/{identifier}/altdata/retail_positioning/``. Not charged.
        Plans: enterprise.

        Args:
            from_date: Inclusive start of the returned date window. Required - a missing value returns 400
                invalidDateRange. Also anchors instrument resolution: the instrument that owned the ticker at
                this date is the one the whole response describes. Format: YYYY-MM-DD.
            to_date: Inclusive end of the returned date window. Required - a missing value returns 400
                invalidDateRange. Format: YYYY-MM-DD.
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
            An ``OrtexResponse`` whose rows carry ``asOfDate``, ``brokerAgreement``, ``brokers``,
            ``cfdFundingStress``, ``cfdMarginChange``, ``consensusAgreement``, ``consensusBreadth``,
            ``consensusFlow``, ``consensusLeverage``, ``consensusOwnership``, ``consensusPositioning``,
            ``consensusScore``, ``longShare``, ``periodDate``, ``retailCrowdingRank``,
            ``retailPositioningScore``, ``retailPositioningZscore``, ``sources``, ``trend20d``, ``trend5d``.
        """
        return self._call(
            "GET",
            "retail_positioning/",
            params={
                "from_date": date_param(from_date),
                "to_date": date_param(to_date),
                "page": page,
                "page_size": page_size,
            },
            metered=False,
        )

    def retail_power_prices(
        self,
        *,
        from_date: DateLike,
        to_date: DateLike,
        market: str | None = None,
        series: str | None = None,
        source: str | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """Retail electricity plan prices by provider.

        What each Texas retail electricity provider is offering households today: the median plan price at
        500, 1,000 and 2,000 kWh of monthly use, the lowest at 1,000 kWh, a 12-month fixed-rate benchmark, the
        renewable share and the number of plans, captured every day from Power to Choose, the Public Utility
        Commission of Texas's own comparison site.

        Texas is the largest competitive retail power market in the United States, and its retailers are
        brands of listed companies: Reliant, Green Mountain, Cirro and Direct Energy are NRG, TXU Energy and
        TriEagle are Vistra, and Constellation and NextEra's Gexa and Frontier sell beside them. Their posted
        prices show who is pricing for growth and who for margin, weeks before retail margins are reported.

        The site keeps no history, so the series is ORTEX's own daily captures. Before them it holds the
        Internet Archive's 31 captures of the same export, from October 2014 to October 2019, each dated by
        its capture time, with nothing in between.

        ``GET /api/v11/enterprise/stock/{namespace}/{identifier}/altdata/retail_power_prices/``. Not charged.
        Plans: enterprise.

        Args:
            from_date: Inclusive start of the returned date window. Required - a missing value returns 400
                invalidDateRange. Also anchors instrument resolution: the instrument that owned the ticker at
                this date is the one the whole response describes. Format: YYYY-MM-DD.
            to_date: Inclusive end of the returned date window. Required - a missing value returns 400
                invalidDateRange. Format: YYYY-MM-DD.
            market: Restrict the response to one market. Case-insensitive. This endpoint covers: `US-TX`. Omit
                it to receive every market at once - the rows carry their own `market`, so one request is
                enough to chart all of them. An unrecognized value returns `400 invalidMarket` naming the
                accepted set.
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
            An ``OrtexResponse`` whose rows carry ``entityRef``, ``frequency``, ``market``, ``periodDate``,
            ``publishedAt``, ``publisher``, ``retrievedAt``, ``seriesName``, ``seriesSlug``, ``sourceName``,
            ``sourceOrganization``, ``sourceReportUrl``, ``sourceSlug``, ``sourceUrl``, ``unit``, ``value``,
            ``valueText``, ``valueType``.
        """
        return self._call(
            "GET",
            "retail_power_prices/",
            params={
                "from_date": date_param(from_date),
                "to_date": date_param(to_date),
                "market": market,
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
        from_date: DateLike,
        to_date: DateLike,
        market: str | None = None,
        series: str | None = None,
        source: str | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """Ride-hail trips, fares and driver pay by company.

        What Uber and Lyft did in New York City each month, from the trip records the city's Taxi and
        Limousine Commission makes them file: trips, miles and hours with a passenger, the fares passengers
        paid, what drivers were paid, tips, and the number of vehicles that took at least one dispatch.

        New York is the largest ride-hail market in the United States and the only one whose regulator
        publishes the trips with the company named, so it is the one place the two companies can be compared
        on the same count. A month is published one to two months after it ends, ahead of the quarter it
        belongs to: in August 2026 the records hold 14.8 million Uber trips and 5.7 million Lyft trips.

        Request it for Uber or Lyft and each row is that company's month.

        ``GET /api/v11/enterprise/stock/{namespace}/{identifier}/altdata/rideshare_trips/``. Not charged.
        Plans: enterprise.

        Args:
            from_date: Inclusive start of the returned date window. Required - a missing value returns 400
                invalidDateRange. Also anchors instrument resolution: the instrument that owned the ticker at
                this date is the one the whole response describes. Format: YYYY-MM-DD.
            to_date: Inclusive end of the returned date window. Required - a missing value returns 400
                invalidDateRange. Format: YYYY-MM-DD.
            market: Restrict the response to one market. Case-insensitive. This endpoint covers: `US-NY`. Omit
                it to receive every market at once - the rows carry their own `market`, so one request is
                enough to chart all of them. An unrecognized value returns `400 invalidMarket` naming the
                accepted set.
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
            An ``OrtexResponse`` whose rows carry ``entityRef``, ``frequency``, ``market``, ``periodDate``,
            ``publishedAt``, ``publisher``, ``retrievedAt``, ``seriesName``, ``seriesSlug``, ``sourceName``,
            ``sourceOrganization``, ``sourceReportUrl``, ``sourceSlug``, ``sourceUrl``, ``unit``, ``value``,
            ``valueText``, ``valueType``.
        """
        return self._call(
            "GET",
            "rideshare_trips/",
            params={
                "from_date": date_param(from_date),
                "to_date": date_param(to_date),
                "market": market,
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
        from_date: DateLike,
        to_date: DateLike,
        market: str | None = None,
        series: str | None = None,
        source: str | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """Securities broker balance sheets and income.

        The monthly trial balance every Taiwanese securities firm files with the Taiwan Stock Exchange:
        current and non-current assets and liabilities, share capital, and the income accounts a broker's
        quarter is made of - brokerage fees, securities lending, underwriting, dealing gains and futures
        commissions.

        The securities arms of Yuanta, Fubon, KGI, SinoPac, Taishin and the other financial holding companies
        file monthly while their parents report quarterly, so the month's brokerage fee income is a firm-level
        read on Taiwanese trading commissions weeks before the group reports.

        A different dataset from ``futures_broker_financials``, which is the US futures regulator's capital
        return: this is the exchange's own ledger of what each securities firm holds and earns.

        ``GET /api/v11/enterprise/stock/{namespace}/{identifier}/altdata/securities_broker_financials/``. Not
        charged. Plans: enterprise.

        Args:
            from_date: Inclusive start of the returned date window. Required - a missing value returns 400
                invalidDateRange. Also anchors instrument resolution: the instrument that owned the ticker at
                this date is the one the whole response describes. Format: YYYY-MM-DD.
            to_date: Inclusive end of the returned date window. Required - a missing value returns 400
                invalidDateRange. Format: YYYY-MM-DD.
            market: Restrict the response to one market. Case-insensitive. This endpoint covers: `TW`. Omit it
                to receive every market at once - the rows carry their own `market`, so one request is enough
                to chart all of them. An unrecognized value returns `400 invalidMarket` naming the accepted
                set.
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
            An ``OrtexResponse`` whose rows carry ``entityRef``, ``frequency``, ``market``, ``periodDate``,
            ``publishedAt``, ``publisher``, ``retrievedAt``, ``seriesName``, ``seriesSlug``, ``sourceName``,
            ``sourceOrganization``, ``sourceReportUrl``, ``sourceSlug``, ``sourceUrl``, ``unit``, ``value``,
            ``valueText``, ``valueType``.
        """
        return self._call(
            "GET",
            "securities_broker_financials/",
            params={
                "from_date": date_param(from_date),
                "to_date": date_param(to_date),
                "market": market,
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
        from_date: DateLike,
        to_date: DateLike,
        market: str | None = None,
        series: str | None = None,
        source: str | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """Share buybacks.

        US share repurchases as actually executed: dollars spent, shares bought and authorization remaining,
        taken from the XBRL facts in each company's 10-Q and 10-K rather than from a buyback announcement.

        That distinction is the whole dataset. An announcement is a statement of intent, frequently never
        acted on and rarely retracted; a filed repurchase figure is money that left the company. Screening on
        announcements measures corporate messaging. Screening on this measures corporate behaviour - and the
        remaining-authorization series tells you how much capacity is left before the board has to say
        something new.

        Filers map by CIK to the listed company, and the series runs from roughly 2009, so there is enough
        history to ask whether a company does what it says.

        ``GET /api/v11/enterprise/stock/{namespace}/{identifier}/altdata/share_buybacks/``. Not charged.
        Plans: enterprise.

        Args:
            from_date: Inclusive start of the returned date window. Required - a missing value returns 400
                invalidDateRange. Also anchors instrument resolution: the instrument that owned the ticker at
                this date is the one the whole response describes. Format: YYYY-MM-DD.
            to_date: Inclusive end of the returned date window. Required - a missing value returns 400
                invalidDateRange. Format: YYYY-MM-DD.
            market: Restrict the response to one market. Case-insensitive. This endpoint covers: `JP`, `KR`,
                `US`. Omit it to receive every market at once - the rows carry their own `market`, so one
                request is enough to chart all of them. An unrecognized value returns `400 invalidMarket`
                naming the accepted set.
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
            An ``OrtexResponse`` whose rows carry ``entityRef``, ``frequency``, ``market``, ``periodDate``,
            ``publishedAt``, ``publisher``, ``retrievedAt``, ``seriesName``, ``seriesSlug``, ``sourceName``,
            ``sourceOrganization``, ``sourceReportUrl``, ``sourceSlug``, ``sourceUrl``, ``unit``, ``value``,
            ``valueText``, ``valueType``.
        """
        return self._call(
            "GET",
            "share_buybacks/",
            params={
                "from_date": date_param(from_date),
                "to_date": date_param(to_date),
                "market": market,
                "series": series,
                "source": source,
                "page": page,
                "page_size": page_size,
            },
            metered=False,
        )

    def signals(
        self,
        *,
        from_date: DateLike,
        to_date: DateLike,
        series: str,
        source: str | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """Alt Data signals.

        Derived alternative-data signals for one instrument and one series - the comparable form of the
        underlying data.

        Raw values are frequently not comparable. Receivables of $10.9bn against $4.9bn say nothing without
        each book's size; a 5.3% charge-off rate means something different on a subprime book than a prime
        one. A signal states what the value was compared against, which is the part that makes it usable in a
        screen.

        ``GET /api/v11/enterprise/stock/{namespace}/{identifier}/altdata/signals/``. Not charged. Plans:
        enterprise.

        Args:
            from_date: Inclusive start of the returned date window. Required - a missing value returns 400
                invalidDateRange. Also anchors instrument resolution: the instrument that owned the ticker at
                this date is the one the whole response describes. Format: YYYY-MM-DD.
            to_date: Inclusive end of the returned date window. Required - a missing value returns 400
                invalidDateRange. Format: YYYY-MM-DD.
            series: The series to return. List every available slug with the Alt Data catalog endpoint.
                Passing an unknown slug returns `400 invalidSeries`.
            source: The publisher of the requested series. Only needed when a series slug is published by more
                than one source, which returns `400 invalidSeries` naming the alternatives. Every series'
                source is reported by the Alt Data catalog endpoint.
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
            An ``OrtexResponse`` whose rows carry ``asOfDate``, ``crossSection``, ``entityRef``,
            ``higherIsBetter``, ``percentile``, ``periodDate``, ``sampleSize``, ``seriesSlug``,
            ``signalSlug``, ``transform``, ``value``, ``zscore``.
        """
        return self._call(
            "GET",
            "signals/",
            params={
                "from_date": date_param(from_date),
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
        from_date: DateLike,
        to_date: DateLike,
        market: str | None = None,
        series: str | None = None,
        source: str | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """Solar interconnections by equipment maker and installer.

        How many rooftop solar and storage systems were connected to the grid in California each month, and
        how much capacity, per inverter maker, module maker and installer, counted from the project-level
        interconnection records of Pacific Gas and Electric, Southern California Edison and San Diego Gas &
        Electric.

        California is the largest US residential solar and storage market, and every system names its
        equipment. Enphase's and SolarEdge's share of the month's inverters and Sunrun's and Tesla's
        installations are counted here about six weeks after the month, a quarter or two before the companies
        report shipments and deployments.

        Request a listing and each row says which role it counts: ``inverter_systems``, ``module_systems`` or
        ``installer_systems``, with the capacity beside each.

        ``GET /api/v11/enterprise/stock/{namespace}/{identifier}/altdata/solar_interconnections/``. Not
        charged. Plans: enterprise.

        Args:
            from_date: Inclusive start of the returned date window. Required - a missing value returns 400
                invalidDateRange. Also anchors instrument resolution: the instrument that owned the ticker at
                this date is the one the whole response describes. Format: YYYY-MM-DD.
            to_date: Inclusive end of the returned date window. Required - a missing value returns 400
                invalidDateRange. Format: YYYY-MM-DD.
            market: Restrict the response to one market. Case-insensitive. This endpoint covers: `US-CA`. Omit
                it to receive every market at once - the rows carry their own `market`, so one request is
                enough to chart all of them. An unrecognized value returns `400 invalidMarket` naming the
                accepted set.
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
            An ``OrtexResponse`` whose rows carry ``entityRef``, ``frequency``, ``market``, ``periodDate``,
            ``publishedAt``, ``publisher``, ``retrievedAt``, ``seriesName``, ``seriesSlug``, ``sourceName``,
            ``sourceOrganization``, ``sourceReportUrl``, ``sourceSlug``, ``sourceUrl``, ``unit``, ``value``,
            ``valueText``, ``valueType``.
        """
        return self._call(
            "GET",
            "solar_interconnections/",
            params={
                "from_date": date_param(from_date),
                "to_date": date_param(to_date),
                "market": market,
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
        from_date: DateLike,
        to_date: DateLike,
        market: str | None = None,
        series: str | None = None,
        source: str | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """Orbital launches by provider and satellites in orbit by constellation.

        Orbital launches per launch provider each month, with how many succeeded and failed, and for the large
        satellite constellations the satellites launched, reentered and in orbit, from Jonathan McDowell's
        General Catalog of Artificial Space Objects (GCAT).

        Launch cadence is the number rocket companies guide on and are valued on, and it is public the day a
        rocket flies, weeks before the quarter is reported. The count of satellites in orbit is the capacity a
        constellation operator has to sell. Rocket Lab flew 19 orbital launches in the first eleven months of
        2026; Amazon Leo, the constellation Amazon called Kuiper until November 2025, stood at 428 satellites
        in orbit.

        Request it for Rocket Lab or SpaceX and you get its launches (and for SpaceX the Starlink
        constellation), for Amazon the Amazon Leo constellation, for AST SpaceMobile, Iridium, Globalstar,
        Planet Labs or Spire their satellites.

        ``GET /api/v11/enterprise/stock/{namespace}/{identifier}/altdata/space_launches/``. Not charged.
        Plans: enterprise.

        Args:
            from_date: Inclusive start of the returned date window. Required - a missing value returns 400
                invalidDateRange. Also anchors instrument resolution: the instrument that owned the ticker at
                this date is the one the whole response describes. Format: YYYY-MM-DD.
            to_date: Inclusive end of the returned date window. Required - a missing value returns 400
                invalidDateRange. Format: YYYY-MM-DD.
            market: Restrict the response to one market. Case-insensitive. This endpoint covers: `GLOBAL`.
                Omit it to receive every market at once - the rows carry their own `market`, so one request is
                enough to chart all of them. An unrecognized value returns `400 invalidMarket` naming the
                accepted set.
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
            An ``OrtexResponse`` whose rows carry ``entityRef``, ``frequency``, ``market``, ``periodDate``,
            ``publishedAt``, ``publisher``, ``retrievedAt``, ``seriesName``, ``seriesSlug``, ``sourceName``,
            ``sourceOrganization``, ``sourceReportUrl``, ``sourceSlug``, ``sourceUrl``, ``unit``, ``value``,
            ``valueText``, ``valueType``.
        """
        return self._call(
            "GET",
            "space_launches/",
            params={
                "from_date": date_param(from_date),
                "to_date": date_param(to_date),
                "market": market,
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
        from_date: DateLike,
        to_date: DateLike,
        market: str | None = None,
        series: str | None = None,
        source: str | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """Telecom subscribers and number portability.

        Subscribers per telecom operator and the number-portability counts that are a regulator's public churn
        number, from the Telecom Regulatory Authority of India and Spain's competition and markets regulator,
        the CNMC.

        India's monthly release carries broadband subscribers for Reliance Jio, Bharti Airtel and Vodafone
        Idea four to eight weeks before their quarterly subscriber and ARPU disclosures. The CNMC file states,
        per operator, how many mobile numbers were ported in and out each month since 2007: net ports are what
        a price war looks like before it reaches a quarterly report, for Telefonica, the MasOrange joint
        venture, Vodafone Spain and Digi.

        Whole-market line counts are published beside the operators, so a line count can be read as a share of
        its market in one call.

        ``GET /api/v11/enterprise/stock/{namespace}/{identifier}/altdata/telecom_subscribers/``. Not charged.
        Plans: enterprise.

        Args:
            from_date: Inclusive start of the returned date window. Required - a missing value returns 400
                invalidDateRange. Also anchors instrument resolution: the instrument that owned the ticker at
                this date is the one the whole response describes. Format: YYYY-MM-DD.
            to_date: Inclusive end of the returned date window. Required - a missing value returns 400
                invalidDateRange. Format: YYYY-MM-DD.
            market: Restrict the response to one market. Case-insensitive. This endpoint covers: `ES`, `IN`.
                Omit it to receive every market at once - the rows carry their own `market`, so one request is
                enough to chart all of them. An unrecognized value returns `400 invalidMarket` naming the
                accepted set.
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
            An ``OrtexResponse`` whose rows carry ``entityRef``, ``frequency``, ``market``, ``periodDate``,
            ``publishedAt``, ``publisher``, ``retrievedAt``, ``seriesName``, ``seriesSlug``, ``sourceName``,
            ``sourceOrganization``, ``sourceReportUrl``, ``sourceSlug``, ``sourceUrl``, ``unit``, ``value``,
            ``valueText``, ``valueType``.
        """
        return self._call(
            "GET",
            "telecom_subscribers/",
            params={
                "from_date": date_param(from_date),
                "to_date": date_param(to_date),
                "market": market,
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
        from_date: DateLike,
        to_date: DateLike,
        market: str | None = None,
        series: str | None = None,
        source: str | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """Public transport passenger journeys by operator.

        Passenger journeys carried each month by every public transport operator in Hong Kong, from the
        Transport Department's Monthly Traffic and Transport Digest: the franchised bus companies, the MTR
        lines, the Airport Express and Light Rail, the tram and the ferries.

        Two listed companies sit behind it. MTR Corporation runs the railway, the Airport Express, Light Rail
        and its feeder buses in the north-west New Territories; Transport International Holdings owns Kowloon
        Motor Bus and Long Win Bus outright. Both report half-yearly, and the department publishes their
        patronage every month.

        Request it for MTR Corporation and you get its journeys in total and for each line group separately,
        so airport traffic can be read apart from the domestic railway.

        ``GET /api/v11/enterprise/stock/{namespace}/{identifier}/altdata/transit_ridership/``. Not charged.
        Plans: enterprise.

        Args:
            from_date: Inclusive start of the returned date window. Required - a missing value returns 400
                invalidDateRange. Also anchors instrument resolution: the instrument that owned the ticker at
                this date is the one the whole response describes. Format: YYYY-MM-DD.
            to_date: Inclusive end of the returned date window. Required - a missing value returns 400
                invalidDateRange. Format: YYYY-MM-DD.
            market: Restrict the response to one market. Case-insensitive. This endpoint covers: `HK`. Omit it
                to receive every market at once - the rows carry their own `market`, so one request is enough
                to chart all of them. An unrecognized value returns `400 invalidMarket` naming the accepted
                set.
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
            An ``OrtexResponse`` whose rows carry ``entityRef``, ``frequency``, ``market``, ``periodDate``,
            ``publishedAt``, ``publisher``, ``retrievedAt``, ``seriesName``, ``seriesSlug``, ``sourceName``,
            ``sourceOrganization``, ``sourceReportUrl``, ``sourceSlug``, ``sourceUrl``, ``unit``, ``value``,
            ``valueText``, ``valueType``.
        """
        return self._call(
            "GET",
            "transit_ridership/",
            params={
                "from_date": date_param(from_date),
                "to_date": date_param(to_date),
                "market": market,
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
        from_date: DateLike,
        to_date: DateLike,
        market: str | None = None,
        series: str | None = None,
        source: str | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """New vehicle registrations by manufacturer.

        New-car registrations by manufacturer, from the national authority that licenses the vehicle, across
        30 markets. Every car sold has to be registered before it can be driven, the registry records who made
        it, and most registries publish that breakdown within weeks of the month closing. It is the closest
        thing to a unit-sales tape the automotive sector has - and none of it comes from the carmaker.

        That is where the lead comes from. Volkswagen's German registrations for July are a count of actual
        cars, published by the Kraftfahrt-Bundesamt in August, against a Q3 statement that lands in late
        October. When a marque turns in six European registers at once, the turn is in this data a quarter
        before it is in an earnings call.

        Request it for one listing and you get every market ORTEX counts that company in - Germany, the UK,
        Spain, Italy, Poland, Japan, India, Australia and more - with each row naming its own register, so a
        single call is enough to build the whole picture. Registrations map by exposure rather than by name: a
        marque's volumes attach to the listed parent that owns it, so Skoda and SEAT count towards Volkswagen
        Group where the series is reported at group level.

        ``GET /api/v11/enterprise/stock/{namespace}/{identifier}/altdata/vehicle_registrations/``. Not
        charged. Plans: enterprise.

        Args:
            from_date: Inclusive start of the returned date window. Required - a missing value returns 400
                invalidDateRange. Also anchors instrument resolution: the instrument that owned the ticker at
                this date is the one the whole response describes. Format: YYYY-MM-DD.
            to_date: Inclusive end of the returned date window. Required - a missing value returns 400
                invalidDateRange. Format: YYYY-MM-DD.
            market: Restrict the response to one market. Case-insensitive. This endpoint covers: `AT`, `AU`,
                `BE`, `BG`, `CH`, `CY`, `CZ`, `DE`, `DK`, `EE`, `ES`, `EU`, `EU-EFTA-UK`, `FI`, `FR`, `GB`,
                `GR`, `HK`, `HR`, `HU`, `IE`, `IN`, `IS`, `IT`, `JP`, `KR`, `LT`, `LU`, `LV`, `MT`, `MX`,
                `MY`, `NL`, `NO`, `NZ`, `PL`, `PT`, `RO`, `SE`, `SG`, `SI`, `SK`, `UA`, `US`, `US-CA`,
                `US-CO`, `US-CT`, `US-ME`, `US-MN`, `US-MO`, `US-MT`, `US-NJ`, `US-NM`, `US-NY`, `US-OR`,
                `US-TN`, `US-WA`. Omit it to receive every market at once - the rows carry their own `market`,
                so one request is enough to chart all of them. An unrecognized value returns `400
                invalidMarket` naming the accepted set.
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
            An ``OrtexResponse`` whose rows carry ``entityRef``, ``frequency``, ``market``, ``periodDate``,
            ``publishedAt``, ``publisher``, ``retrievedAt``, ``seriesName``, ``seriesSlug``, ``sourceName``,
            ``sourceOrganization``, ``sourceReportUrl``, ``sourceSlug``, ``sourceUrl``, ``unit``, ``value``,
            ``valueText``, ``valueType``.
        """
        return self._call(
            "GET",
            "vehicle_registrations/",
            params={
                "from_date": date_param(from_date),
                "to_date": date_param(to_date),
                "market": market,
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
        from_date: DateLike,
        to_date: DateLike,
        market: str | None = None,
        series: str | None = None,
        source: str | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """Vehicle safety complaints, recalls and investigations.

        Vehicle safety complaints, recall campaigns and defect investigations from the US National Highway
        Traffic Safety Administration, daily, by vehicle make and mapped to the listed group that owns the
        brand. Owners file complaints with the regulator directly, manufacturers must file every safety recall
        with it, and it publishes both the next morning.

        The sequence is the edge. A defect shows up first as owner complaints - above all complaints reporting
        a crash, a fire or an injury - then as an investigation the regulator opens, and often months later as
        a recall and a warranty charge in the company's results. Each step is public here the day it happens.

        Makes map to their group, so a request for General Motors returns Chevrolet, GMC, Cadillac and Buick
        together, each row naming its make.

        ``GET /api/v11/enterprise/stock/{namespace}/{identifier}/altdata/vehicle_safety/``. Not charged.
        Plans: enterprise.

        Args:
            from_date: Inclusive start of the returned date window. Required - a missing value returns 400
                invalidDateRange. Also anchors instrument resolution: the instrument that owned the ticker at
                this date is the one the whole response describes. Format: YYYY-MM-DD.
            to_date: Inclusive end of the returned date window. Required - a missing value returns 400
                invalidDateRange. Format: YYYY-MM-DD.
            market: Restrict the response to one market. Case-insensitive. This endpoint covers: `US`. Omit it
                to receive every market at once - the rows carry their own `market`, so one request is enough
                to chart all of them. An unrecognized value returns `400 invalidMarket` naming the accepted
                set.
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
            An ``OrtexResponse`` whose rows carry ``entityRef``, ``frequency``, ``market``, ``periodDate``,
            ``publishedAt``, ``publisher``, ``retrievedAt``, ``seriesName``, ``seriesSlug``, ``sourceName``,
            ``sourceOrganization``, ``sourceReportUrl``, ``sourceSlug``, ``sourceUrl``, ``unit``, ``value``,
            ``valueText``, ``valueType``.
        """
        return self._call(
            "GET",
            "vehicle_safety/",
            params={
                "from_date": date_param(from_date),
                "to_date": date_param(to_date),
                "market": market,
                "series": series,
                "source": source,
                "page": page,
                "page_size": page_size,
            },
            metered=False,
        )


class StockBonds(Resource):
    """``/api/v11/enterprise/stock/{namespace}/{identifier}/bonds/``."""

    def fund_holders(
        self,
        *,
        from_date: DateLike,
        to_date: DateLike,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """Bond fund holders.

        Who owns a company's bonds: the holdings of every US mutual fund and ETF, bond by bond, from the
        portfolios they file with the SEC on Form N-PORT. One row per bond and quarter, with the number of
        funds holding it, the par and value they hold, the share of the issue that is, how much of it the
        funds have lent out, and the ten largest holders.

        Funds file up to 60 days after each quarter and the SEC publishes the quarter after that, so this is a
        quarterly ownership picture: asOf is the latest fund report date in the row. Rows whose asOf falls in
        the requested window are returned.

        Covers bonds issued by the company and by subsidiaries GLEIF consolidates into it, such as finance
        vehicles. The response is uncharged (no credits).

        ``GET /api/v11/enterprise/stock/{namespace}/{identifier}/bonds/fund_holders/``. Not charged. Plans:
        enterprise.

        Args:
            from_date: Inclusive start of the returned date window. Required - a missing value returns 400
                invalidDateRange. Also anchors instrument resolution: the instrument that owned the ticker at
                this date is the one the whole response describes. Format: YYYY-MM-DD.
            to_date: Inclusive end of the returned date window. Required - a missing value returns 400
                invalidDateRange. Format: YYYY-MM-DD.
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
            An ``OrtexResponse`` whose rows carry ``asOf``, ``bondName``, ``funds``, ``isin``,
            ``maturityDate``, ``ortexBid``, ``parHeld``, ``pctOfIssueHeld``, ``quarter``,
            ``reportedInDefault``, ``topHolders``, ``valueOnLoanUsd``, ``valueUsd``.
        """
        return self._call(
            "GET",
            "fund_holders/",
            params={
                "from_date": date_param(from_date),
                "to_date": date_param(to_date),
                "page": page,
                "page_size": page_size,
            },
            metered=False,
        )

    def lending(
        self,
        *,
        from_date: DateLike,
        to_date: DateLike,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """Bond lending.

        Daily securities lending on a company's bonds, for the same instrument path as our equity short
        interest endpoints, so you can read what the credit market pays to borrow a company's debt beside what
        it pays to borrow its shares.

        A balance on loan is not the same as a short position: much bond borrowing finances dealer inventory.
        Read the fee beside the balance; specialBonds counts the bonds whose fee is in the top 5% of that
        day's bonds while at least half of the lendable supply is out.

        Covers bonds issued by the company and by subsidiaries GLEIF consolidates into it, such as finance
        vehicles. The response is uncharged (no credits).

        ``GET /api/v11/enterprise/stock/{namespace}/{identifier}/bonds/lending/``. Not charged. Plans:
        enterprise.

        Args:
            from_date: Inclusive start of the returned date window. Required - a missing value returns 400
                invalidDateRange. Also anchors instrument resolution: the instrument that owned the ticker at
                this date is the one the whole response describes. Format: YYYY-MM-DD.
            to_date: Inclusive end of the returned date window. Required - a missing value returns 400
                invalidDateRange. Format: YYYY-MM-DD.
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
            An ``OrtexResponse`` whose rows carry ``bondsOnLoan``, ``date``, ``feeWeighted``,
            ``specialBonds``, ``valueOnLoanUsd``.
        """
        return self._call(
            "GET",
            "lending/",
            params={
                "from_date": date_param(from_date),
                "to_date": date_param(to_date),
                "page": page,
                "page_size": page_size,
            },
            metered=False,
        )

    def short_interest(
        self,
        *,
        from_date: DateLike,
        to_date: DateLike,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """Bond short interest.

        Daily estimated short interest on a company's bonds, one row per bond per date, for the same
        instrument path as our equity endpoints, so you can read the credit market beside the shares.

        Bond short interest at ORTEX is an estimate: the face value of a bond on loan as a share of the amount
        issued, from the daily securities lending data ORTEX receives. It is not modeled like our equity short
        interest estimate. No regulator publishes bond short interest to calibrate a model against: FINRA
        short interest covers equities only, and TRACE reports trades, not positions. Bond borrowing also
        finances dealer inventory, so the estimate overstates outright short positions. Read isSpecial beside
        it.

        Covers bonds issued by the company and by subsidiaries rolled up to it (parentOrtexCid), such as
        finance vehicles, including bonds that have since matured or been called. History starts on
        2012-01-03. One request covers at most a year (from_date to to_date at most 366 days apart); for
        longer history, request consecutive windows.

        This is a bond dataset, separate from the equity short interest endpoints: the figures here are never
        part of an equity short interest estimate, and the equity estimates are never derived from them.

        ``GET /api/v11/enterprise/stock/{namespace}/{identifier}/bonds/short_interest/``. Not charged. Plans:
        enterprise.

        Args:
            from_date: Inclusive start of the returned date window. Required - a missing value returns 400
                invalidDateRange. Also anchors instrument resolution: the instrument that owned the ticker at
                this date is the one the whole response describes. Format: YYYY-MM-DD.
            to_date: Inclusive end of the returned date window. Required - a missing value returns 400
                invalidDateRange. Format: YYYY-MM-DD.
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
                "from_date": date_param(from_date),
                "to_date": date_param(to_date),
                "page": page,
                "page_size": page_size,
            },
            metered=False,
        )


class StockBuybacks(Resource):
    """``/api/v11/enterprise/stock/{namespace}/{identifier}/buybacks/``."""

    def executions(
        self,
        *,
        from_date: DateLike,
        to_date: DateLike,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """Buybacks.

        API to retrieve executed share buybacks for a given ticker on a given exchange.

        This API returns what a company actually spent repurchasing its own stock, per fiscal quarter,
        together with the number of shares repurchased and how much repurchase authorization remains. Figures
        are read from the company's own filings.

        This is executed activity, not an announcement. A buyback authorization is a statement of intent, and
        a large share of announced programmes are never fully executed, so a company with a large announced
        programme may appear here with little or no spend. Announced programmes are served by the Corporate
        Actions events endpoint.

        ``GET /api/v11/enterprise/stock/{namespace}/{identifier}/buybacks/executions/``. Not charged. Plans:
        enterprise.

        Args:
            from_date: Inclusive start of the returned date window. Required - a missing value returns 400
                invalidDateRange. Also anchors instrument resolution: the instrument that owned the ticker at
                this date is the one the whole response describes. Format: YYYY-MM-DD.
            to_date: Inclusive end of the returned date window. Required - a missing value returns 400
                invalidDateRange. Format: YYYY-MM-DD.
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
            An ``OrtexResponse`` whose rows carry ``periodDate``, ``publishedAt``, ``remainingAuthorization``,
            ``shares``, ``sourceRef``, ``value``.
        """
        return self._call(
            "GET",
            "executions/",
            params={
                "from_date": date_param(from_date),
                "to_date": date_param(to_date),
                "page": page,
                "page_size": page_size,
            },
            metered=False,
        )


class StockCorporateActions(Resource):
    """``/api/v11/enterprise/stock/{namespace}/{identifier}/corporate_actions/``."""

    def events(
        self,
        *,
        from_date: DateLike,
        to_date: DateLike,
        types: str | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """Corporate Actions.

        API to retrieve a typed corporate-actions event timeline for a given ticker on a given exchange.

        This API merges every corporate-action family ORTEX tracks into one feed, sorted by event date (most
        recent first): stock splits (with lifecycle dates and ratio), dividends (including specials), M&A
        deals, spin-offs, buyback programs, index constituent changes, and lock-up expiries. Announced future
        events are included, so upcoming ex-dates appear alongside the historical record.

        ``GET /api/v11/enterprise/stock/{namespace}/{identifier}/corporate_actions/events/``. Not charged.
        Plans: enterprise.

        Args:
            from_date: Inclusive start of the returned date window. Required - a missing value returns 400
                invalidDateRange. Also anchors instrument resolution: the instrument that owned the ticker at
                this date is the one the whole response describes. Format: YYYY-MM-DD.
            to_date: Inclusive end of the returned date window. Required - a missing value returns 400
                invalidDateRange. Format: YYYY-MM-DD.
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
            An ``OrtexResponse`` whose rows carry ``actionType``, ``amount``, ``announcedDate``,
            ``companyRoles``, ``counterparties``, ``currency``, ``date``, ``description``, ``exDate``,
            ``isForward``, ``isSpecial``, ``payDate``, ``ratio``, ``recordDate``.
        """
        return self._call(
            "GET",
            "events/",
            params={
                "from_date": date_param(from_date),
                "to_date": date_param(to_date),
                "types": types,
                "page": page,
                "page_size": page_size,
            },
            metered=False,
        )


class StockDividends(Resource):
    """``/api/v11/enterprise/stock/{namespace}/{identifier}/dividends/``."""

    def forecast(
        self,
        *,
        num_events: int | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """Dividend forecast.

        An ORTEX dividend forecast is our expectation for one future dividend of one listing: when it will be
        declared, its ex-date, record date and pay date, and how much it will be. ORTEX forecasts every
        dividend-paying listing it covers and updates the forecasts every day from the listing's own payment
        history, its reported results and the market it trades in. Once the company declares the dividend, the
        row shows the declared amount, and the forecast it replaced in forecastBeforeDeclaration.

        This endpoint returns the listing's next events, nearest first: four by default, up to 24 with
        num_events. Declared events stay in the list until their ex-date has passed. The rows equal the retail
        forecast endpoint's for the same listing.

        ``GET /api/v11/enterprise/stock/{namespace}/{identifier}/dividends/forecast/``. Not charged. Plans:
        enterprise.

        Args:
            num_events: How many upcoming events to return, nearest first: 1 to 24; defaults to 4. Events
                after the eighth reach up to four calendar years ahead. Anything else returns 400
                invalidNumEvents.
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
            ``changePct``, ``companyAmountP50``, ``companyCurrency``, ``currency``, ``dateConfidence``,
            ``daysLate``, ``declarationBandDays``, ``declarationDate``, ``declaredAmount``, ``declaredAt``,
            ``declaredCurrency``, ``declaredVsForecast``, ``eventKey``, ``exBandDays``, ``exDate``,
            ``forecastAsOf``, ``forecastBeforeDeclaration``, ``frequency``, ``fxAsOf``, ``fxIndicative``,
            ``fxRate``, ``holdingsAmount``, ``holdingsAsOf``, ``holdingsCoveragePct``, ``kind``,
            ``optionsImplied``, ``outcome``, ``outcomeProbability``, ``pCut``, ``pHold``, ``pOmit``,
            ``pRaise``, ``pSpecial``, ``paidAmountP10``, ``paidAmountP50``, ``paidAmountP90``,
            ``paidCurrency``, ``payDate``, ``period``, ``recordDate``, ``reviewed``, ``sequence``, ``status``.
        """
        return self._call(
            "GET",
            "forecast/",
            params={
                "num_events": num_events,
                "page": page,
                "page_size": page_size,
            },
            metered=False,
        )

    def forecast_history(
        self,
        *,
        from_date: DateLike,
        to_date: DateLike,
        horizon: Literal["d1", "d30", "d7", "d90", "first"] | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """Dividend forecast history.

        Past ORTEX dividend forecasts for one listing, each beside what the company then declared. Every row
        is one event: the forecast as we made it at the chosen horizon, the declaration that resolved it, and
        whether the forecast was right. The rows equal the retail forecast history endpoint's for the same
        listing.

        ``GET /api/v11/enterprise/stock/{namespace}/{identifier}/dividends/forecast_history/``. Not charged.
        Plans: enterprise.

        Args:
            from_date: Inclusive start of the returned date window. Required - a missing value returns 400
                invalidDateRange. Also anchors instrument resolution: the instrument that owned the ticker at
                this date is the one the whole response describes. Format: YYYY-MM-DD.
            to_date: Inclusive end of the returned date window. Required - a missing value returns 400
                invalidDateRange. Format: YYYY-MM-DD.
            horizon: The horizon the forecasts were frozen at: first (the first forecast of the event), d90,
                d30, d7 or d1 (calendar days before the expected declaration date). Defaults to d30, the
                horizon the headline scorecard quotes. Any other value returns 400 invalidHorizon.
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
            An ``OrtexResponse`` whose rows carry ``actualOutcome``, ``amountExact``, ``amountP10``,
            ``amountP50``, ``amountP90``, ``amountWithin5Pct``, ``baseAmount``, ``changePct``, ``currency``,
            ``dateConfidence``, ``declarationBandDays``, ``declarationDate``, ``declaredAmount``,
            ``declaredAt``, ``declaredCurrency``, ``declaredExDate``, ``declaredPayDate``, ``declaredSource``,
            ``eventKey``, ``exBandDays``, ``exDate``, ``exDateExact``, ``exDateWithin3Days``,
            ``forecastAsOf``, ``frequency``, ``horizon``, ``kind``, ``optionsImplied``, ``origin``,
            ``outcome``, ``outcomeProbability``, ``pCut``, ``pHold``, ``pOmit``, ``pRaise``, ``pSpecial``,
            ``payDate``, ``period``, ``recordDate``, ``resolution``.
        """
        return self._call(
            "GET",
            "forecast_history/",
            params={
                "from_date": date_param(from_date),
                "to_date": date_param(to_date),
                "horizon": horizon,
                "page": page,
                "page_size": page_size,
            },
            metered=False,
        )

    def history(
        self,
        *,
        from_date: DateLike,
        to_date: DateLike,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """Dividends.

        API to retrieve dividend events for a given ticker on a given exchange.

        This API returns the full dividend history for the instrument - ex-date, pay date, record date,
        announcement date, the dividend amount (with net and gross amounts where reported), the payment
        currency, the payment frequency, and the dividend type. Announced future dividends are included, so
        upcoming ex-dates and pay dates appear alongside the historical record.

        ``GET /api/v11/enterprise/stock/{namespace}/{identifier}/dividends/history/``. Not charged. Plans:
        enterprise.

        Args:
            from_date: Inclusive start of the returned date window. Required - a missing value returns 400
                invalidDateRange. Also anchors instrument resolution: the instrument that owned the ticker at
                this date is the one the whole response describes. Format: YYYY-MM-DD.
            to_date: Inclusive end of the returned date window. Required - a missing value returns 400
                invalidDateRange. Format: YYYY-MM-DD.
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
            An ``OrtexResponse`` whose rows carry ``amount``, ``announcedDate``, ``currency``, ``declaredAt``,
            ``dividendType``, ``exDate``, ``frequency``, ``grossAmount``, ``isSpecial``, ``netAmount``,
            ``payDate``, ``recordDate``, ``source``, ``splitAdjustedAmount``.
        """
        return self._call(
            "GET",
            "history/",
            params={
                "from_date": date_param(from_date),
                "to_date": date_param(to_date),
                "page": page,
                "page_size": page_size,
            },
            metered=False,
        )


class StockEstimates(Resource):
    """``/api/v11/enterprise/stock/{namespace}/{identifier}/estimates/``."""

    def analyst_actions(
        self,
        *,
        from_date: DateLike,
        to_date: DateLike,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """Analyst Actions.

        Individual analyst actions published by contributing brokers on one stock: upgrades, downgrades,
        initiations of coverage, reiterations and price-target changes, from the ORTEX analyst archive (US
        listings, history from February 2012).

        ``GET /api/v11/enterprise/stock/{namespace}/{identifier}/estimates/analyst_actions/``. Not charged.
        Plans: enterprise.

        Args:
            from_date: Inclusive start of the returned date window. Required - a missing value returns 400
                invalidDateRange. Also anchors instrument resolution: the instrument that owned the ticker at
                this date is the one the whole response describes. Format: YYYY-MM-DD.
            to_date: Inclusive end of the returned date window. Required - a missing value returns 400
                invalidDateRange. Format: YYYY-MM-DD.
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
            An ``OrtexResponse`` whose rows carry ``action``, ``actionWording``, ``analyst``, ``currency``,
            ``date``, ``firm``, ``newPriceTarget``, ``newRating``, ``newRatingBucket``, ``priceTargetAction``,
            ``priceTargetChange``, ``priorPriceTarget``, ``priorRating``, ``priorRatingBucket``, ``time``,
            ``updatedAt``.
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
            metered=False,
        )

    def analyst_consensus(
        self,
        *,
        from_date: DateLike,
        to_date: DateLike,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """Analyst Consensus.

        Consensus analyst recommendations and price target for a single stock over a date window: for each
        weekday, how many contributing brokers' analysts rate the stock buy, outperform, hold, underperform or
        sell (or hold no opinion), the mean recommendation score, and the consensus 12-month price target with
        its spread. Each row is the value as of the end of its date: a revision made during the day counts
        toward that day's row.

        Weekends carry no rows. A weekday on which nothing was revised repeats the previous one's consensus,
        so the series is dense and a change can be read off by comparing consecutive dates.

        ``GET /api/v11/enterprise/stock/{namespace}/{identifier}/estimates/analyst_consensus/``. Not charged.
        Plans: enterprise.

        Args:
            from_date: Inclusive start of the returned date window. Required - a missing value returns 400
                invalidDateRange. Also anchors instrument resolution: the instrument that owned the ticker at
                this date is the one the whole response describes. Format: YYYY-MM-DD.
            to_date: Inclusive end of the returned date window. Required - a missing value returns 400
                invalidDateRange. Format: YYYY-MM-DD.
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
            An ``OrtexResponse`` whose rows carry ``currency``, ``date``, ``numAnalysts``, ``numBuy``,
            ``numHold``, ``numNoOpinion``, ``numOutperform``, ``numSell``, ``numUnderperform``,
            ``priceTargetAsOf``, ``priceTargetHigh``, ``priceTargetLow``, ``priceTargetMean``,
            ``priceTargetMedian``, ``priceTargetNumEstimates``, ``priceTargetStandardDeviation``,
            ``recommendationAsOf``, ``recommendationScore``.
        """
        return self._call(
            "GET",
            "analyst_consensus/",
            params={
                "from_date": date_param(from_date),
                "to_date": date_param(to_date),
                "page": page,
                "page_size": page_size,
            },
            metered=False,
        )

    def consensus(
        self,
        *,
        from_date: DateLike,
        to_date: DateLike,
        period_type: Literal["annual", "calendar_year", "quarterly"] | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """Consensus Estimates.

        Analyst consensus estimates for a single stock over a date window: for each weekday, the consensus
        EPS, revenue and EBITDA for each open forecast period as it stood that day. Weekends carry no rows
        (consensus is observed on weekdays); a weekday on which no estimate was revised repeats the previous
        one's consensus, so the series is dense and a change can be read off by comparing consecutive dates.

        A response holds several rows per date, one per open forecast period - up to four fiscal years, eight
        fiscal quarters and four calendar years ahead, and any period that has ended but is not yet reported.
        Every row states its period on both the fiscal and the calendar basis, because the two disagree for
        most companies: the quarter ending 31 December 2026 is Apple's fiscal FY27 Q1 and Microsoft's fiscal
        FY27 Q2. Use the calendar columns to compare across companies and the fiscal ones to line up against a
        company's own reporting; the period end date is the unambiguous key either way.

        ``GET /api/v11/enterprise/stock/{namespace}/{identifier}/estimates/consensus/``. Not charged. Plans:
        enterprise.

        Args:
            from_date: Inclusive start of the returned date window. Required - a missing value returns 400
                invalidDateRange. Also anchors instrument resolution: the instrument that owned the ticker at
                this date is the one the whole response describes. Format: YYYY-MM-DD.
            to_date: Inclusive end of the returned date window. Required - a missing value returns 400
                invalidDateRange. Format: YYYY-MM-DD.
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
            An ``OrtexResponse`` whose rows carry ``calendarQuarter``, ``calendarYear``, ``currency``,
            ``date``, ``ebitdaConsensusHigh``, ``ebitdaConsensusLow``, ``ebitdaConsensusMean``,
            ``ebitdaConsensusMedian``, ``ebitdaNumEstimates``, ``ebitdaStandardDeviation``,
            ``epsConsensusHigh``, ``epsConsensusLow``, ``epsConsensusMean``, ``epsConsensusMedian``,
            ``epsNumEstimates``, ``epsStandardDeviation``, ``estimateAsOf``, ``fiscalQuarter``,
            ``fiscalYear``, ``periodEndDate``, ``periodType``, ``revenueConsensusHigh``,
            ``revenueConsensusLow``, ``revenueConsensusMean``, ``revenueConsensusMedian``,
            ``revenueNumEstimates``, ``revenueStandardDeviation``.
        """
        return self._call(
            "GET",
            "consensus/",
            params={
                "from_date": date_param(from_date),
                "to_date": date_param(to_date),
                "period_type": period_type,
                "page": page,
                "page_size": page_size,
            },
            metered=False,
        )

    def reported_results(
        self,
        *,
        from_date: DateLike,
        to_date: DateLike,
        period_type: Literal["annual", "calendar_year", "quarterly"] | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """Reported Results.

        Reported results for a single stock: one row for each fiscal period the company reported inside the
        date window, with its reported EPS, revenue and EBITDA and the time the results were published.

        The figures are on the same basis as the Consensus Estimates endpoint (EPS normalized, not GAAP, and
        adjusted for later share splits), so a reported figure and the consensus for its period can be
        compared directly to measure an earnings surprise.

        ``GET /api/v11/enterprise/stock/{namespace}/{identifier}/estimates/reported_results/``. Not charged.
        Plans: enterprise.

        Args:
            from_date: Inclusive start of the returned date window. Required - a missing value returns 400
                invalidDateRange. Also anchors instrument resolution: the instrument that owned the ticker at
                this date is the one the whole response describes. Format: YYYY-MM-DD.
            to_date: Inclusive end of the returned date window. Required - a missing value returns 400
                invalidDateRange. Format: YYYY-MM-DD.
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
            An ``OrtexResponse`` whose rows carry ``calendarQuarter``, ``calendarYear``, ``currency``,
            ``date``, ``ebitdaActual``, ``epsActual``, ``fiscalQuarter``, ``fiscalYear``, ``periodEndDate``,
            ``periodType``, ``reportedAt``, ``revenueActual``.
        """
        return self._call(
            "GET",
            "reported_results/",
            params={
                "from_date": date_param(from_date),
                "to_date": date_param(to_date),
                "period_type": period_type,
                "page": page,
                "page_size": page_size,
            },
            metered=False,
        )


class StockEtf(Resource):
    """``/api/v11/enterprise/stock/{namespace}/{identifier}/etf/``."""

    def history(
        self,
        *,
        from_date: DateLike,
        to_date: DateLike | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """ETF history.

        One fund's daily net asset value, shares outstanding, net assets and flow over a date window, sourced
        from the issuer or the listing exchange. The timeseries counterpart of the daily endpoint: a row here
        equals the daily row for the same fund and date.

        Built for analysts and charting: name the fund by exchange and ticker, or by ISIN, state the window,
        and get every day in it. The response is uncharged (no credits) and the envelope's instrument block
        says exactly which fund was resolved, with its ortexFundId and the ORTEX exchange symbol and MIC its
        listing venue maps to.

        ``GET /api/v11/enterprise/stock/{namespace}/{identifier}/etf/history/``. Not charged. Plans:
        enterprise.

        Args:
            from_date: Inclusive start of the returned date window. Format: YYYY-MM-DD.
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
            An ``OrtexResponse`` whose rows carry ``assetsOrigin``, ``currency``, ``dataSource``, ``date``,
            ``flow``, ``nav``, ``navOrigin``, ``netAssets``, ``sharesOrigin``, ``sharesOutstanding``,
            ``updatedAt``.
        """
        return self._call(
            "GET",
            "history/",
            params={
                "from_date": date_param(from_date),
                "to_date": date_param(to_date),
                "page": page,
                "page_size": page_size,
            },
            metered=False,
        )

    def holders(
        self,
        *,
        from_date: DateLike,
        to_date: DateLike,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """ETF holders.

        Every exchange-traded fund position in a stock over a date window: one row per fund per holdings file
        that contains the stock, oldest date first, with each position as a percentage of the stock's shares
        outstanding.

        Rows are dated by the fund's own file, so funds that publish daily appear every day and a fund that
        publishes quarterly (SEC N-PORT) appears on its quarter ends. Only the file in force for each date is
        served. Uncharged.

        ``GET /api/v11/enterprise/stock/{namespace}/{identifier}/etf/holders/``. Not charged. Plans:
        enterprise.

        Args:
            from_date: Inclusive start of the returned date window. Required - a missing value returns 400
                invalidDateRange. Also anchors instrument resolution: the instrument that owned the ticker at
                this date is the one the whole response describes. Format: YYYY-MM-DD.
            to_date: Inclusive end of the returned date window. Required - a missing value returns 400
                invalidDateRange. Format: YYYY-MM-DD.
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
            An ``OrtexResponse`` whose rows carry ``asOfDate``, ``country``, ``dataSource``, ``exchange``,
            ``fetchedAt``, ``fundName``, ``isin``, ``marketValue``, ``ortexFundId``, ``pctSharesOutstanding``,
            ``shareClasses``, ``shares``, ``ticker``, ``weight``.
        """
        return self._call(
            "GET",
            "holders/",
            params={
                "from_date": date_param(from_date),
                "to_date": date_param(to_date),
                "page": page,
                "page_size": page_size,
            },
            metered=False,
        )

    def holdings(
        self,
        *,
        from_date: DateLike,
        to_date: DateLike | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """ETF holdings.

        One exchange-traded fund's holdings over a date window: every line of every holdings file the fund
        published in it, oldest file first and largest weight first within a file, with the file's provenance.

        The response is uncharged, and the instrument block says which fund was resolved.

        ``GET /api/v11/enterprise/stock/{namespace}/{identifier}/etf/holdings/``. Not charged. Plans:
        enterprise.

        Args:
            from_date: Inclusive start of the returned date window. Format: YYYY-MM-DD.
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
            An ``OrtexResponse`` whose rows carry ``asOfDate``, ``assetClass``, ``currency``, ``dataSource``,
            ``fetchedAt``, ``holdingCompositeFigi``, ``holdingExchange``, ``holdingFigi``, ``holdingIsin``,
            ``holdingMic``, ``holdingName``, ``holdingShareClassFigi``, ``holdingTicker``, ``marketValue``,
            ``ortexCid``, ``ortexSid``, ``ortexTid``, ``sector``, ``shares``, ``weight``.
        """
        return self._call(
            "GET",
            "holdings/",
            params={
                "from_date": date_param(from_date),
                "to_date": date_param(to_date),
                "page": page,
                "page_size": page_size,
            },
            metered=False,
        )

    def holdings_changes(
        self,
        *,
        from_date: DateLike,
        to_date: DateLike | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """ETF holdings changes.

        What one exchange-traded fund changed between two dates: holdings added, removed, and holdings whose
        share count or weight moved, comparing the fund's holdings file on ``from_date`` with its file on
        ``to_date``. Largest weight change first. Uncharged.

        ``GET /api/v11/enterprise/stock/{namespace}/{identifier}/etf/holdings_changes/``. Not charged. Plans:
        enterprise.

        Args:
            from_date: Inclusive start of the returned date window. Format: YYYY-MM-DD.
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
            An ``OrtexResponse`` whose rows carry ``assetClass``, ``change``, ``fromAsOfDate``,
            ``holdingExchange``, ``holdingIsin``, ``holdingMic``, ``holdingName``, ``holdingTicker``,
            ``marketValueAfter``, ``marketValueBefore``, ``ortexCid``, ``ortexSid``, ``ortexTid``,
            ``sharesAfter``, ``sharesBefore``, ``sharesChange``, ``toAsOfDate``, ``weightAfter``,
            ``weightBefore``, ``weightChange``.
        """
        return self._call(
            "GET",
            "holdings_changes/",
            params={
                "from_date": date_param(from_date),
                "to_date": date_param(to_date),
                "page": page,
                "page_size": page_size,
            },
            metered=False,
        )

    def implied_demand(
        self,
        *,
        from_date: DateLike,
        to_date: DateLike,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """ETF implied demand.

        Flow-implied passive demand: the buying or selling of a stock that ETF creations and redemptions
        implied on each date. When an ETF creates units it buys its basket and when it redeems it sells it, so
        each fund's daily flow (NAV times the change in units, in USD) times the stock's weight in that fund,
        summed over every ETF holding the stock, is the passive demand for it that day, in USD, in shares, and
        as a share of average daily volume and of shares outstanding.

        One row per date with ETF flows into or out of the stock, over a date window. Uncharged.

        ``GET /api/v11/enterprise/stock/{namespace}/{identifier}/etf/implied_demand/``. Not charged. Plans:
        enterprise.

        Args:
            from_date: Inclusive start of the returned date window. Required - a missing value returns 400
                invalidDateRange. Also anchors instrument resolution: the instrument that owned the ticker at
                this date is the one the whole response describes. Format: YYYY-MM-DD.
            to_date: Inclusive end of the returned date window. Required - a missing value returns 400
                invalidDateRange. Format: YYYY-MM-DD.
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
            An ``OrtexResponse`` whose rows carry ``advShares``, ``avgHoldingsAgeDays``, ``date``,
            ``fundCount``, ``impliedBuyUsd``, ``impliedNetShares``, ``impliedNetUsd``, ``impliedSellUsd``,
            ``maxHoldingsAgeDays``, ``pctAdv``, ``pctSharesOutstanding``, ``priceUsd``,
            ``shareBasedFundCount``, ``sharesOutstanding``, ``staleFundCount``.
        """
        return self._call(
            "GET",
            "implied_demand/",
            params={
                "from_date": date_param(from_date),
                "to_date": date_param(to_date),
                "page": page,
                "page_size": page_size,
            },
            metered=False,
        )


class StockEvents(Resource):
    """``/api/v11/enterprise/stock/{namespace}/{identifier}/events/``."""

    def earnings(
        self,
        *,
        from_date: DateLike,
        to_date: DateLike,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """Company Earnings.

        Earnings announcements for the company behind one instrument - past results and scheduled upcoming
        dates - with the announcement time where the company has published one.

        ``GET /api/v11/enterprise/stock/{namespace}/{identifier}/events/earnings/``. Not charged. Plans:
        enterprise.

        Args:
            from_date: Inclusive start of the returned date window. Required - a missing value returns 400
                invalidDateRange. Also anchors instrument resolution: the instrument that owned the ticker at
                this date is the one the whole response describes. Format: YYYY-MM-DD.
            to_date: Inclusive end of the returned date window. Required - a missing value returns 400
                invalidDateRange. Format: YYYY-MM-DD.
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
            An ``OrtexResponse`` whose rows carry ``datetime``, ``description``, ``estimatedDate``,
            ``eventTypeName``, ``title``.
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
            metered=False,
        )

    def government_trades(
        self,
        *,
        from_date: DateLike,
        to_date: DateLike,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """US Government Trades.

        Public securities transactions in one stock disclosed by members of the US government - congressional
        STOCK Act filings, executive-branch OGE Form 278-T reports and federal judges' periodic transaction
        reports.

        ``GET /api/v11/enterprise/stock/{namespace}/{identifier}/events/government_trades/``. Not charged.
        Plans: enterprise.

        Args:
            from_date: Inclusive start of the returned date window. Required - a missing value returns 400
                invalidDateRange. Also anchors instrument resolution: the instrument that owned the ticker at
                this date is the one the whole response describes. Format: YYYY-MM-DD.
            to_date: Inclusive end of the returned date window. Required - a missing value returns 400
                invalidDateRange. Format: YYYY-MM-DD.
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
            An ``OrtexResponse`` whose rows carry ``branch``, ``chamber``, ``committees``, ``filerName``,
            ``filerPhoto``, ``filerWebsite``, ``party``, ``publishedAt``, ``reportDate``, ``transactionDate``,
            ``transactionType``, ``usdValue``.
        """
        return self._call(
            "GET",
            "government_trades/",
            params={
                "from_date": date_param(from_date),
                "to_date": date_param(to_date),
                "page": page,
                "page_size": page_size,
            },
            metered=False,
        )


class StockFundamentals(Resource):
    """``/api/v11/enterprise/stock/{namespace}/{identifier}/fundamentals/``."""

    def balance(
        self,
        *,
        period: str,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """Balance Statement.

        The balance sheet for one reporting period: assets, liabilities and equity.

        ``GET /api/v11/enterprise/stock/{namespace}/{identifier}/fundamentals/balance/``. Not charged. Plans:
        enterprise.

        Args:
            period: The reporting period to return: a fiscal year as `YYYY` (e.g. `2023`) or a fiscal quarter
                as `YYYYQx` (e.g. `2024Q3`, x = 1-4; the `Q` may be lower case). A period beyond the company's
                latest reported one returns analyst estimates instead of actuals - see `estimatedValues` in
                the response.
                **Or ask for the latest reported figures** instead of naming a period, with either of two
                case-insensitive selectors:
                - `LASTY` - the most recent fiscal **year** with reported figures.
                - `LASTQ` - the most recent fiscal **quarter** with reported figures.
                Both resolve to actuals, never estimates (`estimatedValues: false`). The period they resolved
                to is reported back in `resolved.period`, while `request.period` echoes the selector you
                sent - so a stored request stays reproducible while you can still see which period answered
                it. A company with no reported figures at all returns an empty `200` with `meta.emptyReason`,
                not an error.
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
            An ``OrtexResponse`` whose rows carry ``fundamentals``.
        """
        return self._call(
            "GET",
            "balance/",
            params={
                "period": period,
                "page": page,
                "page_size": page_size,
            },
            metered=False,
        )

    def cash(
        self,
        *,
        period: str,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """Cash Flow Statement.

        The cash flow statement for one reporting period: operating, investing and financing activity.

        ``GET /api/v11/enterprise/stock/{namespace}/{identifier}/fundamentals/cash/``. Not charged. Plans:
        enterprise.

        Args:
            period: The reporting period to return: a fiscal year as `YYYY` (e.g. `2023`) or a fiscal quarter
                as `YYYYQx` (e.g. `2024Q3`, x = 1-4; the `Q` may be lower case). A period beyond the company's
                latest reported one returns analyst estimates instead of actuals - see `estimatedValues` in
                the response.
                **Or ask for the latest reported figures** instead of naming a period, with either of two
                case-insensitive selectors:
                - `LASTY` - the most recent fiscal **year** with reported figures.
                - `LASTQ` - the most recent fiscal **quarter** with reported figures.
                Both resolve to actuals, never estimates (`estimatedValues: false`). The period they resolved
                to is reported back in `resolved.period`, while `request.period` echoes the selector you
                sent - so a stored request stays reproducible while you can still see which period answered
                it. A company with no reported figures at all returns an empty `200` with `meta.emptyReason`,
                not an error.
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
            An ``OrtexResponse`` whose rows carry ``fundamentals``.
        """
        return self._call(
            "GET",
            "cash/",
            params={
                "period": period,
                "page": page,
                "page_size": page_size,
            },
            metered=False,
        )

    def income(
        self,
        *,
        period: str,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """Income Statement.

        The income statement for one reporting period: revenue down to earnings per share.

        ``GET /api/v11/enterprise/stock/{namespace}/{identifier}/fundamentals/income/``. Not charged. Plans:
        enterprise.

        Args:
            period: The reporting period to return: a fiscal year as `YYYY` (e.g. `2023`) or a fiscal quarter
                as `YYYYQx` (e.g. `2024Q3`, x = 1-4; the `Q` may be lower case). A period beyond the company's
                latest reported one returns analyst estimates instead of actuals - see `estimatedValues` in
                the response.
                **Or ask for the latest reported figures** instead of naming a period, with either of two
                case-insensitive selectors:
                - `LASTY` - the most recent fiscal **year** with reported figures.
                - `LASTQ` - the most recent fiscal **quarter** with reported figures.
                Both resolve to actuals, never estimates (`estimatedValues: false`). The period they resolved
                to is reported back in `resolved.period`, while `request.period` echoes the selector you
                sent - so a stored request stays reproducible while you can still see which period answered
                it. A company with no reported figures at all returns an empty `200` with `meta.emptyReason`,
                not an error.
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
            An ``OrtexResponse`` whose rows carry ``fundamentals``.
        """
        return self._call(
            "GET",
            "income/",
            params={
                "period": period,
                "page": page,
                "page_size": page_size,
            },
            metered=False,
        )

    def ratios(
        self,
        *,
        period: str,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """Financial Ratios.

        Margin, return, efficiency and leverage ratios derived from a company's financials for one reporting
        period.

        ``GET /api/v11/enterprise/stock/{namespace}/{identifier}/fundamentals/ratios/``. Not charged. Plans:
        enterprise.

        Args:
            period: The reporting period to return: a fiscal year as `YYYY` (e.g. `2023`) or a fiscal quarter
                as `YYYYQx` (e.g. `2024Q3`, x = 1-4; the `Q` may be lower case). A period beyond the company's
                latest reported one returns analyst estimates instead of actuals - see `estimatedValues` in
                the response.
                **Or ask for the latest reported figures** instead of naming a period, with either of two
                case-insensitive selectors:
                - `LASTY` - the most recent fiscal **year** with reported figures.
                - `LASTQ` - the most recent fiscal **quarter** with reported figures.
                Both resolve to actuals, never estimates (`estimatedValues: false`). The period they resolved
                to is reported back in `resolved.period`, while `request.period` echoes the selector you
                sent - so a stored request stays reproducible while you can still see which period answered
                it. A company with no reported figures at all returns an empty `200` with `meta.emptyReason`,
                not an error.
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
            An ``OrtexResponse`` whose rows carry ``fundamentals``.
        """
        return self._call(
            "GET",
            "ratios/",
            params={
                "period": period,
                "page": page,
                "page_size": page_size,
            },
            metered=False,
        )

    def summary(
        self,
        *,
        period: str,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """Summary.

        A one-page snapshot of a company's core financials for one reporting period: growth, margins,
        valuation multiples, leverage and cash flow.

        ``GET /api/v11/enterprise/stock/{namespace}/{identifier}/fundamentals/summary/``. Not charged. Plans:
        enterprise.

        Args:
            period: The reporting period to return: a fiscal year as `YYYY` (e.g. `2023`) or a fiscal quarter
                as `YYYYQx` (e.g. `2024Q3`, x = 1-4; the `Q` may be lower case). A period beyond the company's
                latest reported one returns analyst estimates instead of actuals - see `estimatedValues` in
                the response.
                **Or ask for the latest reported figures** instead of naming a period, with either of two
                case-insensitive selectors:
                - `LASTY` - the most recent fiscal **year** with reported figures.
                - `LASTQ` - the most recent fiscal **quarter** with reported figures.
                Both resolve to actuals, never estimates (`estimatedValues: false`). The period they resolved
                to is reported back in `resolved.period`, while `request.period` echoes the selector you
                sent - so a stored request stays reproducible while you can still see which period answered
                it. A company with no reported figures at all returns an empty `200` with `meta.emptyReason`,
                not an error.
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
            An ``OrtexResponse`` whose rows carry ``fundamentals``.
        """
        return self._call(
            "GET",
            "summary/",
            params={
                "period": period,
                "page": page,
                "page_size": page_size,
            },
            metered=False,
        )

    def valuation(
        self,
        *,
        period: str,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """Valuation Metrics.

        Valuation multiples for one reporting period, comparing market value to financial performance.

        ``GET /api/v11/enterprise/stock/{namespace}/{identifier}/fundamentals/valuation/``. Not charged.
        Plans: enterprise.

        Args:
            period: The reporting period to return: a fiscal year as `YYYY` (e.g. `2023`) or a fiscal quarter
                as `YYYYQx` (e.g. `2024Q3`, x = 1-4; the `Q` may be lower case). A period beyond the company's
                latest reported one returns analyst estimates instead of actuals - see `estimatedValues` in
                the response.
                **Or ask for the latest reported figures** instead of naming a period, with either of two
                case-insensitive selectors:
                - `LASTY` - the most recent fiscal **year** with reported figures.
                - `LASTQ` - the most recent fiscal **quarter** with reported figures.
                Both resolve to actuals, never estimates (`estimatedValues: false`). The period they resolved
                to is reported back in `resolved.period`, while `request.period` echoes the selector you
                sent - so a stored request stays reproducible while you can still see which period answered
                it. A company with no reported figures at all returns an empty `200` with `meta.emptyReason`,
                not an error.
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
            An ``OrtexResponse`` whose rows carry ``fundamentals``.
        """
        return self._call(
            "GET",
            "valuation/",
            params={
                "period": period,
                "page": page,
                "page_size": page_size,
            },
            metered=False,
        )


class StockInsiders(Resource):
    """``/api/v11/enterprise/stock/{namespace}/{identifier}/insiders/``."""

    def form144(
        self,
        *,
        from_date: DateLike,
        to_date: DateLike,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """Form 144 proposed sales.

        SEC Form 144 notices of proposed sales on one issuer over a filed-date window, newest filing first.

        A Form 144 names the issuer, so every listing of the company returns the same notices. The response's
        instrument block identifies the listing you asked for, once; the rows carry no issuer columns of their
        own.

        ``GET /api/v11/enterprise/stock/{namespace}/{identifier}/insiders/form144/``. Not charged. Plans:
        enterprise.

        Args:
            from_date: Inclusive start of the returned date window. Required - a missing value returns 400
                invalidDateRange. Also anchors instrument resolution: the instrument that owned the ticker at
                this date is the one the whole response describes. Format: YYYY-MM-DD.
            to_date: Inclusive end of the returned date window. Required - a missing value returns 400
                invalidDateRange. Format: YYYY-MM-DD.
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
            ``brokerName``, ``filedDate``, ``formType``, ``pctOfSharesOutstanding``, ``proceedsPast3Months``,
            ``relationship``, ``saleExchange``, ``secUrl``, ``securityClass``, ``sellerName``,
            ``sharesOutstanding``, ``sharesSoldPast3Months``, ``sharesToSell``.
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
            metered=False,
        )

    def global_transactions(
        self,
        *,
        from_date: DateLike,
        to_date: DateLike,
        transaction_type: str | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """Global insider transactions.

        Insider transactions from official registers outside the US and Canada on the company behind one
        listing, over a date window - the same rows as the global insider transactions feed.

        Every listing of the company answers with the same rows. The response's instrument block identifies
        the listing you asked for, once; the rows keep the register's own ISIN and LEI (the ISIN of the
        instrument traded, which may be an option or a bond) but no issuer identity columns.

        The rows are matched on the company, not the listing, so a region-restricted key allowed one listing
        (a US listing of a foreign issuer, say) receives the company's rows from its home register.

        ``GET /api/v11/enterprise/stock/{namespace}/{identifier}/insiders/global_transactions/``. Not charged.
        Plans: enterprise.

        Args:
            from_date: Inclusive start of the returned date window. Required - a missing value returns 400
                invalidDateRange. Also anchors instrument resolution: the instrument that owned the ticker at
                this date is the one the whole response describes. Format: YYYY-MM-DD.
            to_date: Inclusive end of the returned date window. Required - a missing value returns 400
                invalidDateRange. Format: YYYY-MM-DD.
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
            An ``OrtexResponse`` whose rows carry ``closelyAssociated``, ``country``, ``currency``, ``date``,
            ``evidence``, ``granularity``, ``insiderName``, ``insiderRole``, ``instrumentType``,
            ``isAmendment``, ``isin``, ``issuerLei``, ``natureCode``, ``natureDescription``, ``publishedAt``,
            ``significance``, ``sourceCode``, ``totalValue``, ``transactionDate``, ``transactionType``,
            ``unitPrice``, ``venue``, ``volume``.
        """
        return self._call(
            "GET",
            "global_transactions/",
            params={
                "from_date": date_param(from_date),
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
        date: DateLike | None = None,
        history: bool | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """Insider holdings.

        Insiders' stated positions in the company behind one listing, from official registers outside the US
        and Canada: the latest statement per insider by default - the same rows as the holdings feed. Every
        listing of the company answers with the same rows.

        The response's instrument block identifies the listing you asked for, once; the rows keep the
        register's own ISIN but no issuer identity columns.

        The rows are matched on the company, not the listing, so a region-restricted key allowed one listing
        (a US listing of a foreign issuer, say) receives the company's rows from its home register.

        ``GET /api/v11/enterprise/stock/{namespace}/{identifier}/insiders/holdings/``. Not charged. Plans:
        enterprise.

        Args:
            date: Returns the most recent snapshot on or before this date (format `yyyy-mm-dd`; defaults to
                the latest available). On a stock path, a ticker resolves to the listing that held it on this
                date, so a renamed or reused ticker names the company it named then.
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
            An ``OrtexResponse`` whose rows carry ``asOfDate``, ``basis``, ``closelyAssociated``, ``country``,
            ``insiderName``, ``insiderRole``, ``instrumentType``, ``isin``, ``percentHeld``, ``publishedAt``,
            ``sharesBefore``, ``sharesHeld``, ``sharesPledged``, ``sourceCode``.
        """
        return self._call(
            "GET",
            "holdings/",
            params={
                "date": date_param(date),
                "history": history,
                "page": page,
                "page_size": page_size,
            },
            metered=False,
        )

    def transactions(
        self,
        *,
        from_date: DateLike,
        to_date: DateLike,
        transaction_code: str | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """Insider transactions.

        The US insider transactions of one issuer over a filed-date window, from SEC Form 3, 4 and 5 filings -
        the same transaction lines as the insider transactions feed.

        A Form 4 is filed at the issuer level, so any listing of the company returns the same transactions.
        The response's instrument block identifies the listing you asked for, once; the rows carry no issuer
        identity columns of their own.

        ``GET /api/v11/enterprise/stock/{namespace}/{identifier}/insiders/transactions/``. Not charged. Plans:
        enterprise.

        Args:
            from_date: Inclusive start of the returned date window. Required - a missing value returns 400
                invalidDateRange. Also anchors instrument resolution: the instrument that owned the ticker at
                this date is the one the whole response describes. Format: YYYY-MM-DD.
            to_date: Inclusive end of the returned date window. Required - a missing value returns 400
                invalidDateRange. Format: YYYY-MM-DD.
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
            An ``OrtexResponse`` whose rows carry ``acquiredDisposed``, ``directOrIndirect``, ``filedDate``,
            ``formType``, ``insiderCik``, ``insiderName``, ``is10b51Plan``, ``isDerivative``, ``isDirector``,
            ``isOfficer``, ``isTenPercentOwner``, ``officerTitle``, ``pricePerShare``, ``secUrl``,
            ``securityTitle``, ``shares``, ``sharesOwnedAfter``, ``significance``, ``transactionCode``,
            ``transactionDate``, ``value``.
        """
        return self._call(
            "GET",
            "transactions/",
            params={
                "from_date": date_param(from_date),
                "to_date": date_param(to_date),
                "transaction_code": transaction_code,
                "page": page,
                "page_size": page_size,
            },
            metered=False,
        )


class StockInstitutional(Resource):
    """``/api/v11/enterprise/stock/{namespace}/{identifier}/institutional/``."""

    def holders(
        self,
        *,
        report_period: DateLike | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """Institutional holders.

        The investment managers holding a stock at one quarter end, from their SEC Form 13F reports, with each
        manager's change from the previous quarter end. Uncharged.

        The response's instrument block identifies the listing you asked for, once; the rows describe the
        managers.

        ``GET /api/v11/enterprise/stock/{namespace}/{identifier}/institutional/holders/``. Not charged. Plans:
        enterprise.

        Args:
            report_period: The 13F report period: a calendar quarter end (YYYY-03-31, YYYY-06-30, YYYY-09-30
                or YYYY-12-31). Defaults to the latest quarter whose 45-day filing deadline has passed. A
                quarter still inside its filing window returns the reports filed so far; a future quarter end
                returns an empty result.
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
            An ``OrtexResponse`` whose rows carry ``action``, ``filedDate``, ``isAmended``, ``managerCik``,
            ``managerName``, ``priorShares``, ``reportPeriod``, ``secUrl``, ``shares``, ``sharesChange``,
            ``sharesChangePct``, ``valueUsd``.
        """
        return self._call(
            "GET",
            "holders/",
            params={
                "report_period": date_param(report_period),
                "page": page,
                "page_size": page_size,
            },
            metered=False,
        )


class StockMarketIntelligence(Resource):
    """``/api/v11/enterprise/stock/{namespace}/{identifier}/market_intelligence/``."""

    def content(
        self,
        *,
        from_date: DateLike,
        to_date: DateLike,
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
        """Content for a Stock.

        ORTEX Market Intelligence content about one instrument - pulses, weekly digests, trader notes,
        earnings previews, convergence reports and market commentary - published inside a date window, newest
        first.

        Content matches when the instrument is its primary subject or when its body mentions the instrument,
        so digests and commentary that referenced it in passing are included. Each row names its own primary
        instrument, which is not always the one you asked for.

        ``GET /api/v11/enterprise/stock/{namespace}/{identifier}/market_intelligence/content/``. Not charged.
        Plans: enterprise.

        Args:
            from_date: Inclusive start of the returned date window. Required - a missing value returns 400
                invalidDateRange. Also anchors instrument resolution: the instrument that owned the ticker at
                this date is the one the whole response describes. Format: YYYY-MM-DD.
            to_date: Inclusive end of the returned date window. Required - a missing value returns 400
                invalidDateRange. Format: YYYY-MM-DD.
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
                "from_date": date_param(from_date),
                "to_date": date_param(to_date),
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
        """Stock Report for a Stock.

        The published Stock Report for the company behind one listing: a weekly long-form analytical write-up
        generated from ORTEX data, delivered as Markdown. Name the company by any of its listings; every
        listing of a company answers with the same report.

        Enterprise keys receive the full article body.

        ``GET /api/v11/enterprise/stock/{namespace}/{identifier}/market_intelligence/stock_reports/``. Not
        charged. Plans: enterprise.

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


class StockOptions(Resource):
    """``/api/v11/enterprise/stock/{namespace}/{identifier}/options/``."""

    def chain(
        self,
        *,
        expiry: DateLike,
        date: DateLike | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """Option Chain.

        Retrieve the complete option chain for a ticker on one expiry date.

        ``GET /api/v11/enterprise/stock/{namespace}/{identifier}/options/chain/``. Not charged. Plans:
        enterprise.

        Args:
            expiry: The expiry date of the option chain to return. Format: YYYY-MM-DD.
            date: Returns the most recent snapshot on or before this date (format `yyyy-mm-dd`; defaults to
                the latest available). On a stock path, a ticker resolves to the listing that held it on this
                date, so a renamed or reused ticker names the company it named then.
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
            An ``OrtexResponse`` whose rows carry ``askPrice``, ``askSize``, ``bidPrice``, ``bidSize``,
            ``lastPrice``, ``lastSize``, ``oi``, ``optionType``, ``strikePrice``, ``updatedDate``, ``volume``.
        """
        return self._call(
            "GET",
            "chain/",
            params={
                "expiry": date_param(expiry),
                "date": date_param(date),
                "page": page,
                "page_size": page_size,
            },
            metered=False,
        )

    def details(
        self,
        *,
        parameter_name: Literal[
            "ask_price",
            "ask_size",
            "bid_price",
            "bid_size",
            "delta",
            "gamma",
            "implied_vol",
            "last_price",
            "last_size",
            "oi",
            "put_call_oi_ratio",
            "put_call_volume_ratio",
            "rho",
            "theta",
            "vega",
            "volume",
        ],
        date: DateLike | None = None,
        num_strikes: int | None = None,
        all_data: bool | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """Option Details.

        Retrieve one option-data field for a ticker, listed by expiry date and then strike price. Select the
        field with the required 'parameter_name' query parameter.

        ``GET /api/v11/enterprise/stock/{namespace}/{identifier}/options/details/``. Not charged. Plans:
        enterprise.

        Args:
            parameter_name: The option-data field to return, for every expiry and strike.
            date: Returns the most recent snapshot on or before this date (format `yyyy-mm-dd`; defaults to
                the latest available). On a stock path, a ticker resolves to the listing that held it on this
                date, so a renamed or reused ticker names the company it named then.
            num_strikes: Number of strikes returned each side of the at-the-money strike (default: 20,
                maximum: 500). Ignored when 'all_data' is true.
            all_data: Set to true to return the complete option chain with no strike window applied (overrides
                'num_strikes').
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
            An ``OrtexResponse`` whose rows carry ``expiries``.
        """
        return self._call(
            "GET",
            "details/",
            params={
                "parameter_name": parameter_name,
                "date": date_param(date),
                "num_strikes": num_strikes,
                "all_data": all_data,
                "page": page,
                "page_size": page_size,
            },
            metered=False,
        )

    def expiries(
        self,
        *,
        from_date: DateLike,
        to_date: DateLike,
        date: DateLike | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """Option Expiries.

        Retrieve every tradeable option expiry date for a ticker. Two kinds of date are left out: expiries
        backed by only a strike or two, which are a data artifact rather than a real listing, and expiries
        whose contracts are all unquoted - they carry open interest but have no bid or ask, so no chain, price
        or implied volatility exists for them.

        ``GET /api/v11/enterprise/stock/{namespace}/{identifier}/options/expiries/``. Not charged. Plans:
        enterprise.

        Args:
            from_date: Inclusive start of the returned date window. Required - a missing value returns 400
                invalidDateRange. Also anchors instrument resolution: the instrument that owned the ticker at
                this date is the one the whole response describes. Format: YYYY-MM-DD.
            to_date: Inclusive end of the returned date window. Required - a missing value returns 400
                invalidDateRange. Format: YYYY-MM-DD.
            date: Returns the most recent snapshot on or before this date (format `yyyy-mm-dd`; defaults to
                the latest available). On a stock path, a ticker resolves to the listing that held it on this
                date, so a renamed or reused ticker names the company it named then.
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
            An ``OrtexResponse`` whose rows carry ``expDate``.
        """
        return self._call(
            "GET",
            "expiries/",
            params={
                "from_date": date_param(from_date),
                "to_date": date_param(to_date),
                "date": date_param(date),
                "page": page,
                "page_size": page_size,
            },
            metered=False,
        )

    def flow(
        self,
        *,
        from_date: DateLike,
        to_date: DateLike,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """Options Flow.

        Every options flow print on one underlying - sweeps, blocks and large prints - with the quote it
        traded against and whether the buyer or the seller initiated it.

        Use from_date and to_date to select the US/Eastern sessions (at most 31 days per request); rows are
        oldest first. The rows are the region endpoint's rows for this listing, without the identity block
        (the envelope's instrument block identifies the listing once).

        ``GET /api/v11/enterprise/stock/{namespace}/{identifier}/options/flow/``. Not charged. Plans:
        enterprise.

        Args:
            from_date: Inclusive start of the returned date window. Required - a missing value returns 400
                invalidDateRange. Also anchors instrument resolution: the instrument that owned the ticker at
                this date is the one the whole response describes. Format: YYYY-MM-DD.
            to_date: Inclusive end of the returned date window. Required - a missing value returns 400
                invalidDateRange. Format: YYYY-MM-DD.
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
            ``bidAtExecution``, ``breakEven``, ``contract``, ``daysToExpiry``, ``executionSide``, ``expiry``,
            ``fillPosition``, ``optionType``, ``ortexBetDirection``, ``premiumUsd``, ``printType``,
            ``sentiment``, ``sizeContracts``, ``spreadAtExecution``, ``strike``, ``timestamp``, ``tradeDate``,
            ``underlyingPrice``.
        """
        return self._call(
            "GET",
            "flow/",
            params={
                "from_date": date_param(from_date),
                "to_date": date_param(to_date),
                "page": page,
                "page_size": page_size,
            },
            metered=False,
        )

    def flow_summary(
        self,
        *,
        from_date: DateLike,
        to_date: DateLike,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """Options Flow Summary.

        One row per session summarizing the options flow on one underlying: how many sweeps, blocks and large
        prints, how much premium, how much of it the buyer or the seller initiated, and the ORTEX directional
        flow score.

        Use from_date and to_date to select the US/Eastern sessions (at most 92 days per request). The rows
        are the region endpoint's rows for this listing, without the identity block.

        ``GET /api/v11/enterprise/stock/{namespace}/{identifier}/options/flow_summary/``. Not charged. Plans:
        enterprise.

        Args:
            from_date: Inclusive start of the returned date window. Required - a missing value returns 400
                invalidDateRange. Also anchors instrument resolution: the instrument that owned the ticker at
                this date is the one the whole response describes. Format: YYYY-MM-DD.
            to_date: Inclusive end of the returned date window. Required - a missing value returns 400
                invalidDateRange. Format: YYYY-MM-DD.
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
            ``buyerPremiumPct``, ``large``, ``midPremiumPct``, ``ortexBullishPremiumPct``,
            ``ortexBullishPrintsPct``, ``ortexFlowScore``, ``premiumUsd``, ``prints``, ``sellerPremiumPct``,
            ``sweeps``, ``tradeDate``, ``unusualSweeps``.
        """
        return self._call(
            "GET",
            "flow_summary/",
            params={
                "from_date": date_param(from_date),
                "to_date": date_param(to_date),
                "page": page,
                "page_size": page_size,
            },
            metered=False,
        )

    def moneyness_ts(
        self,
        *,
        from_date: DateLike,
        to_date: DateLike,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """Option Moneyness.

        Track the out-of-the-money (OTM) share of a ticker's options open interest and volume, day by day.

        A call is out-of-the-money when its strike is above the closing price on that date; a put when its
        strike is below it. All expiries are included, and each percentage is measured against that side's
        total open interest (or volume) for the same date.

        The ticker in the path names the listing that held it on from_date (or to_date when from_date is
        omitted), so a reused or renamed ticker returns the instrument that traded under it in your window.

        ``GET /api/v11/enterprise/stock/{namespace}/{identifier}/options/moneyness_ts/``. Not charged. Plans:
        enterprise.

        Args:
            from_date: Inclusive start of the returned date window. Required - a missing value returns 400
                invalidDateRange. Also anchors instrument resolution: the instrument that owned the ticker at
                this date is the one the whole response describes. Format: YYYY-MM-DD.
            to_date: Inclusive end of the returned date window. Required - a missing value returns 400
                invalidDateRange. Format: YYYY-MM-DD.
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
            An ``OrtexResponse`` whose rows carry ``date``, ``otmCallOi``, ``otmCallPctOi``,
            ``otmCallPctVolume``, ``otmCallVolume``, ``otmPutOi``, ``otmPutPctOi``, ``otmPutPctVolume``,
            ``otmPutVolume``.
        """
        return self._call(
            "GET",
            "moneyness_ts/",
            params={
                "from_date": date_param(from_date),
                "to_date": date_param(to_date),
                "page": page,
                "page_size": page_size,
            },
            metered=False,
        )

    def open_interest_ts(
        self,
        *,
        from_date: DateLike,
        to_date: DateLike,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """Option Open Interest.

        Track a ticker's options open interest day by day: total open interest across all of its listed calls,
        all of its listed puts, and the two together.

        History runs from January 2012 for US-listed options, with a gap from July 2012 to March 2013 where
        the source chains are missing. The last three months are recalculated several times a day, so recent
        rows can be revised.

        ``GET /api/v11/enterprise/stock/{namespace}/{identifier}/options/open_interest_ts/``. Not charged.
        Plans: enterprise.

        Args:
            from_date: Inclusive start of the returned date window. Required - a missing value returns 400
                invalidDateRange. Also anchors instrument resolution: the instrument that owned the ticker at
                this date is the one the whole response describes. Format: YYYY-MM-DD.
            to_date: Inclusive end of the returned date window. Required - a missing value returns 400
                invalidDateRange. Format: YYYY-MM-DD.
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
            An ``OrtexResponse`` whose rows carry ``callOi``, ``date``, ``putOi``, ``totalOi``.
        """
        return self._call(
            "GET",
            "open_interest_ts/",
            params={
                "from_date": date_param(from_date),
                "to_date": date_param(to_date),
                "page": page,
                "page_size": page_size,
            },
            metered=False,
        )

    def pcr(
        self,
        *,
        date: DateLike | None = None,
        days_fwd: int | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """Option PCR Sentiment.

        Compare a ticker's put/call ratio, by open interest and by volume, across the most recent option-data
        snapshot, the trading day before it, and a week before that.

        ``GET /api/v11/enterprise/stock/{namespace}/{identifier}/options/pcr/``. Not charged. Plans:
        enterprise.

        Args:
            date: Returns the most recent snapshot on or before this date (format `yyyy-mm-dd`; defaults to
                the latest available). On a stock path, a ticker resolves to the listing that held it on this
                date, so a renamed or reused ticker names the company it named then.
            days_fwd: Only consider contracts expiring within this many days. Defaults to 1000.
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
            An ``OrtexResponse`` whose rows carry ``currentDate``, ``pastDate``, ``pcrOiCurrent``,
            ``pcrOiPast``, ``pcrOiWeekAgo``, ``pcrVolCurrent``, ``pcrVolPast``, ``pcrVolWeekAgo``.
        """
        return self._call(
            "GET",
            "pcr/",
            params={
                "date": date_param(date),
                "days_fwd": days_fwd,
                "page": page,
                "page_size": page_size,
            },
            metered=False,
        )

    def pcr_ts(
        self,
        *,
        from_date: DateLike,
        to_date: DateLike,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """Option PCR.

        Track a ticker's put/call ratio, by open interest and by volume, day by day.

        ``GET /api/v11/enterprise/stock/{namespace}/{identifier}/options/pcr_ts/``. Not charged. Plans:
        enterprise.

        Args:
            from_date: Inclusive start of the returned date window. Required - a missing value returns 400
                invalidDateRange. Also anchors instrument resolution: the instrument that owned the ticker at
                this date is the one the whole response describes. Format: YYYY-MM-DD.
            to_date: Inclusive end of the returned date window. Required - a missing value returns 400
                invalidDateRange. Format: YYYY-MM-DD.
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
            An ``OrtexResponse`` whose rows carry ``date``, ``pcr``, ``pcrVolume``.
        """
        return self._call(
            "GET",
            "pcr_ts/",
            params={
                "from_date": date_param(from_date),
                "to_date": date_param(to_date),
                "page": page,
                "page_size": page_size,
            },
            metered=False,
        )


class StockPeers(Resource):
    """``/api/v11/enterprise/stock/{namespace}/{identifier}/peers/``."""

    def ranked(
        self,
        *,
        country: str | None = None,
        num_peers: int | None = None,
        model: Literal["linear", "power", "softmax"] | None = None,
        source: Literal["business", "market", "price_correlation"] | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """Peers.

        Identify a stock's peer companies, with each peer's latest price moves next to the stock's own. Two
        kinds of peer are served. Business peers (the default) are the company's closest listed competitors
        and comparable businesses, ranked by how close the businesses are: use them to see who a company
        competes with. Price-correlation peers (source=price_correlation, or source=market where enabled) are
        the companies whose share prices have historically moved most closely with the stock, ranked by price
        correlation: use them for trading and risk work. The Peers page of the ORTEX platform offers the same
        choice with the same default.

        The Peer Rating is the strength of the relationship, 0 to 100, higher being closer. For business peers
        it is how close the two businesses are, raised when each company counts the other as a peer; for
        price_correlation and market peers it is the historical price correlation. The Effect Score combines
        the Peer Rating with the peer's one-week price move, to spot the most significant peer moves over the
        last week.

        ``GET /api/v11/enterprise/stock/{namespace}/{identifier}/peers/ranked/``. Not charged. Plans:
        enterprise.

        Args:
            country: Limit the result to one country, as an ISO 3166-1 alpha-2 code (case-insensitive). Omit
                it for every country covered. A code that is not covered returns 400 invalidCountry, whose
                message lists the codes that are valid.
            num_peers: Number of peers to return: the top N by correlation, 1 to 1000; defaults to 100.
                Anything else returns 400 invalidNumPeers. (v1 called this weight.)
            model: How correlation weight is distributed across the returned peers. Negative correlations are
                clamped to zero before weighting. linear (the default): weight is proportional to the raw
                correlation. power: each correlation is raised to the power 1.25 before normalizing, which
                separates strong peers from weak ones without collapsing the lower-ranked ones. softmax: a
                softmax over correlations scaled by a temperature of 0.1, which concentrates weight on the
                strongest peers. Values are lower case and case-sensitive, as in v1; any other value returns
                400 invalidModel.
            source: Which peer set to return. business: the companies' closest listed business peers, the
                competitors named in their own annual reports and comparable businesses, ranked by how close
                the businesses are. price_correlation: companies in the same industry group, ranked by how
                closely their share prices have moved with the stock (named gics until 2026-11-10, which is
                still accepted). market: peers correlated within theme and size universes derived from the
                company's reported business segments; it is not offered in every environment. Omitted,
                business is served where the stock has business peers and price_correlation otherwise;
                resolved.source and each row's peerSource say which. A set asked for by name is served as
                asked and never swapped. Any other value, or market where it is not enabled, returns 400
                invalidSource.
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
            An ``OrtexResponse`` whose rows carry ``effectScore``, ``lastClose``, ``oneDayChangePct``,
            ``oneWeekChangePct``, ``ortexCid``, ``ortexSid``, ``ortexTid``, ``peerCurrency``,
            ``peerExchange``, ``peerLastClose``, ``peerOneDayChangePct``, ``peerOneWeekChangePct``,
            ``peerRating``, ``peerSource``, ``peerTicker``, ``peerWeighting``, ``via``.
        """
        return self._call(
            "GET",
            "ranked/",
            params={
                "country": country,
                "num_peers": num_peers,
                "model": model,
                "source": source,
                "page": page,
                "page_size": page_size,
            },
            metered=False,
        )


class StockReference(Resource):
    """``/api/v11/enterprise/stock/{namespace}/{identifier}/reference/``."""

    def closing_prices(
        self,
        *,
        from_date: DateLike,
        to_date: DateLike,
        split_adjusted: bool | None = None,
        volume_from_all_exchanges: bool | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """Closing Prices.

        Daily open, high, low and close prices with traded volume for a listed equity - the foundation for
        backtests, technical indicators and your own return calculations. One row is returned per trading day
        in your requested window.

        The ticker in the path names the listing that held it on from_date, so a reused or renamed ticker
        returns the instrument that traded under it in your window. The envelope's instrument block says which
        listing that is.

        Prices and volume are restated into today's terms by default, so a price from before a split is
        directly comparable with a current one. Pass split_adjusted=false to receive them as they actually
        traded on the day.

        Volume is the requested listing's own by default. Pass volume_from_all_exchanges=true for the total
        traded across every listing of the same security; prices always come from the requested listing.

        ``GET /api/v11/enterprise/stock/{namespace}/{identifier}/reference/closing_prices/``. Not charged.
        Plans: enterprise.

        Args:
            from_date: Inclusive start of the returned date window. Required - a missing value returns 400
                invalidDateRange. Also anchors instrument resolution: the instrument that owned the ticker at
                this date is the one the whole response describes. Format: YYYY-MM-DD.
            to_date: Inclusive end of the returned date window. Required - a missing value returns 400
                invalidDateRange. Format: YYYY-MM-DD.
            split_adjusted: Whether share counts - and, on the closing-prices endpoints, prices and volumes -
                are adjusted to today's terms (default) or returned as-was on the data date. Pass false for
                unadjusted (as-was) values.
            volume_from_all_exchanges: Whether volume is the total traded across every listing of the security
                (true) or on the requested listing only (false, the default). Prices always come from the
                requested listing.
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
            An ``OrtexResponse`` whose rows carry ``close``, ``currency``, ``date``, ``high``, ``low``,
            ``open``, ``volume``.
        """
        return self._call(
            "GET",
            "closing_prices/",
            params={
                "from_date": date_param(from_date),
                "to_date": date_param(to_date),
                "split_adjusted": split_adjusted,
                "volume_from_all_exchanges": volume_from_all_exchanges,
                "page": page,
                "page_size": page_size,
            },
            metered=False,
        )

    def free_float(
        self,
        *,
        from_date: DateLike,
        to_date: DateLike,
        split_adjusted: bool | None = None,
        point_in_time: bool | None = None,
        min_lag_days: int | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """Free Float.

        Track how a company's share capital has changed over time. This endpoint returns the total shares
        outstanding alongside the portion of them that actually trades freely, so you can size a position
        against the shares genuinely available rather than against the whole issued capital.

        One row is returned per change. Each row states the values that took effect on its date and held until
        the next row, so a quiet period produces no rows rather than repeated identical ones. The first row is
        dated at the start of your requested window and carries the values that were already in effect when it
        opened.

        Share counts are restated into today's capital structure by default, so a figure from before a split
        is directly comparable with a current one. Pass split_adjusted=false to receive the counts as they
        stood on the day, which is what you need to reconcile against a historical filing. The free float
        percentage is a ratio of two share counts, so a split moves both sides equally and it is unaffected
        either way.

        Much of the older history comes from quarterly reports: each figure is dated at the end of the quarter
        it describes, but it was only published weeks later. That is the right date for reading the history,
        and the wrong one for a backtest, which would see each figure before the market could. Pass
        point_in_time=true to date every figure from when it could first have been known: the first report the
        company filed for a period covering that date, or 180 days after that date where no such report is on
        record. A figure that was overtaken by a newer one before it became known is left out, so the series
        never steps back to older information. Figures captured on the day they were published keep their
        date. Add min_lag_days to require a longer minimum delay on the late-published figures.

        ``GET /api/v11/enterprise/stock/{namespace}/{identifier}/reference/free_float/``. Not charged. Plans:
        enterprise.

        Args:
            from_date: Inclusive start of the returned date window. Required - a missing value returns 400
                invalidDateRange. Also anchors instrument resolution: the instrument that owned the ticker at
                this date is the one the whole response describes. Format: YYYY-MM-DD.
            to_date: Inclusive end of the returned date window. Required - a missing value returns 400
                invalidDateRange. Format: YYYY-MM-DD.
            split_adjusted: Whether share counts - and, on the closing-prices endpoints, prices and volumes -
                are adjusted to today's terms (default) or returned as-was on the data date. Pass false for
                unadjusted (as-was) values.
            point_in_time: Serve each value from the date it could first have been known, for backtesting
                without look-ahead. Historic quarterly values are dated at the period end but were published
                later; with true, each one starts at the first report the company filed for a period covering
                that date (or 180 days after it where no such report is on record), and a value superseded
                before it became known is left out. Values captured on the day they were published keep their
                date. Default false. Any other value returns 400 invalidPointInTime.
            min_lag_days: With point_in_time=true, a minimum number of days between the date a historic value
                is about and the date it is served from, on top of its filing date. A whole number from 0 to
                365; default 0. Values captured on the day they were published are not lagged. Returns 400
                invalidMinLagDays when out of range, or when point_in_time is not true.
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
            An ``OrtexResponse`` whose rows carry ``date``, ``freeFloatPct``, ``freeFloatShares``,
            ``sharesOutstanding``.
        """
        return self._call(
            "GET",
            "free_float/",
            params={
                "from_date": date_param(from_date),
                "to_date": date_param(to_date),
                "split_adjusted": split_adjusted,
                "point_in_time": point_in_time,
                "min_lag_days": min_lag_days,
                "page": page,
                "page_size": page_size,
            },
            metered=False,
        )

    def isin_history(
        self,
        *,
        from_date: DateLike,
        to_date: DateLike,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """ISIN History.

        See every ISIN a security has carried and the dates each one applied. An ISIN changes on a reverse
        split, a redomiciliation or a reorganization, and a system keyed on ISIN needs the full list to join
        today's holdings to yesterday's history.

        One row is returned per ISIN span. Rows carry their real dates: from_date is the day the ISIN took
        effect even when that is before your requested window, and to_date is null while the ISIN still
        applies. Your window selects which rows are returned (any row that overlaps it), it does not re-date
        them. A change that has been announced but is not yet effective has a from_date in the future and is
        only returned when your to_date reaches it.

        An ISIN belongs to the security, not to a listing, so every listing of the same security returns the
        same rows, and identifying the stock by security id (stock/sid/3001547/isin_history) is the direct way
        in. The from_date you pass still anchors which listing is resolved, exactly as on every other stock
        endpoint.

        ``GET /api/v11/enterprise/stock/{namespace}/{identifier}/reference/isin_history/``. Not charged.
        Plans: enterprise.

        Args:
            from_date: Inclusive start of the returned date window. Required - a missing value returns 400
                invalidDateRange. Also anchors instrument resolution: the instrument that owned the ticker at
                this date is the one the whole response describes. Format: YYYY-MM-DD.
            to_date: Inclusive end of the returned date window. Required - a missing value returns 400
                invalidDateRange. Format: YYYY-MM-DD.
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
            An ``OrtexResponse`` whose rows carry ``fromDate``, ``isin``, ``toDate``.
        """
        return self._call(
            "GET",
            "isin_history/",
            params={
                "from_date": date_param(from_date),
                "to_date": date_param(to_date),
                "page": page,
                "page_size": page_size,
            },
            metered=False,
        )

    def listings(
        self,
        *,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """Listings.

        See every listing of the security behind a stock path: each exchange it trades on, with the ticker,
        MICs, currency and identifiers of that line. Call it with any form of stock path, for example
        stock/isin/GB00BH4HKS39/reference/listings to find every line of the security holding that ISIN, or
        stock/LSE/VOD/reference/listings to find the other venues of a ticker you already have.

        A stock path that names a security rather than a listing (an ISIN, an ortexSid, an ortexCid or a
        share-class FIGI) answers every other stock endpoint for the security's main listing only. To get
        another listing's data, take its ortexTid, or its exchangeSymbol and ticker, from a row here and use
        it as the stock path: stock/tid/{ortexTid}/... or stock/{exchangeSymbol}/{ticker}/....

        Rows are the active listings of one security that carry a ticker: the primary listing first, then by
        exchange importance, then by exchange symbol. On a company path (cid) the company's primary security
        is used; the company's other share classes have their own ISINs and their own listings. There is no
        date window: the listing set is as it stands today.

        ``GET /api/v11/enterprise/stock/{namespace}/{identifier}/reference/listings/``. Not charged. Plans:
        enterprise.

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
            An ``OrtexResponse`` whose rows carry ``country``, ``currency``, ``exchangeName``,
            ``exchangeSymbol``, ``figi``, ``isPrimary``, ``mic``, ``operatingMic``, ``ortexCid``,
            ``ortexSid``, ``ortexTid``, ``ticker``.
        """
        return self._call(
            "GET",
            "listings/",
            params={
                "page": page,
                "page_size": page_size,
            },
            metered=False,
        )

    def market_cap(
        self,
        *,
        from_date: DateLike,
        to_date: DateLike,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """Market Cap.

        Follow a company's total market value day by day. Market capitalisation is reported in the
        instrument's own trading currency and, where an exchange rate is available, converted to US dollars so
        you can compare listings across markets on one scale.

        Market cap needs no split adjustment. A split multiplies the share count and divides the price by the
        same factor, so the value they multiply out to is unchanged and a figure from before a split is
        already comparable with a current one.

        ``GET /api/v11/enterprise/stock/{namespace}/{identifier}/reference/market_cap/``. Not charged. Plans:
        enterprise.

        Args:
            from_date: Inclusive start of the returned date window. Required - a missing value returns 400
                invalidDateRange. Also anchors instrument resolution: the instrument that owned the ticker at
                this date is the one the whole response describes. Format: YYYY-MM-DD.
            to_date: Inclusive end of the returned date window. Required - a missing value returns 400
                invalidDateRange. Format: YYYY-MM-DD.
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
            An ``OrtexResponse`` whose rows carry ``currency``, ``date``, ``marketCap``, ``marketCapUsd``.
        """
        return self._call(
            "GET",
            "market_cap/",
            params={
                "from_date": date_param(from_date),
                "to_date": date_param(to_date),
                "page": page,
                "page_size": page_size,
            },
            metered=False,
        )

    def ticker_history(
        self,
        *,
        from_date: DateLike,
        to_date: DateLike,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """Ticker History.

        See every ticker a listing has traded under and every venue it has traded on, with the dates each
        combination held. Tickers get reused and listings move between exchanges, so the same symbol can name
        different companies in different years; this endpoint tells you which one you are looking at and what
        it was called before.

        One row is returned per period over which both the ticker and the venue were unchanged, so a rename or
        an exchange move starts a new row and nothing else does. Rows carry their real dates: from_date is the
        day the ticker was adopted on that venue even when that is before your requested window, and to_date
        is null while the row still applies. The last row of a delisted listing has an end date, and a period
        in which the listing had no ticker (the weekend between an old ticker and a new one, for example)
        falls in no row. Where the first date of a long-retired listing is not known, from_date is null. Your
        window selects which rows are returned (any row that overlaps it), it does not re-date them.

        The from_date you pass also decides which listing you get, because a ticker can have belonged to
        different companies over time: US/FB with a 2019 from_date is Meta's listing, and the history returned
        is Meta's. To ask for a specific listing regardless of what it is called today, identify it by ORTEX
        id instead, for example stock/tid/6696628/ticker_history. On this endpoint from_date and to_date are
        required on every path, including tid: state a wide window to read the listing's whole history.

        This is the history of one listing. A company with several listings has a history per listing; when
        you identify the stock by security id, company id or ISIN you get its primary listing as at from_date.
        ISIN changes are not part of this history because an ISIN belongs to the security rather than to the
        listing; use the isin_history endpoint.

        ``GET /api/v11/enterprise/stock/{namespace}/{identifier}/reference/ticker_history/``. Not charged.
        Plans: enterprise.

        Args:
            from_date: Inclusive start of the returned date window. Required - a missing value returns 400
                invalidDateRange. Also anchors instrument resolution: the instrument that owned the ticker at
                this date is the one the whole response describes. Format: YYYY-MM-DD.
            to_date: Inclusive end of the returned date window. Required - a missing value returns 400
                invalidDateRange. Format: YYYY-MM-DD.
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
            An ``OrtexResponse`` whose rows carry ``exchangeCountry``, ``exchangeSymbol``, ``fromDate``,
            ``mic``, ``operatingMic``, ``ticker``, ``toDate``.
        """
        return self._call(
            "GET",
            "ticker_history/",
            params={
                "from_date": date_param(from_date),
                "to_date": date_param(to_date),
                "page": page,
                "page_size": page_size,
            },
            metered=False,
        )


class StockScores(Resource):
    """``/api/v11/enterprise/stock/{namespace}/{identifier}/scores/``."""

    def stock_scores(
        self,
        *,
        from_date: DateLike,
        to_date: DateLike,
        weights: str | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """Stock Scores.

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

        ``GET /api/v11/enterprise/stock/{namespace}/{identifier}/scores/stock_scores/``. Not charged. Plans:
        enterprise.

        Args:
            from_date: Inclusive start of the returned date window. Required - a missing value returns 400
                invalidDateRange. Also anchors instrument resolution: the instrument that owned the ticker at
                this date is the one the whole response describes. Format: YYYY-MM-DD.
            to_date: Inclusive end of the returned date window. Required - a missing value returns 400
                invalidDateRange. Format: YYYY-MM-DD.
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
            An ``OrtexResponse`` whose rows carry ``date``, ``growth``, ``momentum``, ``quality``, ``total``,
            ``value``.
        """
        return self._call(
            "GET",
            "stock_scores/",
            params={
                "from_date": date_param(from_date),
                "to_date": date_param(to_date),
                "weights": weights,
                "page": page,
                "page_size": page_size,
            },
            metered=False,
        )


class StockShort(Resource):
    """``/api/v11/enterprise/stock/{namespace}/{identifier}/short/``."""

    def availability(
        self,
        *,
        from_date: DateLike,
        to_date: DateLike,
        split_adjusted: bool | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """Availability history.

        Short-availability timeseries for a single instrument, served from the same daily dataset as the
        enterprise bulk endpoint - a timeseries row is identical to the bulk row for the same listing and
        date, so the two access patterns can be mixed freely.

        Built for enterprise consumers: the response is uncharged (no credits). Instrument identity is stated
        once in the envelope's instrument block; data rows carry only the date and the measures.

        ``GET /api/v11/enterprise/stock/{namespace}/{identifier}/short/availability/``. Not charged. Plans:
        enterprise.

        Args:
            from_date: Inclusive start of the returned date window. Required - a missing value returns 400
                invalidDateRange. Also anchors instrument resolution: the instrument that owned the ticker at
                this date is the one the whole response describes. Format: YYYY-MM-DD.
            to_date: Inclusive end of the returned date window. Required - a missing value returns 400
                invalidDateRange. Format: YYYY-MM-DD.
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
            An ``OrtexResponse`` whose rows carry ``date``, ``shortAvailabilityPct``,
            ``shortAvailabilityShares``, ``splitRatio``.
        """
        return self._call(
            "GET",
            "availability/",
            params={
                "from_date": date_param(from_date),
                "to_date": date_param(to_date),
                "split_adjusted": split_adjusted,
                "page": page,
                "page_size": page_size,
            },
            metered=False,
        )

    def ctb(
        self,
        *,
        from_date: DateLike,
        to_date: DateLike,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """CTB history.

        Cost-to-borrow timeseries for a single instrument, served from the same daily dataset as the
        enterprise bulk endpoint - a timeseries row is identical to the bulk row for the same listing and
        date, so the two access patterns can be mixed freely. Every row carries both the all-loans and
        new-loans rates.

        Built for enterprise consumers: the response is uncharged (no credits). Instrument identity is stated
        once in the envelope's instrument block; data rows carry only the date and the measures.

        Either rate (``costToBorrowAll``, ``costToBorrowNew``) can be ``null`` on a date the other is
        available for.

        ``GET /api/v11/enterprise/stock/{namespace}/{identifier}/short/ctb/``. Not charged. Plans: enterprise.

        Args:
            from_date: Inclusive start of the returned date window. Required - a missing value returns 400
                invalidDateRange. Also anchors instrument resolution: the instrument that owned the ticker at
                this date is the one the whole response describes. Format: YYYY-MM-DD.
            to_date: Inclusive end of the returned date window. Required - a missing value returns 400
                invalidDateRange. Format: YYYY-MM-DD.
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
            An ``OrtexResponse`` whose rows carry ``costToBorrowAll``, ``costToBorrowNew``, ``date``.
        """
        return self._call(
            "GET",
            "ctb/",
            params={
                "from_date": date_param(from_date),
                "to_date": date_param(to_date),
                "page": page,
                "page_size": page_size,
            },
            metered=False,
        )

    def dtc(
        self,
        *,
        from_date: DateLike,
        to_date: DateLike,
        period: Literal["1m", "1w", "2w", "3m"] | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """Days to Cover.

        Days-to-cover timeseries for a single instrument. Days to Cover (DTC) estimates how many trading days
        it would take, based on average daily volume, for all short positions to be covered (i.e., bought
        back).

        Built for enterprise consumers: the response is uncharged (no credits). Instrument identity is stated
        once in the envelope's instrument block; data rows carry only the date and the measure.

        ``GET /api/v11/enterprise/stock/{namespace}/{identifier}/short/dtc/``. Not charged. Plans: enterprise.

        Args:
            from_date: Inclusive start of the returned date window. Required - a missing value returns 400
                invalidDateRange. Also anchors instrument resolution: the instrument that owned the ticker at
                this date is the one the whole response describes. Format: YYYY-MM-DD.
            to_date: Inclusive end of the returned date window. Required - a missing value returns 400
                invalidDateRange. Format: YYYY-MM-DD.
            period: Period over which the average volume is calculated. Can be '1w', '2w' '1m', '3m'. Default
                is '3m'.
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
            An ``OrtexResponse`` whose rows carry ``date``, ``daysToCover``.
        """
        return self._call(
            "GET",
            "dtc/",
            params={
                "from_date": date_param(from_date),
                "to_date": date_param(to_date),
                "period": period,
                "page": page,
                "page_size": page_size,
            },
            metered=False,
        )

    def esma_positions(
        self,
        *,
        from_date: DateLike,
        to_date: DateLike,
        split_adjusted: bool | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """ESMA positions history.

        Disclosed short positions for a single instrument, for enterprise keys: the same rows as the retail
        endpoint, uncharged.

        Under the European short-selling regime, a holder whose net short position in a company reaches 0.5%
        of its issued share capital must disclose it publicly, and disclose again at every 0.1% step until it
        falls back below 0.5%. These are those public disclosures, one row per holder per position - disclosed
        figures, not a model, and not the ORTEX short-interest estimate.

        Positions below the 0.5% threshold are never disclosed, so the sum of these positions is a floor on
        the short interest in a stock, not the total.

        Since 13 July 2026 the UK regulator publishes a single aggregated net short position per issuer
        instead of per-holder positions; UK listings therefore show one "All Holders (Aggregate)" position.

        ``GET /api/v11/enterprise/stock/{namespace}/{identifier}/short/esma_positions/``. Not charged. Plans:
        enterprise.

        Args:
            from_date: Inclusive start of the returned date window. Required - a missing value returns 400
                invalidDateRange. Also anchors instrument resolution: the instrument that owned the ticker at
                this date is the one the whole response describes. Format: YYYY-MM-DD.
            to_date: Inclusive end of the returned date window. Required - a missing value returns 400
                invalidDateRange. Format: YYYY-MM-DD.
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
            An ``OrtexResponse`` whose rows carry ``currency``, ``holder``, ``positionEndDate``,
            ``positionStartDate``, ``publishedDate``, ``sharesValue``, ``shortInterestPc``,
            ``shortInterestPcFreeFloat``, ``shortInterestShares``.
        """
        return self._call(
            "GET",
            "esma_positions/",
            params={
                "from_date": date_param(from_date),
                "to_date": date_param(to_date),
                "split_adjusted": split_adjusted,
                "page": page,
                "page_size": page_size,
            },
            metered=False,
        )

    def ftd(
        self,
        *,
        from_date: DateLike,
        to_date: DateLike,
        split_adjusted: bool | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """Fails to Deliver.

        Fails to deliver (FTDs) are shares sold that the seller did not deliver to the buyer by the settlement
        date. The SEC publishes them for US-listed securities twice a month, roughly two weeks after each
        half-month closes, back to 2004. Persistent or rising fails can point to settlement stress,
        hard-to-borrow stock or aggressive short selling.

        Inside the period the SEC files cover, a trading day with no reported fails is returned as zero,
        because the files list every security with reportable fails. Outside that period nothing is returned.
        Before 16 September 2008 the SEC reported only fails of 10,000 shares or more, so a zero before then
        means below that threshold.

        Each row carries the date its file is taken to have been published, so you can avoid look-ahead in a
        backtest: settlement dates from the 1st to the 15th are published on the last day of that month, and
        settlement dates from the 16th onwards on the 15th of the following month.

        Fails and price are restated into today's share terms by default, so a count from before a split is
        comparable with a current one. Pass split_adjusted=false to receive them as reported. The USD value
        and the percentage of free float do not change either way.

        US listings only: the SEC files cover US-listed securities, so a request for any other listing or
        region is rejected with a message saying so.

        ``GET /api/v11/enterprise/stock/{namespace}/{identifier}/short/ftd/``. Not charged. Plans: enterprise.

        Args:
            from_date: Inclusive start of the returned date window. Required - a missing value returns 400
                invalidDateRange. Also anchors instrument resolution: the instrument that owned the ticker at
                this date is the one the whole response describes. Format: YYYY-MM-DD.
            to_date: Inclusive end of the returned date window. Required - a missing value returns 400
                invalidDateRange. Format: YYYY-MM-DD.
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
            An ``OrtexResponse`` whose rows carry ``date``, ``ftdPctFreeFloat``, ``ftdShares``,
            ``ftdValueUsd``, ``price``, ``publishedDate``.
        """
        return self._call(
            "GET",
            "ftd/",
            params={
                "from_date": date_param(from_date),
                "to_date": date_param(to_date),
                "split_adjusted": split_adjusted,
                "page": page,
                "page_size": page_size,
            },
            metered=False,
        )

    def official_short_interest(
        self,
        *,
        from_date: DateLike,
        to_date: DateLike,
        split_adjusted: bool | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """Official short interest history.

        Official short-interest history for a single instrument, for enterprise keys: the same rows as the
        retail endpoint, uncharged.

        Official short interest is the short position reported by the exchange or regulator for a settlement
        date - FINRA in the United States, and the equivalent official feeds for Canada, Australia and Hong
        Kong. It is a disclosed figure, not a model.

        It is not the ORTEX short-interest estimate served by the Short Interest endpoint. The estimate is
        daily and current; the official figure is published only on the market's reporting schedule (twice a
        month in the United States and Canada) and reaches the public roughly a week or more after the
        settlement date it describes. The two routinely differ, and a gap between them is information, not an
        error.

        ``GET /api/v11/enterprise/stock/{namespace}/{identifier}/short/official_short_interest/``. Not
        charged. Plans: enterprise.

        Args:
            from_date: Inclusive start of the returned date window. Required - a missing value returns 400
                invalidDateRange. Also anchors instrument resolution: the instrument that owned the ticker at
                this date is the one the whole response describes. Format: YYYY-MM-DD.
            to_date: Inclusive end of the returned date window. Required - a missing value returns 400
                invalidDateRange. Format: YYYY-MM-DD.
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
            An ``OrtexResponse`` whose rows carry ``officialAvgDailyVolume``, ``officialDaysToCover``,
            ``officialSiShares``, ``publishedDate``, ``settlementDate``.
        """
        return self._call(
            "GET",
            "official_short_interest/",
            params={
                "from_date": date_param(from_date),
                "to_date": date_param(to_date),
                "split_adjusted": split_adjusted,
                "page": page,
                "page_size": page_size,
            },
            metered=False,
        )

    def short_interest(
        self,
        *,
        from_date: DateLike,
        to_date: DateLike,
        split_adjusted: bool | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """Short interest history.

        Short-interest estimate timeseries for a single instrument, served from the same daily dataset as the
        enterprise bulk endpoint - a timeseries row is identical to the bulk row for the same listing and
        date, so the two access patterns can be mixed freely.

        Built for enterprise consumers: the response is uncharged (no credits). Instrument identity is stated
        once in the envelope's instrument block; data rows carry only the date and the measures.

        ``GET /api/v11/enterprise/stock/{namespace}/{identifier}/short/short_interest/``. Not charged. Plans:
        enterprise.

        Args:
            from_date: Inclusive start of the returned date window. Required - a missing value returns 400
                invalidDateRange. Also anchors instrument resolution: the instrument that owned the ticker at
                this date is the one the whole response describes. Format: YYYY-MM-DD.
            to_date: Inclusive end of the returned date window. Required - a missing value returns 400
                invalidDateRange. Format: YYYY-MM-DD.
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
            An ``OrtexResponse`` whose rows carry ``date``, ``daysToCover``, ``siPctFreeFloat``,
            ``siPctFreeFloatLowerBound``, ``siPctFreeFloatUpperBound``, ``siShares``, ``siSharesLowerBound``,
            ``siSharesUpperBound``, ``siValueUsd``, ``splitRatio``, ``updatedAt``.
        """
        return self._call(
            "GET",
            "short_interest/",
            params={
                "from_date": date_param(from_date),
                "to_date": date_param(to_date),
                "split_adjusted": split_adjusted,
                "page": page,
                "page_size": page_size,
            },
            metered=False,
        )

    def short_interest_intraday(
        self,
        *,
        from_date: DateLike,
        to_date: DateLike,
        split_adjusted: bool | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """Intraday short interest history.

        Track short interest as it moves through the session, not once a day. This endpoint returns ORTEX's
        intraday short-interest series for one instrument, so you can see positioning build and unwind in near
        real time instead of waiting for the next daily estimate.

        The series is a run of half-open [startAt, endAt) intervals in UTC. Each interval carries the short
        interest in effect from its start until its end; endAt is null for the interval that is still open.
        The series starts each session from the daily short-interest estimate and moves intraday as soon as
        market data indicates a change in short interest.

        from_date and to_date select calendar days (UTC, inclusive). Every interval that overlaps the window
        is returned whole, so the first interval may start before from_date and the last may end after
        to_date. Both bounds are required on this endpoint. The response is uncharged, and the instrument
        block carries the full identifier set.

        ``GET /api/v11/enterprise/stock/{namespace}/{identifier}/short/short_interest_intraday/``. Not
        charged. Plans: enterprise.

        Args:
            from_date: Inclusive start of the returned date window. Required - a missing value returns 400
                invalidDateRange. Also anchors instrument resolution: the instrument that owned the ticker at
                this date is the one the whole response describes. Format: YYYY-MM-DD.
            to_date: Inclusive end of the returned date window. Required - a missing value returns 400
                invalidDateRange. Format: YYYY-MM-DD.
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
            An ``OrtexResponse`` whose rows carry ``endAt``, ``siPctFreeFloat``, ``siShares``, ``startAt``.
        """
        return self._call(
            "GET",
            "short_interest_intraday/",
            params={
                "from_date": date_param(from_date),
                "to_date": date_param(to_date),
                "split_adjusted": split_adjusted,
                "page": page,
                "page_size": page_size,
            },
            metered=False,
        )

    def short_interest_live(
        self,
        *,
        split_adjusted: bool | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """Live Short Interest.

        The live intraday short-interest estimate for one instrument, as it stands right now.

        The response is a single row combining the daily short-interest estimate the day started from, the
        live estimate and its change against that baseline, and the live ORTEX composite cost to borrow, which
        is seeded from the daily cost to borrow and kept live through the trading day, converging on the
        session's daily value.

        An instrument with no live record right now, or outside the countries served, returns an empty result
        (meta.emptyReason noDataAvailableForInstrument), not an error.

        ``GET /api/v11/enterprise/stock/{namespace}/{identifier}/short/short_interest_live/``. Not charged.
        Plans: enterprise.

        Args:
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
            An ``OrtexResponse`` whose rows carry ``dailySiDate``, ``dailySiPcFreeFloat``, ``dailySiShares``,
            ``liveCtbAverage``, ``liveSiChangePercent``, ``liveSiChangeShares``, ``liveSiPcFreeFloat``,
            ``liveSiShares``, ``liveSiTime``, ``marketCapUsd``, ``note``.
        """
        return self._call(
            "GET",
            "short_interest_live/",
            params={
                "split_adjusted": split_adjusted,
                "page": page,
                "page_size": page_size,
            },
            metered=False,
        )

    def short_score(
        self,
        *,
        from_date: DateLike,
        to_date: DateLike,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """Short score history.

        Short-score timeseries for a single instrument, served from the same daily dataset as the enterprise
        bulk endpoint - a timeseries row is identical to the bulk row for the same listing and date, so the
        two access patterns can be mixed freely.

        Built for enterprise consumers: the response is uncharged (no credits). Instrument identity is stated
        once in the envelope's instrument block; data rows carry only the date and the measure.

        ``GET /api/v11/enterprise/stock/{namespace}/{identifier}/short/short_score/``. Not charged. Plans:
        enterprise.

        Args:
            from_date: Inclusive start of the returned date window. Required - a missing value returns 400
                invalidDateRange. Also anchors instrument resolution: the instrument that owned the ticker at
                this date is the one the whole response describes. Format: YYYY-MM-DD.
            to_date: Inclusive end of the returned date window. Required - a missing value returns 400
                invalidDateRange. Format: YYYY-MM-DD.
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
            An ``OrtexResponse`` whose rows carry ``date``, ``shortScore``.
        """
        return self._call(
            "GET",
            "short_score/",
            params={
                "from_date": date_param(from_date),
                "to_date": date_param(to_date),
                "page": page,
                "page_size": page_size,
            },
            metered=False,
        )

    def threshold_list(
        self,
        *,
        from_date: DateLike,
        to_date: DateLike,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """Reg SHO Threshold List.

        A security goes on a Reg SHO threshold list when fails to deliver in it stay large (at least 10,000
        shares and 0.5% of shares outstanding) for five consecutive settlement days. US venues publish their
        lists every trading evening. A long stay on the list signals persistent settlement stress, and after
        13 consecutive settlement days Reg SHO requires brokers to close out the fails.

        One row is returned for each date a threshold list was published. On those dates a listing that is not
        on any venue's list is reported as off the list. Dates with no list, such as weekends and market
        holidays, are not returned.

        Lists are published the evening of the date they are for, so each row's published date is its list
        date.

        Consecutive days counts the list dates in a row, up to and including this one, that the listing was on
        the list, including days before your window. It is zero when the listing is off the list.

        US listings only: the lists cover US-listed securities, so a request for any other listing or region
        is rejected with a message saying so.

        ``GET /api/v11/enterprise/stock/{namespace}/{identifier}/short/threshold_list/``. Not charged. Plans:
        enterprise.

        Args:
            from_date: Inclusive start of the returned date window. Required - a missing value returns 400
                invalidDateRange. Also anchors instrument resolution: the instrument that owned the ticker at
                this date is the one the whole response describes. Format: YYYY-MM-DD.
            to_date: Inclusive end of the returned date window. Required - a missing value returns 400
                invalidDateRange. Format: YYYY-MM-DD.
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
            An ``OrtexResponse`` whose rows carry ``consecutiveDaysOnList``, ``date``, ``onThresholdList``,
            ``publishedDate``.
        """
        return self._call(
            "GET",
            "threshold_list/",
            params={
                "from_date": date_param(from_date),
                "to_date": date_param(to_date),
                "page": page,
                "page_size": page_size,
            },
            metered=False,
        )


class StockThemes(Resource):
    """``/api/v11/enterprise/stock/{namespace}/{identifier}/themes/``."""

    def company(
        self,
        *,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """Company themes.

        The business themes ORTEX has tagged the requested company with: what the company actually does, read
        from the business segments it reports and mapped onto a curated taxonomy (semiconductors, cloud, ev,
        public_safety, ...). These themes are what the Peers endpoint's source=market set is built from, so
        this endpoint explains why a company has the market peers it has.

        Each row names the theme, how strongly the company's segments support it, and whether it was derived
        from the segments or set by an ORTEX override. Rows are ordered by score, highest first.

        ``GET /api/v11/enterprise/stock/{namespace}/{identifier}/themes/company/``. Not charged. Plans:
        enterprise.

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
            An ``OrtexResponse`` whose rows carry ``score``, ``source``, ``superCluster``, ``theme``.
        """
        return self._call(
            "GET",
            "company/",
            params={
                "page": page,
                "page_size": page_size,
            },
            metered=False,
        )


class StockVolatility(Resource):
    """``/api/v11/enterprise/stock/{namespace}/{identifier}/volatility/``."""

    def historic(
        self,
        *,
        from_date: DateLike,
        to_date: DateLike,
        adjust_for_split: bool | None = None,
        adjust_for_dividend: bool | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """Historic Volatility.

        Track how much a stock has actually been moving, day by day. Historic volatility - also called
        realized volatility - is the annualized standard deviation of daily logarithmic returns over a
        trailing window of trading days, quoted in percent.

        Six windows are returned on every row, from 5 trading days out to 90. The short windows react within
        days of a move and are the ones to compare against short-dated implied volatility; the long windows
        say whether that reading is unusual for the stock. Because a 5-day window holds only five returns it
        is expected to be spiky - that responsiveness is the point of it, not noise in the data.

        ``GET /api/v11/enterprise/stock/{namespace}/{identifier}/volatility/historic/``. Not charged. Plans:
        enterprise.

        Args:
            from_date: Inclusive start of the returned date window. Required - a missing value returns 400
                invalidDateRange. Also anchors instrument resolution: the instrument that owned the ticker at
                this date is the one the whole response describes. Format: YYYY-MM-DD.
            to_date: Inclusive end of the returned date window. Required - a missing value returns 400
                invalidDateRange. Format: YYYY-MM-DD.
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
            An ``OrtexResponse`` whose rows carry ``date``, ``hv10d``, ``hv20d``, ``hv30d``, ``hv5d``,
            ``hv60d``, ``hv90d``.
        """
        return self._call(
            "GET",
            "historic/",
            params={
                "from_date": date_param(from_date),
                "to_date": date_param(to_date),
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
        from_date: DateLike,
        to_date: DateLike,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """Implied Volatility.

        Track what the options market expects a stock to do. Implied volatility is the volatility that, put
        into an option pricing model, reproduces the market price of the stock's listed options. It is
        annualized and quoted in percent, so it compares directly with historic (realized) volatility.

        Every row carries at-the-money implied volatility at three constant maturities (30, 60 and 90 calendar
        days) and four readings of the 30-day smile: the 25-delta put and call volatilities, their difference
        (the 25-delta skew), and the volatility at strikes of 90% and 110% of the stock price.

        ``GET /api/v11/enterprise/stock/{namespace}/{identifier}/volatility/implied/``. Not charged. Plans:
        enterprise.

        Args:
            from_date: Inclusive start of the returned date window. Required - a missing value returns 400
                invalidDateRange. Also anchors instrument resolution: the instrument that owned the ticker at
                this date is the one the whole response describes. Format: YYYY-MM-DD.
            to_date: Inclusive end of the returned date window. Required - a missing value returns 400
                invalidDateRange. Format: YYYY-MM-DD.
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
            An ``OrtexResponse`` whose rows carry ``date``, ``iv110Moneyness30d``, ``iv30d``, ``iv60d``,
            ``iv90Moneyness30d``, ``iv90d``, ``ivCall25d30d``, ``ivPut25d30d``, ``skew25d30d``.
        """
        return self._call(
            "GET",
            "implied/",
            params={
                "from_date": date_param(from_date),
                "to_date": date_param(to_date),
                "page": page,
                "page_size": page_size,
            },
            metered=False,
        )


class StockVolume(Resource):
    """``/api/v11/enterprise/stock/{namespace}/{identifier}/volume/``."""

    def average(
        self,
        *,
        from_date: DateLike,
        to_date: DateLike,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """Average Volume.

        Average traded volume for a single stock over a date window: the volume the instrument traded on each
        date alongside its trailing average daily volume over two short windows.

        The windows count trading sessions, not calendar days. A 5-day average is the mean of the last five
        sessions the instrument actually traded, so a week containing a market holiday still averages five
        real sessions rather than four sessions and a gap. This is the convention volume vendors quote average
        daily volume on, and it is what makes the figure comparable across markets whose holiday calendars
        differ.

        ``GET /api/v11/enterprise/stock/{namespace}/{identifier}/volume/average/``. Not charged. Plans:
        enterprise.

        Args:
            from_date: Inclusive start of the returned date window. Required - a missing value returns 400
                invalidDateRange. Also anchors instrument resolution: the instrument that owned the ticker at
                this date is the one the whole response describes. Format: YYYY-MM-DD.
            to_date: Inclusive end of the returned date window. Required - a missing value returns 400
                invalidDateRange. Format: YYYY-MM-DD.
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
            An ``OrtexResponse`` whose rows carry ``avgVolume10d``, ``avgVolume5d``, ``date``, ``volume``.
        """
        return self._call(
            "GET",
            "average/",
            params={
                "from_date": date_param(from_date),
                "to_date": date_param(to_date),
                "page": page,
                "page_size": page_size,
            },
            metered=False,
        )


class StockSelector(_StockSelector[Stock]):
    """``client.enterprise.stock``: names an instrument on the enterprise tree."""

    handle_type = Stock
