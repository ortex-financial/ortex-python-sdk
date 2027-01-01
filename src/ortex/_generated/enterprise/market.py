"""Generated from the vendored v11 specs by tools/generate.py. Do not edit; regenerate instead."""

from __future__ import annotations

from typing import TYPE_CHECKING

from ortex._core.params import DateLike, date_param
from ortex._core.resource import Resource

if TYPE_CHECKING:
    from ortex._core.client import Ortex
    from ortex._core.response import OrtexResponse


class Market(Resource):
    """``/api/v11/enterprise/market/``."""

    def __init__(self, client: Ortex) -> None:
        super().__init__(client, "enterprise/market/")

    @property
    def altdata(self) -> MarketAltdata:
        """The ``altdata`` endpoints.

        ``/api/v11/enterprise/market/altdata/``.
        """
        return MarketAltdata(self._client, self._path + "altdata/")

    @property
    def events(self) -> MarketEvents:
        """The ``events`` endpoints.

        ``/api/v11/enterprise/market/events/``.
        """
        return MarketEvents(self._client, self._path + "events/")


class MarketAltdata(Resource):
    """``/api/v11/enterprise/market/altdata/``."""

    def ai_compute_capacity(
        self,
        *,
        from_date: DateLike,
        market: str | None = None,
        to_date: DateLike | None = None,
        series: str | None = None,
        source: str | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """AI compute capacity, full list: GPU clusters, chip sales and data centers.

        Who owns AI compute and how fast it is being built, as the research institute Epoch AI estimates it:
        the AI chips each designer sells per quarter in units, computing power and approximate dollars; the
        computing power of known GPU clusters per owner; and the power, computing power and capital cost of
        about a hundred of the largest AI data centers at each dated stage of their build-out.

        Computing power is stated in H100 equivalents, a chip's or a site's performance as a number of NVIDIA
        H100s, which is what makes NVIDIA's shipments comparable with Google's and Amazon's own chips.

        These are estimates, compiled from company statements, analyst reports, permits and satellite imagery,
        and revised without notice. No filing reports any of it. This is the full list; the per-instrument
        ai_compute_capacity endpoint serves a listed company's rows of it.

        ``GET /api/v11/enterprise/market/altdata/ai_compute_capacity/``. Not charged. Plans: enterprise.

        Args:
            from_date: Inclusive start of the returned date window. Required - a missing value returns 400
                invalidDateRange. Also anchors instrument resolution: the instrument that owned the ticker at
                this date is the one the whole response describes. Format: YYYY-MM-DD.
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
                `epoch_ai_compute`. Most useful as the disambiguator for a series slug more than one publisher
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
            "ai_compute_capacity/",
            params={
                "from_date": date_param(from_date),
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
        from_date: DateLike,
        market: str | None = None,
        to_date: DateLike | None = None,
        series: str | None = None,
        source: str | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """Market-wide air traffic and capacity.

        Japanese air traffic and capacity for the whole market: passengers carried, revenue
        passenger-kilometres, seat-kilometres and cargo on Japanese airlines, with domestic and international
        flying counted separately, from the Ministry of Land, Infrastructure, Transport and Tourism's monthly
        preliminary survey.

        It is the monthly read on the demand ANA and Japan Airlines are flying into, and on whether Japanese
        international capacity is keeping up with the traffic returning to it, about two months after the
        month closes and well before either group reports the quarter.

        The preliminary release aggregates every Japanese carrier and names none of them, which is why it is
        served here rather than on the per-instrument air_traffic endpoint alongside the regulators that do
        name airlines.

        Air passengers for the five European countries that report nothing to Eurostat's airport tables, from
        each national statistics office: Albania (INSTAT), Kosovo (the Kosovo Agency of Statistics, with
        arrivals, departures and flights at Prishtina), Moldova (the National Bureau of Statistics), Belarus
        (Belstat) and Ukraine (the State Statistics Service).

        ``GET /api/v11/enterprise/market/altdata/air_traffic/``. Not charged. Plans: enterprise.

        Args:
            from_date: Inclusive start of the returned date window. Required - a missing value returns 400
                invalidDateRange. Also anchors instrument resolution: the instrument that owned the ticker at
                this date is the one the whole response describes. Format: YYYY-MM-DD.
            market: Restrict the response to one market. Case-insensitive. This endpoint covers: `AL`, `BY`,
                `JP`, `MD`, `UA`, `US`, `XK`. Omit it to receive every market at once - the rows carry their
                own `market`, so one request is enough to chart all of them. An unrecognized value returns
                `400 invalidMarket` naming the accepted set.
            to_date: Inclusive end of the returned date window (defaults to today). Format: YYYY-MM-DD.
            series: Restrict the response to one measure within this dataset. Case-insensitive. Carried here:
                `airport_passengers_domestic`, `airport_passengers_international`,
                `airport_departures_domestic`, `airport_departures_international`, `airport_seats_domestic`,
                `airport_seats_international`, `state_passengers_domestic`, `state_passengers_international`,
                `state_departures_domestic`, `state_departures_international`, `state_seats_domestic`,
                `state_seats_international` (and 21 more - see the Alt Data catalog). Omit it to receive every
                measure. A slug is unique within a publisher rather than globally, so where several publishers
                in this dataset use the same one, pair it with `market` or `source` - an ambiguous slug
                returns `400 invalidSeries` naming the alternatives rather than guessing which country you
                meant.
            source: Restrict the response to one publisher. Case-insensitive. Feeding this endpoint:
                `bts_airport_traffic`, `mlit_japan_air`, `eastern_europe_air_traffic`. Most useful as the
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
            "air_traffic/",
            params={
                "from_date": date_param(from_date),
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
        from_date: DateLike,
        market: str | None = None,
        to_date: DateLike | None = None,
        series: str | None = None,
        source: str | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """Restaurant and bar alcohol sales, Texas state totals.

        What every restaurant, bar, hotel and venue in Texas with a mixed beverage permit took in alcohol
        sales each month, in total: liquor, wine and beer receipts, the locations reporting, and same-location
        growth against the year before, summed from the returns filed with the Texas Comptroller.

        It is the market a Texas restaurant operator is measured against. An operator whose same-location
        growth is above the state's is taking share; one below it is losing it. The returns are due on the
        20th of the following month, so the state figure for a month is public about three weeks after it
        ends.

        ``GET /api/v11/enterprise/market/altdata/alcohol_sales/``. Not charged. Plans: enterprise.

        Args:
            from_date: Inclusive start of the returned date window. Required - a missing value returns 400
                invalidDateRange. Also anchors instrument resolution: the instrument that owned the ticker at
                this date is the one the whole response describes. Format: YYYY-MM-DD.
            market: Restrict the response to one market. Case-insensitive. This endpoint covers: `US-TX`. Omit
                it to receive every market at once - the rows carry their own `market`, so one request is
                enough to chart all of them. An unrecognized value returns `400 invalidMarket` naming the
                accepted set.
            to_date: Inclusive end of the returned date window (defaults to today). Format: YYYY-MM-DD.
            series: Restrict the response to one measure within this dataset. Case-insensitive. Carried here:
                `state_total_receipts`, `state_liquor_receipts`, `state_wine_receipts`, `state_beer_receipts`,
                `state_reporting_locations`, `state_same_location_receipts_growth_pct`,
                `state_same_location_count`. Omit it to receive every measure. A slug is unique within a
                publisher rather than globally, so where several publishers in this dataset use the same one,
                pair it with `market` or `source` - an ambiguous slug returns `400 invalidSeries` naming the
                alternatives rather than guessing which country you meant.
            source: Restrict the response to one publisher. Case-insensitive. Feeding this endpoint:
                `texas_mixed_beverage_state`. Most useful as the disambiguator for a series slug more than one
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
            "alcohol_sales/",
            params={
                "from_date": date_param(from_date),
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
        from_date: DateLike,
        market: str | None = None,
        to_date: DateLike | None = None,
        series: str | None = None,
        source: str | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """Hyperscaler capital expenditure, five-company total.

        The combined quarterly capital expenditure of Microsoft, Alphabet, Amazon, Meta and Oracle: the
        headline figure of the AI build-out, summed from what each files with the SEC.

        It is the demand side of AI hardware. The five companies' spending on data centers and the chips
        inside them becomes the revenue of their suppliers one to two quarters later. The per-company figures
        behind the total are served by the per-instrument capital_expenditure endpoint.

        ``GET /api/v11/enterprise/market/altdata/capital_expenditure/``. Not charged. Plans: enterprise.

        Args:
            from_date: Inclusive start of the returned date window. Required - a missing value returns 400
                invalidDateRange. Also anchors instrument resolution: the instrument that owned the ticker at
                this date is the one the whole response describes. Format: YYYY-MM-DD.
            market: Restrict the response to one market. Case-insensitive. This endpoint covers: `US`. Omit it
                to receive every market at once - the rows carry their own `market`, so one request is enough
                to chart all of them. An unrecognized value returns `400 invalidMarket` naming the accepted
                set.
            to_date: Inclusive end of the returned date window (defaults to today). Format: YYYY-MM-DD.
            series: Restrict the response to one measure within this dataset. Case-insensitive. Carried here:
                `hyperscaler_capital_expenditure`. Omit it to receive every measure. A slug is unique within a
                publisher rather than globally, so where several publishers in this dataset use the same one,
                pair it with `market` or `source` - an ambiguous slug returns `400 invalidSeries` naming the
                alternatives rather than guessing which country you meant.
            source: Restrict the response to one publisher. Case-insensitive. Feeding this endpoint:
                `xbrl_capex_hyperscalers`. Most useful as the disambiguator for a series slug more than one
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
            "capital_expenditure/",
            params={
                "from_date": date_param(from_date),
                "market": market,
                "to_date": date_param(to_date),
                "series": series,
                "source": source,
                "page": page,
                "page_size": page_size,
            },
            metered=False,
        )

    def computing_cost(
        self,
        *,
        from_date: DateLike,
        market: str | None = None,
        to_date: DateLike | None = None,
        series: str | None = None,
        source: str | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """Cloud compute rental prices, memory spot prices and chip billings.

        What it costs to rent a GPU, a CPU and a gigabyte of memory in the cloud, and what the chips behind
        them sell for. The ORTEX GPU, CPU and Arm CPU price indexes; every provider's own on-demand and spot
        price per GPU model; two independent GPU price datasets; DRAM and NAND flash spot prices per part; and
        worldwide semiconductor billings by region since 1986.

        GPU rental prices are the revenue line of the GPU clouds and the cost line of everyone training or
        serving a model. They set the payback period on an accelerator, and they turn before an earnings call
        says so: the price of an NVIDIA H100 hour fell through 2024 and 2025 and rose through 2026, and AWS
        cut its H100 instances by 44% on one day in June 2025.

        AWS, Azure and Oracle sell a GPU inside an instance, so their price per GPU carries the instance's
        CPUs and memory. ORTEX solves each provider's own vCPU and memory rates and prices them out, so the
        index compares a hyperscaler's GPU-hour with a GPU cloud's on the same basis. Both figures are served:
        ``gpu_on_demand_index`` is GPU-only, ``gpu_on_demand_list_index`` is as listed.

        ``GET /api/v11/enterprise/market/altdata/computing_cost/``. Not charged. Plans: enterprise.

        Args:
            from_date: Inclusive start of the returned date window. Required - a missing value returns 400
                invalidDateRange. Also anchors instrument resolution: the instrument that owned the ticker at
                this date is the one the whole response describes. Format: YYYY-MM-DD.
            market: Restrict the response to one market. Case-insensitive. This endpoint covers: `GLOBAL`.
                Omit it to receive every market at once - the rows carry their own `market`, so one request is
                enough to chart all of them. An unrecognized value returns `400 invalidMarket` naming the
                accepted set.
            to_date: Inclusive end of the returned date window (defaults to today). Format: YYYY-MM-DD.
            series: Restrict the response to one measure within this dataset. Case-insensitive. Carried here:
                `gpu_on_demand_index`, `gpu_on_demand_low`, `gpu_on_demand_provider_count`,
                `gpu_on_demand_list_index`, `gpu_spot_index`, `gpu_on_demand_matched_index`,
                `constituent_price`, `constituent_list_price`, `gpu_on_demand_market_ratio`,
                `vcpu_on_demand_index`, `vcpu_on_demand_low`, `vcpu_on_demand_provider_count` (and 28 more -
                see the Alt Data catalog). Omit it to receive every measure. A slug is unique within a
                publisher rather than globally, so where several publishers in this dataset use the same one,
                pair it with `market` or `source` - an ambiguous slug returns `400 invalidSeries` naming the
                alternatives rather than guessing which country you meant.
            source: Restrict the response to one publisher. Case-insensitive. Feeding this endpoint:
                `ortex_gpu_price_index`, `ortex_cpu_price_index`, `ortex_arm_cpu_price_index`,
                `ortex_compute_price_index`, `cloud_compute_prices`, `gpu_price_history`, `gpu_rental_prices`,
                `memory_spot_prices`, `wsts_semiconductor_billings`. Most useful as the disambiguator for a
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
            "computing_cost/",
            params={
                "from_date": date_param(from_date),
                "market": market,
                "to_date": date_param(to_date),
                "series": series,
                "source": source,
                "page": page,
                "page_size": page_size,
            },
            metered=False,
        )

    def construction_spending(
        self,
        *,
        from_date: DateLike,
        market: str | None = None,
        to_date: DateLike | None = None,
        series: str | None = None,
        source: str | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """Construction spending by type of construction.

        What is being spent on private construction in the United States each month, by what is being built,
        from the Census Bureau's Value of Construction Put in Place survey: housing, offices, data centers,
        warehouses, factories, power, health care and more, in millions of dollars at a seasonally adjusted
        annual rate.

        Data centers are a line of their own. The survey separates them from general office buildings, so the
        pace of data-center construction is a published monthly number: ``data_center`` beside
        ``office_general``, both inside ``office``.

        It is the only monthly dollar measure of the building cycles that drive equipment makers, contractors,
        building-products companies and the utilities that connect the sites, released about a month after the
        month ends and before those companies report the quarter.

        ``GET /api/v11/enterprise/market/altdata/construction_spending/``. Not charged. Plans: enterprise.

        Args:
            from_date: Inclusive start of the returned date window. Required - a missing value returns 400
                invalidDateRange. Also anchors instrument resolution: the instrument that owned the ticker at
                this date is the one the whole response describes. Format: YYYY-MM-DD.
            market: Restrict the response to one market. Case-insensitive. This endpoint covers: `US`. Omit it
                to receive every market at once - the rows carry their own `market`, so one request is enough
                to chart all of them. An unrecognized value returns `400 invalidMarket` naming the accepted
                set.
            to_date: Inclusive end of the returned date window (defaults to today). Format: YYYY-MM-DD.
            series: Restrict the response to one measure within this dataset. Case-insensitive. Carried here:
                `total_private`, `residential`, `new_single_family`, `new_multifamily`, `nonresidential`,
                `lodging`, `office`, `office_general`, `data_center`, `commercial`, `warehouse`, `health_care`
                (and 13 more - see the Alt Data catalog). Omit it to receive every measure. A slug is unique
                within a publisher rather than globally, so where several publishers in this dataset use the
                same one, pair it with `market` or `source` - an ambiguous slug returns `400 invalidSeries`
                naming the alternatives rather than guessing which country you meant.
            source: Restrict the response to one publisher. Case-insensitive. Feeding this endpoint:
                `census_construction_spending`. Most useful as the disambiguator for a series slug more than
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
            "construction_spending/",
            params={
                "from_date": date_param(from_date),
                "market": market,
                "to_date": date_param(to_date),
                "series": series,
                "source": source,
                "page": page,
                "page_size": page_size,
            },
            metered=False,
        )

    def degree_days(
        self,
        *,
        from_date: DateLike,
        market: str | None = None,
        to_date: DateLike | None = None,
        series: str | None = None,
        source: str | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """US heating and cooling degree days by state and census region.

        How much heating and cooling the weather called for across the United States, every week and every
        month, from NOAA's Climate Prediction Center: heating and cooling degree days for each state, each of
        the nine census regions and the nation, weighted by where people live, with how far each was from
        normal and from a year earlier.

        Weather is the largest swing factor in a utility's or a gas distributor's quarter, and a week 40
        heating degree days colder than normal is more gas burned and more power sold than the same week in an
        average year. The weekly summary appears the Monday after the week ends, so the quarter's weather is
        known before the quarter is.

        Weather rather than an activity index, which is why it is its own dataset rather than part of
        economic_output: a customer modelling gas demand asks for degree days by name.

        ``GET /api/v11/enterprise/market/altdata/degree_days/``. Not charged. Plans: enterprise.

        Args:
            from_date: Inclusive start of the returned date window. Required - a missing value returns 400
                invalidDateRange. Also anchors instrument resolution: the instrument that owned the ticker at
                this date is the one the whole response describes. Format: YYYY-MM-DD.
            market: Restrict the response to one market. Case-insensitive. This endpoint covers: `US`. Omit it
                to receive every market at once - the rows carry their own `market`, so one request is enough
                to chart all of them. An unrecognized value returns `400 invalidMarket` naming the accepted
                set.
            to_date: Inclusive end of the returned date window (defaults to today). Format: YYYY-MM-DD.
            series: Restrict the response to one measure within this dataset. Case-insensitive. Carried here:
                `hdd_week`, `hdd_week_vs_normal`, `hdd_week_vs_last_year`, `hdd_month`, `hdd_month_vs_normal`,
                `hdd_month_vs_last_year`, `cdd_week`, `cdd_week_vs_normal`, `cdd_week_vs_last_year`,
                `cdd_month`, `cdd_month_vs_normal`, `cdd_month_vs_last_year`. Omit it to receive every
                measure. A slug is unique within a publisher rather than globally, so where several publishers
                in this dataset use the same one, pair it with `market` or `source` - an ambiguous slug
                returns `400 invalidSeries` naming the alternatives rather than guessing which country you
                meant.
            source: Restrict the response to one publisher. Case-insensitive. Feeding this endpoint:
                `noaa_degree_days`. Most useful as the disambiguator for a series slug more than one publisher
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
            "degree_days/",
            params={
                "from_date": date_param(from_date),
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
        from_date: DateLike,
        market: str | None = None,
        to_date: DateLike | None = None,
        series: str | None = None,
        source: str | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """US generic drug price index.

        A weekly index of what US pharmacies pay for generic medicines, built by ORTEX from every generic
        product in the National Average Drug Acquisition Cost survey the Centers for Medicare & Medicaid
        Services publish: the chained index level, its week-on-week change, the median change across all
        manufacturers, how many prices rose and fell, and how brand prices moved alongside.

        This is the benchmark for generic price deflation. The US generic market typically loses a few percent
        a year; a flattening or rising index means shortages, exits and supplier consolidation are handing
        manufacturers pricing back, and that shows here before it reaches company guidance.

        The per-manufacturer readings from the same survey are served by the per-instrument drug_prices
        endpoint, so a company's own median change can be set against this index for the same week.

        ``GET /api/v11/enterprise/market/altdata/drug_prices/``. Not charged. Plans: enterprise.

        Args:
            from_date: Inclusive start of the returned date window. Required - a missing value returns 400
                invalidDateRange. Also anchors instrument resolution: the instrument that owned the ticker at
                this date is the one the whole response describes. Format: YYYY-MM-DD.
            market: Restrict the response to one market. Case-insensitive. This endpoint covers: `US`. Omit it
                to receive every market at once - the rows carry their own `market`, so one request is enough
                to chart all of them. An unrecognized value returns `400 invalidMarket` naming the accepted
                set.
            to_date: Inclusive end of the returned date window (defaults to today). Format: YYYY-MM-DD.
            series: Restrict the response to one measure within this dataset. Case-insensitive. Carried here:
                `generic_price_index`, `generic_price_change_pct`, `generic_median_change_pct`,
                `generic_price_increases`, `generic_price_decreases`, `generic_ndcs_priced`,
                `brand_price_change_pct`. Omit it to receive every measure. A slug is unique within a
                publisher rather than globally, so where several publishers in this dataset use the same one,
                pair it with `market` or `source` - an ambiguous slug returns `400 invalidSeries` naming the
                alternatives rather than guessing which country you meant.
            source: Restrict the response to one publisher. Case-insensitive. Feeding this endpoint:
                `cms_nadac_index`. Most useful as the disambiguator for a series slug more than one publisher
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
            "drug_prices/",
            params={
                "from_date": date_param(from_date),
                "market": market,
                "to_date": date_param(to_date),
                "series": series,
                "source": source,
                "page": page,
                "page_size": page_size,
            },
            metered=False,
        )

    def economic_output(
        self,
        *,
        from_date: DateLike,
        market: str | None = None,
        to_date: DateLike | None = None,
        series: str | None = None,
        source: str | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """Economic output and retail sales.

        Industrial production for the euro area, the EU and seven member states, alongside the UK's monthly
        GDP index, manufacturing output and retail sales volume. The activity side of the macro picture, on
        the same row shape as the labour and inflation datasets.

        Industrial production is the series that tells you whether a manufacturer's order book is a company
        story or a cycle story, and the UK's monthly GDP index is one of the few genuinely monthly GDP
        measures any statistics office publishes.

        Retail sales volume is included because it is the demand-side counterpart: volumes rather than values,
        so it is not flattered by the inflation dataset next door.

        ``GET /api/v11/enterprise/market/altdata/economic_output/``. Not charged. Plans: enterprise.

        Args:
            from_date: Inclusive start of the returned date window. Required - a missing value returns 400
                invalidDateRange. Also anchors instrument resolution: the instrument that owned the ticker at
                this date is the one the whole response describes. Format: YYYY-MM-DD.
            market: Restrict the response to one market. Case-insensitive. This endpoint covers: `DE`, `EA`,
                `ES`, `EU`, `FR`, `GB`, `IT`, `NL`, `PL`, `SE`. Omit it to receive every market at once - the
                rows carry their own `market`, so one request is enough to chart all of them. An unrecognized
                value returns `400 invalidMarket` naming the accepted set.
            to_date: Inclusive end of the returned date window (defaults to today). Format: YYYY-MM-DD.
            series: Restrict the response to one measure within this dataset. Case-insensitive. Carried here:
                `industrial_production_ea`, `industrial_production_eu`, `industrial_production_de`,
                `industrial_production_fr`, `industrial_production_it`, `industrial_production_es`,
                `industrial_production_nl`, `industrial_production_se`, `industrial_production_pl`,
                `gdp_monthly_index`, `retail_sales_volume`, `manufacturing_output`. Omit it to receive every
                measure. A slug is unique within a publisher rather than globally, so where several publishers
                in this dataset use the same one, pair it with `market` or `source` - an ambiguous slug
                returns `400 invalidSeries` naming the alternatives rather than guessing which country you
                meant.
            source: Restrict the response to one publisher. Case-insensitive. Feeding this endpoint:
                `eurostat_macro`, `ons_macro`. Most useful as the disambiguator for a series slug more than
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
            "economic_output/",
            params={
                "from_date": date_param(from_date),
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
        from_date: DateLike,
        market: str | None = None,
        to_date: DateLike | None = None,
        series: str | None = None,
        source: str | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """Retail electricity sales, customers and prices by US state.

        Retail electricity sold in each US state each month, with customer counts and the average price, for
        commercial, residential and industrial customers and in total, from the Energy Information
        Administration's monthly Form EIA-861M.

        Commercial sales by state are the closest thing to a monthly read on data-center load: a data center
        is a commercial customer, so a state whose commercial megawatt-hours are growing faster than its
        commercial customer count is adding large load. Virginia, Texas, Arizona, Georgia and Ohio are where
        that shows first, and it shows here about eight weeks after the month.

        The state figures are EIA's estimates for every seller in the state, not only the utilities it
        samples, so they are the denominator for a utility's share of its state and the load picture for the
        power producers that sell into it.

        ``GET /api/v11/enterprise/market/altdata/electricity_sales/``. Not charged. Plans: enterprise.

        Args:
            from_date: Inclusive start of the returned date window. Required - a missing value returns 400
                invalidDateRange. Also anchors instrument resolution: the instrument that owned the ticker at
                this date is the one the whole response describes. Format: YYYY-MM-DD.
            market: Restrict the response to one market. Case-insensitive. This endpoint covers: `US`. Omit it
                to receive every market at once - the rows carry their own `market`, so one request is enough
                to chart all of them. An unrecognized value returns `400 invalidMarket` naming the accepted
                set.
            to_date: Inclusive end of the returned date window (defaults to today). Format: YYYY-MM-DD.
            series: Restrict the response to one measure within this dataset. Case-insensitive. Carried here:
                `commercial_sales_mwh`, `commercial_customers`, `commercial_revenue_usd_thousand`,
                `commercial_price_cents_per_kwh`, `residential_sales_mwh`, `residential_customers`,
                `residential_price_cents_per_kwh`, `industrial_sales_mwh`, `industrial_price_cents_per_kwh`,
                `total_sales_mwh`, `total_revenue_usd_thousand`, `total_customers`. Omit it to receive every
                measure. A slug is unique within a publisher rather than globally, so where several publishers
                in this dataset use the same one, pair it with `market` or `source` - an ambiguous slug
                returns `400 invalidSeries` naming the alternatives rather than guessing which country you
                meant.
            source: Restrict the response to one publisher. Case-insensitive. Feeding this endpoint:
                `eia_861m_state`. Most useful as the disambiguator for a series slug more than one publisher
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
            "electricity_sales/",
            params={
                "from_date": date_param(from_date),
                "market": market,
                "to_date": date_param(to_date),
                "series": series,
                "source": source,
                "page": page,
                "page_size": page_size,
            },
            metered=False,
        )

    def freight_capacity(
        self,
        *,
        from_date: DateLike,
        market: str | None = None,
        to_date: DateLike | None = None,
        series: str | None = None,
        source: str | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """US trucking capacity.

        US trucking capacity, monthly: how many motor carriers are active, how many went inactive, and the net
        change - from the Federal Motor Carrier Safety Administration's own registration data.

        Truckload is a capacity-cycle business, and capacity is exactly what this counts. Carriers leaving the
        market in size is the leading indicator of the rate cycle turning up; a surge of new registrations is
        the opposite. The listed truckers report the consequence a quarter or two later.

        Net carrier change is one of the cleanest sector-level signals in the alt-data catalogue, and it is a
        public registration file nobody had bothered to turn into a time series.

        ``GET /api/v11/enterprise/market/altdata/freight_capacity/``. Not charged. Plans: enterprise.

        Args:
            from_date: Inclusive start of the returned date window. Required - a missing value returns 400
                invalidDateRange. Also anchors instrument resolution: the instrument that owned the ticker at
                this date is the one the whole response describes. Format: YYYY-MM-DD.
            market: Restrict the response to one market. Case-insensitive. This endpoint covers: `US`. Omit it
                to receive every market at once - the rows carry their own `market`, so one request is enough
                to chart all of them. An unrecognized value returns `400 invalidMarket` naming the accepted
                set.
            to_date: Inclusive end of the returned date window (defaults to today). Format: YYYY-MM-DD.
            series: Restrict the response to one measure within this dataset. Case-insensitive. Carried here:
                `carrier_registrations_active`, `carrier_registrations_inactive`, `carrier_registrations_net`.
                Omit it to receive every measure. A slug is unique within a publisher rather than globally, so
                where several publishers in this dataset use the same one, pair it with `market` or `source` -
                an ambiguous slug returns `400 invalidSeries` naming the alternatives rather than guessing
                which country you meant.
            source: Restrict the response to one publisher. Case-insensitive. Feeding this endpoint:
                `fmcsa_carriers`. Most useful as the disambiguator for a series slug more than one publisher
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
            "freight_capacity/",
            params={
                "from_date": date_param(from_date),
                "market": market,
                "to_date": date_param(to_date),
                "series": series,
                "source": source,
                "page": page,
                "page_size": page_size,
            },
            metered=False,
        )

    def futures_positioning(
        self,
        *,
        from_date: DateLike,
        market: str | None = None,
        to_date: DateLike | None = None,
        series: str | None = None,
        source: str | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """Futures positioning by trader class (CFTC Commitments of Traders).

        The CFTC's Commitments of Traders: how many futures contracts each class of trader holds long and
        short in every US futures market, as of each Tuesday. Speculators and hedgers in the legacy report;
        producers, swap dealers and managed money in physical commodities; dealers, asset managers and
        leveraged funds in equity-index, rate and currency futures.

        It is the standard weekly read on positioning. A record net long among leveraged funds or managed
        money is a crowded trade, and the week it starts to shrink is usually the week the price turns.
        Equity-index and Treasury futures positioning says how funds are leaning before any 13F does.

        Each row is one futures market, identified by its CFTC contract market code (``13874A`` is the E-mini
        S&P 500, ``067651`` WTI crude, ``088691`` gold), with the market's name as the CFTC printed it that
        week.

        ``GET /api/v11/enterprise/market/altdata/futures_positioning/``. Not charged. Plans: enterprise.

        Args:
            from_date: Inclusive start of the returned date window. Required - a missing value returns 400
                invalidDateRange. Also anchors instrument resolution: the instrument that owned the ticker at
                this date is the one the whole response describes. Format: YYYY-MM-DD.
            market: Restrict the response to one market. Case-insensitive. This endpoint covers: `US`. Omit it
                to receive every market at once - the rows carry their own `market`, so one request is enough
                to chart all of them. An unrecognized value returns `400 invalidMarket` naming the accepted
                set.
            to_date: Inclusive end of the returned date window (defaults to today). Format: YYYY-MM-DD.
            series: Restrict the response to one measure within this dataset. Case-insensitive. Carried here:
                `open_interest`, `noncommercial_long`, `noncommercial_short`, `commercial_long`,
                `commercial_short`, `producer_merchant_long`, `producer_merchant_short`, `swap_dealer_long`,
                `swap_dealer_short`, `managed_money_long`, `managed_money_short`, `dealer_long` (and 7 more -
                see the Alt Data catalog). Omit it to receive every measure. A slug is unique within a
                publisher rather than globally, so where several publishers in this dataset use the same one,
                pair it with `market` or `source` - an ambiguous slug returns `400 invalidSeries` naming the
                alternatives rather than guessing which country you meant.
            source: Restrict the response to one publisher. Case-insensitive. Feeding this endpoint:
                `cftc_cot`. Most useful as the disambiguator for a series slug more than one publisher uses.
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
            "futures_positioning/",
            params={
                "from_date": date_param(from_date),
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
        from_date: DateLike,
        market: str | None = None,
        to_date: DateLike | None = None,
        series: str | None = None,
        source: str | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """Macau gross gaming revenue and US state gaming totals.

        What whole gaming markets took from players, as their regulators print it, with no operator dimension:
        Macau's gross gaming revenue from the DICJ, and the statewide totals four US regulators publish for
        New Jersey, Pennsylvania, New York and Nevada.

        Macau: the monthly total from games of fortune with its year-on-year change, and the quarterly split
        by game type, VIP baccarat, mass-market baccarat, slot machines and the rest. It is one of very few
        numbers a regulator releases before any operator does, on the first working day after the month ends,
        and six listed concessionaires report against it: Sands China, Galaxy Entertainment, Wynn Macau, MGM
        China, Melco and SJM. The print itself is the event.

        United States: New Jersey's casino, online casino and sportsbook revenue, Pennsylvania's sports
        wagering and online casino totals, New York's weekly mobile sports handle and revenue, and Nevada's
        monthly gaming win statewide and for the Las Vegas Strip, downtown, the Boulder Strip and the two
        largest counties. Each series names its own market (``MO``, ``US-NJ``, ``US-PA``, ``US-NY``,
        ``US-NV``), so select one; they are never added together.

        ``GET /api/v11/enterprise/market/altdata/gaming_revenue/``. Not charged. Plans: enterprise.

        Args:
            from_date: Inclusive start of the returned date window. Required - a missing value returns 400
                invalidDateRange. Also anchors instrument resolution: the instrument that owned the ticker at
                this date is the one the whole response describes. Format: YYYY-MM-DD.
            market: Restrict the response to one market. Case-insensitive. This endpoint covers: `MO`,
                `US-NJ`, `US-NV`, `US-NY`, `US-PA`. Omit it to receive every market at once - the rows carry
                their own `market`, so one request is enough to chart all of them. An unrecognized value
                returns `400 invalidMarket` naming the accepted set.
            to_date: Inclusive end of the returned date window (defaults to today). Format: YYYY-MM-DD.
            series: Restrict the response to one measure within this dataset. Case-insensitive. Carried here:
                `nj_slot_win`, `nj_table_game_win`, `nj_casino_win`, `nj_igaming_win`,
                `nj_online_sports_revenue`, `nj_retail_sports_revenue`, `nj_total_gaming_revenue`,
                `pa_online_sports_handle`, `pa_online_sports_revenue`, `pa_online_sports_promo_credits`,
                `pa_online_sports_taxable_revenue`, `pa_retail_sports_handle` (and 21 more - see the Alt Data
                catalog). Omit it to receive every measure. A slug is unique within a publisher rather than
                globally, so where several publishers in this dataset use the same one, pair it with `market`
                or `source` - an ambiguous slug returns `400 invalidSeries` naming the alternatives rather
                than guessing which country you meant.
            source: Restrict the response to one publisher. Case-insensitive. Feeding this endpoint:
                `us_state_gaming_market`, `macau_dicj_ggr`. Most useful as the disambiguator for a series slug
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
            "gaming_revenue/",
            params={
                "from_date": date_param(from_date),
                "market": market,
                "to_date": date_param(to_date),
                "series": series,
                "source": source,
                "page": page,
                "page_size": page_size,
            },
            metered=False,
        )

    def healthcare_enrollment(
        self,
        *,
        from_date: DateLike,
        market: str | None = None,
        to_date: DateLike | None = None,
        series: str | None = None,
        source: str | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """Medicare enrollment.

        Medicare enrolment in the United States, monthly: total beneficiaries, Medicare Advantage
        beneficiaries, and the share of the programme that Advantage plans have taken.

        Medicare Advantage penetration is the structural story behind every US managed-care name. The share
        moving is the addressable market moving, and it is published by CMS on a monthly clock with more than
        a decade of history - well before any insurer discusses membership on a call.

        Read it as the size and shape of the pool the listed insurers compete for.

        ``GET /api/v11/enterprise/market/altdata/healthcare_enrollment/``. Not charged. Plans: enterprise.

        Args:
            from_date: Inclusive start of the returned date window. Required - a missing value returns 400
                invalidDateRange. Also anchors instrument resolution: the instrument that owned the ticker at
                this date is the one the whole response describes. Format: YYYY-MM-DD.
            market: Restrict the response to one market. Case-insensitive. This endpoint covers: `US`. Omit it
                to receive every market at once - the rows carry their own `market`, so one request is enough
                to chart all of them. An unrecognized value returns `400 invalidMarket` naming the accepted
                set.
            to_date: Inclusive end of the returned date window (defaults to today). Format: YYYY-MM-DD.
            series: Restrict the response to one measure within this dataset. Case-insensitive. Carried here:
                `ma_beneficiaries`, `total_beneficiaries`, `ma_penetration_pct`. Omit it to receive every
                measure. A slug is unique within a publisher rather than globally, so where several publishers
                in this dataset use the same one, pair it with `market` or `source` - an ambiguous slug
                returns `400 invalidSeries` naming the alternatives rather than guessing which country you
                meant.
            source: Restrict the response to one publisher. Case-insensitive. Feeding this endpoint:
                `cms_medicare_enrollment`. Most useful as the disambiguator for a series slug more than one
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
            "healthcare_enrollment/",
            params={
                "from_date": date_param(from_date),
                "market": market,
                "to_date": date_param(to_date),
                "series": series,
                "source": source,
                "page": page,
                "page_size": page_size,
            },
            metered=False,
        )

    def inflation(
        self,
        *,
        from_date: DateLike,
        market: str | None = None,
        to_date: DateLike | None = None,
        series: str | None = None,
        source: str | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """Consumer price inflation.

        Consumer price inflation across twelve markets on one endpoint: US CPI-U headline and core, both as an
        index and as the annual rate; UK CPI and CPIH; euro-area, EU and seven member-state HICP; and the
        Canadian CPI - each exactly as its own statistics office states it.

        These are the prints that move rates, and therefore everything priced off them. Having them in one
        shape, with the publication date attached to every reading, is what makes them usable in a model
        rather than in a chart: the annual rate for July is published in August, and a series keyed on the
        reference month reads it a fortnight before it existed.

        Headline and core are both served for the US, so the measure central banks actually watch does not
        have to be derived.

        ``GET /api/v11/enterprise/market/altdata/inflation/``. Not charged. Plans: enterprise.

        Args:
            from_date: Inclusive start of the returned date window. Required - a missing value returns 400
                invalidDateRange. Also anchors instrument resolution: the instrument that owned the ticker at
                this date is the one the whole response describes. Format: YYYY-MM-DD.
            market: Restrict the response to one market. Case-insensitive. This endpoint covers: `CA`, `DE`,
                `EA`, `ES`, `EU`, `FR`, `GB`, `IT`, `NL`, `PL`, `SE`, `US`. Omit it to receive every market at
                once - the rows carry their own `market`, so one request is enough to chart all of them. An
                unrecognized value returns `400 invalidMarket` naming the accepted set.
            to_date: Inclusive end of the returned date window (defaults to today). Format: YYYY-MM-DD.
            series: Restrict the response to one measure within this dataset. Case-insensitive. Carried here:
                `cpi_all_items`, `cpi_annual_rate`, `cpi_core`, `cpi_core_annual_rate`,
                `ppi_data_processing_hosting`, `ppi_hosting_it_infrastructure`, `ppi_computer_manufacturing`,
                `ppi_storage_device_manufacturing`, `ppi_semiconductor_manufacturing`,
                `ppi_integrated_circuits`, `ppi_electronic_components`, `ppi_computers_and_equipment` (and 13
                more - see the Alt Data catalog). Omit it to receive every measure. A slug is unique within a
                publisher rather than globally, so where several publishers in this dataset use the same one,
                pair it with `market` or `source` - an ambiguous slug returns `400 invalidSeries` naming the
                alternatives rather than guessing which country you meant.
            source: Restrict the response to one publisher. Case-insensitive. Feeding this endpoint:
                `bls_labour`, `bls_computing_prices`, `ons_macro`, `statcan_labour`, `eurostat_macro`. Most
                useful as the disambiguator for a series slug more than one publisher uses. An unrecognized
                value returns `400 invalidSource` naming the accepted set.
            page: The page to fetch, counted from 1: a value below 1 raises ``ValueError``, and ``True`` or
                ``False`` ``TypeError``, before any request is sent. The API's default is the first page.
                ``pages()``, ``all()`` and ``iter_rows()`` on the response continue from the page fetched.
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
            "inflation/",
            params={
                "from_date": date_param(from_date),
                "market": market,
                "to_date": date_param(to_date),
                "series": series,
                "source": source,
                "page": page,
                "page_size": page_size,
            },
            metered=False,
        )

    def labor_market(
        self,
        *,
        from_date: DateLike,
        market: str | None = None,
        to_date: DateLike | None = None,
        series: str | None = None,
        source: str | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """Labor market.

        The labour-market prints markets actually trade: US non-farm payrolls, the unemployment rate,
        participation, average hourly earnings and job openings from the Bureau of Labor Statistics; weekly
        initial and continued jobless claims from the Department of Labor; the UK rate, employment rate,
        vacancies, claimant count and earnings growth from the ONS; Canadian employment and labour force from
        Statistics Canada; and unemployment for the euro area, the EU and seven member states from Eurostat.

        One endpoint, one row shape, twelve markets. The alternative is a different portal, a different
        vintage convention and a different release calendar for each statistical office - which is why most
        people end up paying for this and then re-deriving it anyway.

        Weekly claims are here alongside the monthly prints because they are the highest-frequency read on US
        labour there is: a 5-day lag against roughly 7 days for payrolls and 36 for job openings.

        ``GET /api/v11/enterprise/market/altdata/labor_market/``. Not charged. Plans: enterprise.

        Args:
            from_date: Inclusive start of the returned date window. Required - a missing value returns 400
                invalidDateRange. Also anchors instrument resolution: the instrument that owned the ticker at
                this date is the one the whole response describes. Format: YYYY-MM-DD.
            market: Restrict the response to one market. Case-insensitive. This endpoint covers: `CA`, `DE`,
                `EA`, `ES`, `EU`, `FR`, `GB`, `IT`, `NL`, `PL`, `SE`, `US`. Omit it to receive every market at
                once - the rows carry their own `market`, so one request is enough to chart all of them. An
                unrecognized value returns `400 invalidMarket` naming the accepted set.
            to_date: Inclusive end of the returned date window (defaults to today). Format: YYYY-MM-DD.
            series: Restrict the response to one measure within this dataset. Case-insensitive. Carried here:
                `nonfarm_payrolls`, `unemployment_rate`, `participation_rate`, `average_hourly_earnings`,
                `job_openings`, `initial_claims_nsa`, `continued_claims_nsa`, `employment_rate`, `vacancies`,
                `weekly_earnings_growth`, `claimant_count`, `employment` (and 10 more - see the Alt Data
                catalog). Omit it to receive every measure. A slug is unique within a publisher rather than
                globally, so where several publishers in this dataset use the same one, pair it with `market`
                or `source` - an ambiguous slug returns `400 invalidSeries` naming the alternatives rather
                than guessing which country you meant.
            source: Restrict the response to one publisher. Case-insensitive. Feeding this endpoint:
                `bls_labour`, `dol_claims`, `ons_macro`, `statcan_labour`, `eurostat_macro`. Most useful as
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
            "labor_market/",
            params={
                "from_date": date_param(from_date),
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
        from_date: DateLike,
        market: str | None = None,
        to_date: DateLike | None = None,
        series: str | None = None,
        source: str | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """WARN Act layoff notices by state.

        Monthly totals of the WARN Act mass-layoff and plant-closure notices filed with each covered US state,
        and the employees those notices name.

        Employers must notify the state at least 60 days before the cuts, so a state's notice count moves
        ahead of its initial unemployment claims. The per-employer notices behind these totals are served by
        the per-instrument layoff_notices endpoint.

        ``GET /api/v11/enterprise/market/altdata/layoff_notices/``. Not charged. Plans: enterprise.

        Args:
            from_date: Inclusive start of the returned date window. Required - a missing value returns 400
                invalidDateRange. Also anchors instrument resolution: the instrument that owned the ticker at
                this date is the one the whole response describes. Format: YYYY-MM-DD.
            market: Restrict the response to one market. Case-insensitive. This endpoint covers: `US`. Omit it
                to receive every market at once - the rows carry their own `market`, so one request is enough
                to chart all of them. An unrecognized value returns `400 invalidMarket` naming the accepted
                set.
            to_date: Inclusive end of the returned date window (defaults to today). Format: YYYY-MM-DD.
            series: Restrict the response to one measure within this dataset. Case-insensitive. Carried here:
                `warn_state_employees_affected`, `warn_state_notice_count`. Omit it to receive every measure.
                A slug is unique within a publisher rather than globally, so where several publishers in this
                dataset use the same one, pair it with `market` or `source` - an ambiguous slug returns `400
                invalidSeries` naming the alternatives rather than guessing which country you meant.
            source: Restrict the response to one publisher. Case-insensitive. Feeding this endpoint:
                `warn_notices_state`. Most useful as the disambiguator for a series slug more than one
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
            "layoff_notices/",
            params={
                "from_date": date_param(from_date),
                "market": market,
                "to_date": date_param(to_date),
                "series": series,
                "source": source,
                "page": page,
                "page_size": page_size,
            },
            metered=False,
        )

    def livestock_disease(
        self,
        *,
        from_date: DateLike,
        market: str | None = None,
        to_date: DateLike | None = None,
        series: str | None = None,
        source: str | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """Confirmed bird flu detections in US poultry flocks.

        Confirmed detections of highly pathogenic avian influenza in US poultry flocks, from the USDA's Animal
        and Plant Health Inspection Service: flocks and birds affected per day, with the birds split into
        table-egg layers, broilers and turkeys, and commercial flocks told apart from backyard ones.

        A confirmed commercial flock is depopulated whole, so layer losses are a direct cut to egg supply and
        have moved wholesale egg prices, and the egg producers, within days of a large detection.

        ``GET /api/v11/enterprise/market/altdata/livestock_disease/``. Not charged. Plans: enterprise.

        Args:
            from_date: Inclusive start of the returned date window. Required - a missing value returns 400
                invalidDateRange. Also anchors instrument resolution: the instrument that owned the ticker at
                this date is the one the whole response describes. Format: YYYY-MM-DD.
            market: Restrict the response to one market. Case-insensitive. This endpoint covers: `US`. Omit it
                to receive every market at once - the rows carry their own `market`, so one request is enough
                to chart all of them. An unrecognized value returns `400 invalidMarket` naming the accepted
                set.
            to_date: Inclusive end of the returned date window (defaults to today). Format: YYYY-MM-DD.
            series: Restrict the response to one measure within this dataset. Case-insensitive. Carried here:
                `confirmed_flocks`, `commercial_flocks`, `backyard_flocks`, `birds_affected`,
                `birds_affected_layers`, `birds_affected_broilers`, `birds_affected_turkeys`,
                `backyard_flocks_monthly`, `commercial_flocks_weekly`, `backyard_flocks_weekly`,
                `dairy_herds_weekly`. Omit it to receive every measure. A slug is unique within a publisher
                rather than globally, so where several publishers in this dataset use the same one, pair it
                with `market` or `source` - an ambiguous slug returns `400 invalidSeries` naming the
                alternatives rather than guessing which country you meant.
            source: Restrict the response to one publisher. Case-insensitive. Feeding this endpoint:
                `usda_hpai_detections`. Most useful as the disambiguator for a series slug more than one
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
            "livestock_disease/",
            params={
                "from_date": date_param(from_date),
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
        from_date: DateLike,
        market: str | None = None,
        to_date: DateLike | None = None,
        series: str | None = None,
        source: str | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """LLM token prices, full list, and the ORTEX token price index.

        What large language models charge per million tokens, and ORTEX's index of how those prices are
        changing. Input and output list prices for every priced text model on OpenRouter's public model list,
        with its cached-input price and context window; the median, the cheapest and the model count per model
        author and per price tier; and the model owners' own list prices from LiteLLM's open price file.

        The ORTEX LLM token price index combines the two lists into one like-for-like figure. Each model in
        each list is a constituent, priced as three parts input to one part output. The index starts at 100
        and moves by the average change in each constituent's price against its own previous price, so a model
        being launched or retired cannot move it. Constituents count equally within a list and the two lists
        count equally. It is equal-weighted, not weighted by usage. The all-models index and each tier's index
        start at 100 on their own first day, so compare their changes, not their levels.

        Token prices are the revenue side of the AI build-out. They are set by a handful of labs, most of them
        private, which is why this is the full list and is market-level: the entity is a model, an author or a
        tier, not a listing. The per-instrument llm_token_prices endpoint serves a listed company's own models
        from the same observations.

        ``GET /api/v11/enterprise/market/altdata/llm_token_prices/``. Not charged. Plans: enterprise.

        Args:
            from_date: Inclusive start of the returned date window. Required - a missing value returns 400
                invalidDateRange. Also anchors instrument resolution: the instrument that owned the ticker at
                this date is the one the whole response describes. Format: YYYY-MM-DD.
            market: Restrict the response to one market. Case-insensitive. This endpoint covers: `GLOBAL`.
                Omit it to receive every market at once - the rows carry their own `market`, so one request is
                enough to chart all of them. An unrecognized value returns `400 invalidMarket` naming the
                accepted set.
            to_date: Inclusive end of the returned date window (defaults to today). Format: YYYY-MM-DD.
            series: Restrict the response to one measure within this dataset. Case-insensitive. Carried here:
                `token_price_index`, `blended_median_price`, `constituent_count`, `output_price`,
                `input_price`, `cached_input_price`, `context_window`, `provider_median_output_price`,
                `provider_median_input_price`, `provider_lowest_output_price`, `provider_lowest_input_price`,
                `provider_model_count` (and 9 more - see the Alt Data catalog). Omit it to receive every
                measure. A slug is unique within a publisher rather than globally, so where several publishers
                in this dataset use the same one, pair it with `market` or `source` - an ambiguous slug
                returns `400 invalidSeries` naming the alternatives rather than guessing which country you
                meant.
            source: Restrict the response to one publisher. Case-insensitive. Feeding this endpoint:
                `ortex_llm_token_price_index`, `llm_token_prices`. Most useful as the disambiguator for a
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
            "llm_token_prices/",
            params={
                "from_date": date_param(from_date),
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
        from_date: DateLike,
        market: str | None = None,
        to_date: DateLike | None = None,
        series: str | None = None,
        source: str | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """LLM token volume by model, full list.

        How many tokens pass through OpenRouter each day, per model: the fifty most-used public models, one
        row for every other model together, the sum per model author and the day's total.

        It is the only public daily count of AI model usage that names the model, and it is the demand the AI
        build-out is priced on. A new model's share in its first weeks is the fastest public read on how a
        launch landed. This is the full list; the per-instrument llm_token_volume endpoint serves a listed
        company's own models from the same observations.

        ``GET /api/v11/enterprise/market/altdata/llm_token_volume/``. Not charged. Plans: enterprise.

        Args:
            from_date: Inclusive start of the returned date window. Required - a missing value returns 400
                invalidDateRange. Also anchors instrument resolution: the instrument that owned the ticker at
                this date is the one the whole response describes. Format: YYYY-MM-DD.
            market: Restrict the response to one market. Case-insensitive. This endpoint covers: `GLOBAL`.
                Omit it to receive every market at once - the rows carry their own `market`, so one request is
                enough to chart all of them. An unrecognized value returns `400 invalidMarket` naming the
                accepted set.
            to_date: Inclusive end of the returned date window (defaults to today). Format: YYYY-MM-DD.
            series: Restrict the response to one measure within this dataset. Case-insensitive. Carried here:
                `total_tokens`, `model_tokens`, `author_tokens`. Omit it to receive every measure. A slug is
                unique within a publisher rather than globally, so where several publishers in this dataset
                use the same one, pair it with `market` or `source` - an ambiguous slug returns `400
                invalidSeries` naming the alternatives rather than guessing which country you meant.
            source: Restrict the response to one publisher. Case-insensitive. Feeding this endpoint:
                `openrouter_token_volume`. Most useful as the disambiguator for a series slug more than one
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
            "llm_token_volume/",
            params={
                "from_date": date_param(from_date),
                "market": market,
                "to_date": date_param(to_date),
                "series": series,
                "source": source,
                "page": page,
                "page_size": page_size,
            },
            metered=False,
        )

    def policy_rates(
        self,
        *,
        from_date: DateLike,
        market: str | None = None,
        to_date: DateLike | None = None,
        series: str | None = None,
        source: str | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """Central bank policy rates.

        The policy rate of the Federal Reserve, the Bank of England and the Bank of Canada, day by day: the
        federal funds target range and the effective rate that trades inside it, Bank Rate, and the overnight
        rate target.

        The policy rate is the first input to every discount rate, every floating-rate coupon and every bank's
        net interest margin. Held next to the inflation and labour datasets, it shows what the central bank
        did about the figures those datasets carry.

        Each rate is the central bank's own published figure, on one row shape across the three.

        ``GET /api/v11/enterprise/market/altdata/policy_rates/``. Not charged. Plans: enterprise.

        Args:
            from_date: Inclusive start of the returned date window. Required - a missing value returns 400
                invalidDateRange. Also anchors instrument resolution: the instrument that owned the ticker at
                this date is the one the whole response describes. Format: YYYY-MM-DD.
            market: Restrict the response to one market. Case-insensitive. This endpoint covers: `CA`, `GB`,
                `US`. Omit it to receive every market at once - the rows carry their own `market`, so one
                request is enough to chart all of them. An unrecognized value returns `400 invalidMarket`
                naming the accepted set.
            to_date: Inclusive end of the returned date window (defaults to today). Format: YYYY-MM-DD.
            series: Restrict the response to one measure within this dataset. Case-insensitive. Carried here:
                `fed_funds_target_upper`, `fed_funds_target_lower`, `fed_funds_effective`, `boe_bank_rate`,
                `boc_overnight_target`. Omit it to receive every measure. A slug is unique within a publisher
                rather than globally, so where several publishers in this dataset use the same one, pair it
                with `market` or `source` - an ambiguous slug returns `400 invalidSeries` naming the
                alternatives rather than guessing which country you meant.
            source: Restrict the response to one publisher. Case-insensitive. Feeding this endpoint:
                `central_bank_rates`. Most useful as the disambiguator for a series slug more than one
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
            "policy_rates/",
            params={
                "from_date": date_param(from_date),
                "market": market,
                "to_date": date_param(to_date),
                "series": series,
                "source": source,
                "page": page,
                "page_size": page_size,
            },
            metered=False,
        )

    def positioning_gauge(
        self,
        *,
        from_date: DateLike,
        market: str | None = None,
        to_date: DateLike | None = None,
        series: str | None = None,
        source: str | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """ORTEX positioning gauge for US equities.

        The ORTEX positioning gauge: one daily number from 0 to 100 for how US equities are positioned. It is
        a fear and greed style reading built only on positioning data ORTEX measures itself: short interest,
        its change over 20 trading days, how many stocks are expensive to borrow and the put/call ratio, each
        taken across the S&P 500 as it stood that day.

        Each component is read as the percentile of today's value within its own last two years and turned so
        that a higher score always means more bullish positioning. The gauge is the equal-weighted mean of the
        component scores; nothing is fitted or weighted. 0-20 is extreme bearish, 20-40 bearish, 40-60
        neutral, 60-80 bullish and 80-100 extreme bullish.

        ``GET /api/v11/enterprise/market/altdata/positioning_gauge/``. Not charged. Plans: enterprise.

        Args:
            from_date: Inclusive start of the returned date window. Required - a missing value returns 400
                invalidDateRange. Also anchors instrument resolution: the instrument that owned the ticker at
                this date is the one the whole response describes. Format: YYYY-MM-DD.
            market: Restrict the response to one market. Case-insensitive. This endpoint covers: `US`. Omit it
                to receive every market at once - the rows carry their own `market`, so one request is enough
                to chart all of them. An unrecognized value returns `400 invalidMarket` naming the accepted
                set.
            to_date: Inclusive end of the returned date window (defaults to today). Format: YYYY-MM-DD.
            series: Restrict the response to one measure within this dataset. Case-insensitive. Carried here:
                `gauge`, `score_si_level`, `raw_si_level`, `score_si_change_20d`, `raw_si_change_20d`,
                `score_borrow_special`, `raw_borrow_special`, `score_put_call`, `raw_put_call`. Omit it to
                receive every measure. A slug is unique within a publisher rather than globally, so where
                several publishers in this dataset use the same one, pair it with `market` or `source` - an
                ambiguous slug returns `400 invalidSeries` naming the alternatives rather than guessing which
                country you meant.
            source: Restrict the response to one publisher. Case-insensitive. Feeding this endpoint:
                `ortex_positioning_gauge`. Most useful as the disambiguator for a series slug more than one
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
            "positioning_gauge/",
            params={
                "from_date": date_param(from_date),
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
        from_date: DateLike,
        market: str | None = None,
        to_date: DateLike | None = None,
        series: str | None = None,
        source: str | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """US private raises by industry from Form D, Regulation A and crowdfunding notices.

        The US private capital market as the SEC sees it: new Form D offering notices every day and week, the
        money their issuers set out to raise and had already raised, by the industry group the issuer states,
        with Regulation A mini-IPOs and crowdfunding offerings weekly.

        A Form D is filed within 15 days of the first sale, which makes these the earliest public count of
        venture rounds, fund closes and private company raises, by sector, well ahead of any survey of private
        funding.

        ``GET /api/v11/enterprise/market/altdata/private_offerings/``. Not charged. Plans: enterprise.

        Args:
            from_date: Inclusive start of the returned date window. Required - a missing value returns 400
                invalidDateRange. Also anchors instrument resolution: the instrument that owned the ticker at
                this date is the one the whole response describes. Format: YYYY-MM-DD.
            market: Restrict the response to one market. Case-insensitive. This endpoint covers: `US`. Omit it
                to receive every market at once - the rows carry their own `market`, so one request is enough
                to chart all of them. An unrecognized value returns `400 invalidMarket` naming the accepted
                set.
            to_date: Inclusive end of the returned date window (defaults to today). Format: YYYY-MM-DD.
            series: Restrict the response to one measure within this dataset. Case-insensitive. Carried here:
                `form_d_new_offerings`, `form_d_offering_amount`, `form_d_amount_sold`,
                `form_d_new_offerings_weekly`, `form_d_offering_amount_weekly`, `form_d_amount_sold_weekly`,
                `reg_a_new_offerings_weekly`, `reg_a_offering_amount_weekly`, `reg_cf_new_offerings_weekly`,
                `reg_cf_target_amount_weekly`, `reg_cf_maximum_amount_weekly`. Omit it to receive every
                measure. A slug is unique within a publisher rather than globally, so where several publishers
                in this dataset use the same one, pair it with `market` or `source` - an ambiguous slug
                returns `400 invalidSeries` naming the alternatives rather than guessing which country you
                meant.
            source: Restrict the response to one publisher. Case-insensitive. Feeding this endpoint:
                `edgar_form_d`. Most useful as the disambiguator for a series slug more than one publisher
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
            "private_offerings/",
            params={
                "from_date": date_param(from_date),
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
        from_date: DateLike,
        market: str | None = None,
        to_date: DateLike | None = None,
        series: str | None = None,
        source: str | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """Retail electricity plan prices by delivery area, and the ORTEX Texas retail power price index.

        Texas retail electricity prices as a market: the plan prices in each delivery area across every
        provider (``texas_power_to_choose_area``), and the ORTEX Texas retail power price index
        (``ortex_texas_retail_power_index``), what a 12-month fixed-rate plan costs a new household customer
        per delivery area and for the state. Both are computed daily from every offer on the state regulator's
        comparison site.

        The index has two series for two questions. ``fixed_12m_median_price`` says what power costs today:
        the median across providers, each provider counted once per area. ``fixed_12m_matched_index`` says how
        prices have changed: a like-for-like index, 100 on ORTEX's first capture, that moves by the geometric
        mean of each provider's price over its own previous price, so a provider joining or leaving the site
        cannot move it.

        ``list_to_realized_ratio`` sets the Texas median against the average residential price Texans actually
        paid, from EIA's monthly Form 861M: above one, new-customer offers cost more than the average bill.

        ``GET /api/v11/enterprise/market/altdata/retail_power_prices/``. Not charged. Plans: enterprise.

        Args:
            from_date: Inclusive start of the returned date window. Required - a missing value returns 400
                invalidDateRange. Also anchors instrument resolution: the instrument that owned the ticker at
                this date is the one the whole response describes. Format: YYYY-MM-DD.
            market: Restrict the response to one market. Case-insensitive. This endpoint covers: `US-TX`. Omit
                it to receive every market at once - the rows carry their own `market`, so one request is
                enough to chart all of them. An unrecognized value returns `400 invalidMarket` naming the
                accepted set.
            to_date: Inclusive end of the returned date window (defaults to today). Format: YYYY-MM-DD.
            series: Restrict the response to one measure within this dataset. Case-insensitive. Carried here:
                `area_median_price_1000kwh`, `area_lowest_price_1000kwh`, `area_median_price_500kwh`,
                `area_median_price_2000kwh`, `area_median_fixed_12m_price_1000kwh`,
                `area_renewable_share_pct`, `area_plan_count`, `area_provider_count`,
                `fixed_12m_median_price`, `fixed_12m_lowest_price`, `fixed_12m_matched_index`,
                `provider_count` (and 2 more - see the Alt Data catalog). Omit it to receive every measure. A
                slug is unique within a publisher rather than globally, so where several publishers in this
                dataset use the same one, pair it with `market` or `source` - an ambiguous slug returns `400
                invalidSeries` naming the alternatives rather than guessing which country you meant.
            source: Restrict the response to one publisher. Case-insensitive. Feeding this endpoint:
                `texas_power_to_choose_area`, `ortex_texas_retail_power_index`. Most useful as the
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
            "retail_power_prices/",
            params={
                "from_date": date_param(from_date),
                "market": market,
                "to_date": date_param(to_date),
                "series": series,
                "source": source,
                "page": page,
                "page_size": page_size,
            },
            metered=False,
        )

    def shipping_traffic(
        self,
        *,
        from_date: DateLike,
        market: str | None = None,
        to_date: DateLike | None = None,
        series: str | None = None,
        source: str | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """Ship traffic through maritime chokepoints and ports, and the ORTEX chokepoint index.

        Ships passing the world's maritime chokepoints and calling at its larger ports each day, from IMF
        PortWatch's satellite vessel tracking: transits of Suez, Panama, Hormuz, Bab el-Mandeb, Malacca and 23
        other straits by vessel type with the capacity of the ships, and port calls by vessel type with
        estimated import and export tonnes.

        With them, the ORTEX chokepoint transit index: one number a day for traffic through all 28
        chokepoints, and one each for container ships and tankers, with 2019 as 100. It is a read on world
        seaborne trade weeks ahead of port authority and customs statistics.

        ``GET /api/v11/enterprise/market/altdata/shipping_traffic/``. Not charged. Plans: enterprise.

        Args:
            from_date: Inclusive start of the returned date window. Required - a missing value returns 400
                invalidDateRange. Also anchors instrument resolution: the instrument that owned the ticker at
                this date is the one the whole response describes. Format: YYYY-MM-DD.
            market: Restrict the response to one market. Case-insensitive. This endpoint covers: `GLOBAL`.
                Omit it to receive every market at once - the rows carry their own `market`, so one request is
                enough to chart all of them. An unrecognized value returns `400 invalidMarket` naming the
                accepted set.
            to_date: Inclusive end of the returned date window (defaults to today). Format: YYYY-MM-DD.
            series: Restrict the response to one measure within this dataset. Case-insensitive. Carried here:
                `chokepoint_transits`, `chokepoint_transits_container`, `chokepoint_transits_dry_bulk`,
                `chokepoint_transits_tanker`, `chokepoint_transits_general_cargo`, `chokepoint_transits_roro`,
                `chokepoint_capacity`, `chokepoint_capacity_container`, `chokepoint_capacity_dry_bulk`,
                `chokepoint_capacity_tanker`, `port_calls`, `port_calls_container` (and 10 more - see the Alt
                Data catalog). Omit it to receive every measure. A slug is unique within a publisher rather
                than globally, so where several publishers in this dataset use the same one, pair it with
                `market` or `source` - an ambiguous slug returns `400 invalidSeries` naming the alternatives
                rather than guessing which country you meant.
            source: Restrict the response to one publisher. Case-insensitive. Feeding this endpoint:
                `imf_portwatch`, `ortex_chokepoint_index`. Most useful as the disambiguator for a series slug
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
            "shipping_traffic/",
            params={
                "from_date": date_param(from_date),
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
        from_date: DateLike,
        market: str | None = None,
        to_date: DateLike | None = None,
        series: str | None = None,
        source: str | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """Solar and storage interconnections, California state totals.

        How many rooftop solar and storage systems were connected to the grid in California each month, and
        how much solar and storage capacity, in total across Pacific Gas and Electric, Southern California
        Edison and San Diego Gas & Electric, counted from their project-level interconnection records.

        These are the denominators for the per-company route: a maker's or installer's systems over
        ``state_systems`` is its share of the month. They also carry the one storage reading the records
        support, the number of sites with storage and their capacity.

        ``GET /api/v11/enterprise/market/altdata/solar_interconnections/``. Not charged. Plans: enterprise.

        Args:
            from_date: Inclusive start of the returned date window. Required - a missing value returns 400
                invalidDateRange. Also anchors instrument resolution: the instrument that owned the ticker at
                this date is the one the whole response describes. Format: YYYY-MM-DD.
            market: Restrict the response to one market. Case-insensitive. This endpoint covers: `US-CA`. Omit
                it to receive every market at once - the rows carry their own `market`, so one request is
                enough to chart all of them. An unrecognized value returns `400 invalidMarket` naming the
                accepted set.
            to_date: Inclusive end of the returned date window (defaults to today). Format: YYYY-MM-DD.
            series: Restrict the response to one measure within this dataset. Case-insensitive. Carried here:
                `state_systems`, `state_solar_capacity_kw_dc`, `state_storage_systems`,
                `state_storage_capacity_kwh`. Omit it to receive every measure. A slug is unique within a
                publisher rather than globally, so where several publishers in this dataset use the same one,
                pair it with `market` or `source` - an ambiguous slug returns `400 invalidSeries` naming the
                alternatives rather than guessing which country you meant.
            source: Restrict the response to one publisher. Case-insensitive. Feeding this endpoint:
                `california_dgstats_state`. Most useful as the disambiguator for a series slug more than one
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
                "market": market,
                "to_date": date_param(to_date),
                "series": series,
                "source": source,
                "page": page,
                "page_size": page_size,
            },
            metered=False,
        )

    def trade_flows(
        self,
        *,
        from_date: DateLike,
        market: str | None = None,
        to_date: DateLike | None = None,
        series: str | None = None,
        source: str | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """Export orders and trade flows.

        Taiwan's export orders as the Ministry of Economic Affairs publishes them: the orders Taiwanese
        companies booked in the month, in total and from the United States, Japan, China and Hong Kong, ASEAN
        and Europe, and for electronic products, information and communication products, optical instruments
        and basic metals. And, under the market ``NL``, what the Netherlands exports each month by destination
        country of chip-making machines (the customs code ASML's lithography systems ship under), servers and
        large power transformers, from Eurostat's Comext trade database.

        An order is booked before anything ships, and much of it is filled from factories in China and
        South-East Asia. That makes the series one to three months ahead of the revenue of the companies that
        assemble and supply for Apple, the server makers and the chip designers.

        ``GET /api/v11/enterprise/market/altdata/trade_flows/``. Not charged. Plans: enterprise.

        Args:
            from_date: Inclusive start of the returned date window. Required - a missing value returns 400
                invalidDateRange. Also anchors instrument resolution: the instrument that owned the ticker at
                this date is the one the whole response describes. Format: YYYY-MM-DD.
            market: Restrict the response to one market. Case-insensitive. This endpoint covers: `NL`, `TW`.
                Omit it to receive every market at once - the rows carry their own `market`, so one request is
                enough to chart all of them. An unrecognized value returns `400 invalidMarket` naming the
                accepted set.
            to_date: Inclusive end of the returned date window (defaults to today). Format: YYYY-MM-DD.
            series: Restrict the response to one measure within this dataset. Case-insensitive. Carried here:
                `export_orders_total`, `export_orders_total_twd`, `export_orders_by_destination`,
                `export_orders_by_product`, `chip_equipment_exports`, `server_exports`,
                `large_transformer_exports`. Omit it to receive every measure. A slug is unique within a
                publisher rather than globally, so where several publishers in this dataset use the same one,
                pair it with `market` or `source` - an ambiguous slug returns `400 invalidSeries` naming the
                alternatives rather than guessing which country you meant.
            source: Restrict the response to one publisher. Case-insensitive. Feeding this endpoint:
                `taiwan_export_orders`, `comext_equipment_exports`. Most useful as the disambiguator for a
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
            "trade_flows/",
            params={
                "from_date": date_param(from_date),
                "market": market,
                "to_date": date_param(to_date),
                "series": series,
                "source": source,
                "page": page,
                "page_size": page_size,
            },
            metered=False,
        )

    def treasury_cash(
        self,
        *,
        from_date: DateLike,
        market: str | None = None,
        to_date: DateLike | None = None,
        series: str | None = None,
        source: str | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """US Treasury daily cash and tax receipts.

        The US Daily Treasury Statement from the Bureau of the Fiscal Service: the Treasury General Account
        closing balance, the gross deposits and withdrawals behind it, and the income and employment taxes
        employers withheld and remitted each day, with a twenty-day total.

        Withheld taxes are the closest thing to a daily payroll print: what employers actually paid, three to
        four weeks before the month's jobs report. The TGA balance is the mechanical driver of bank reserves
        and of how many bills Treasury has to issue, which is why every money-market and liquidity argument
        tracks it.

        It is the highest-cadence macro series in the alt-data catalog, public domain, published at 16:00 New
        York on the next business day.

        ``GET /api/v11/enterprise/market/altdata/treasury_cash/``. Not charged. Plans: enterprise.

        Args:
            from_date: Inclusive start of the returned date window. Required - a missing value returns 400
                invalidDateRange. Also anchors instrument resolution: the instrument that owned the ticker at
                this date is the one the whole response describes. Format: YYYY-MM-DD.
            market: Restrict the response to one market. Case-insensitive. This endpoint covers: `US`. Omit it
                to receive every market at once - the rows carry their own `market`, so one request is enough
                to chart all of them. An unrecognized value returns `400 invalidMarket` naming the accepted
                set.
            to_date: Inclusive end of the returned date window (defaults to today). Format: YYYY-MM-DD.
            series: Restrict the response to one measure within this dataset. Case-insensitive. Carried here:
                `tga_closing_balance`, `withheld_taxes`, `withheld_taxes_20d`, `total_deposits`,
                `total_withdrawals`. Omit it to receive every measure. A slug is unique within a publisher
                rather than globally, so where several publishers in this dataset use the same one, pair it
                with `market` or `source` - an ambiguous slug returns `400 invalidSeries` naming the
                alternatives rather than guessing which country you meant.
            source: Restrict the response to one publisher. Case-insensitive. Feeding this endpoint:
                `fiscaldata_dts`. Most useful as the disambiguator for a series slug more than one publisher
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
            "treasury_cash/",
            params={
                "from_date": date_param(from_date),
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
        from_date: DateLike,
        market: str | None = None,
        to_date: DateLike | None = None,
        series: str | None = None,
        source: str | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """National vehicle sales and registered fleet.

        The national and state totals that manufacturer volumes are a share of: new-vehicle sales for the
        markets whose statistical office publishes a headline figure with no manufacturer breakdown, and the
        US registered fleet by state, by vehicle class and by fuel.

        A manufacturer's registrations rising 4% means one thing in a market up 10% and the opposite in a
        market down 6%. This endpoint is what turns a volume series into a share series. For the US it also
        answers the electric-vehicle question the per-make data cannot: how many battery-electric and plug-in
        hybrid vehicles are actually on the road in a state, and how fast first-time electric registrations
        are growing against all fuels.

        Statistics Canada splits its sales total by vehicle type, so an EV mix can be read off directly. The
        Federal Highway Administration's table MV-1 is the long view: every state's registered automobiles,
        trucks, buses and motorcycles, annually since 1900.

        ``GET /api/v11/enterprise/market/altdata/vehicle_registrations/``. Not charged. Plans: enterprise.

        Args:
            from_date: Inclusive start of the returned date window. Required - a missing value returns 400
                invalidDateRange. Also anchors instrument resolution: the instrument that owned the ticker at
                this date is the one the whole response describes. Format: YYYY-MM-DD.
            market: Restrict the response to one market. Case-insensitive. This endpoint covers: `CA`,
                `EUROPE`, `US`. Omit it to receive every market at once - the rows carry their own `market`,
                so one request is enough to chart all of them. An unrecognized value returns `400
                invalidMarket` naming the accepted set.
            to_date: Inclusive end of the returned date window (defaults to today). Format: YYYY-MM-DD.
            series: Restrict the response to one measure within this dataset. Case-insensitive. Carried here:
                `vehicle_sales_ca_total`, `vehicle_sales_ca_cars`, `vehicle_sales_ca_trucks`,
                `vehicle_sales_ca_zev`, `fleet_electric`, `fleet_plugin_hybrid`, `fleet_hybrid`,
                `fleet_all_fuels`, `fleet_plugin_all`, `fleet_electric_annual`, `fleet_plugin_hybrid_annual`,
                `fleet_hybrid_annual` (and 43 more - see the Alt Data catalog). Omit it to receive every
                measure. A slug is unique within a publisher rather than globally, so where several publishers
                in this dataset use the same one, pair it with `market` or `source` - an ambiguous slug
                returns `400 invalidSeries` naming the alternatives rather than guessing which country you
                meant.
            source: Restrict the response to one publisher. Case-insensitive. Feeding this endpoint:
                `statcan_vehicle_sales`, `us_state_fuel_registrations`, `fhwa_mv1_registrations`,
                `eu_registration_totals`, `us_state_ev_fleet`, `afdc_state_fuel_fleet`. Most useful as the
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
            "vehicle_registrations/",
            params={
                "from_date": date_param(from_date),
                "market": market,
                "to_date": date_param(to_date),
                "series": series,
                "source": source,
                "page": page,
                "page_size": page_size,
            },
            metered=False,
        )

    def visitor_arrivals(
        self,
        *,
        from_date: DateLike,
        market: str | None = None,
        to_date: DateLike | None = None,
        series: str | None = None,
        source: str | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """Visitor arrivals.

        Government counts of who crossed the border: Hong Kong's daily arrivals at every land, sea and air
        control point, from the Immigration Department, and Singapore's monthly visitor arrivals by place of
        residence, from the Singapore Tourism Board.

        Hong Kong's file is the fastest read on Chinese outbound travel any government publishes, yesterday's
        number on the site today: Mainland visitor arrivals for Hong Kong retail, jewelry and hotels, and
        arrivals through the two Macau gateways. Singapore's table front-runs Marina Bay Sands' and Resorts
        World Sentosa's visitation, the airline and the hotel trusts, split by the source markets that move
        it.

        Neither names a company, which is why this is a market-level dataset: it is the demand the listed
        operators report against.

        ``GET /api/v11/enterprise/market/altdata/visitor_arrivals/``. Not charged. Plans: enterprise.

        Args:
            from_date: Inclusive start of the returned date window. Required - a missing value returns 400
                invalidDateRange. Also anchors instrument resolution: the instrument that owned the ticker at
                this date is the one the whole response describes. Format: YYYY-MM-DD.
            market: Restrict the response to one market. Case-insensitive. This endpoint covers: `HK`, `SG`.
                Omit it to receive every market at once - the rows carry their own `market`, so one request is
                enough to chart all of them. An unrecognized value returns `400 invalidMarket` naming the
                accepted set.
            to_date: Inclusive end of the returned date window (defaults to today). Format: YYYY-MM-DD.
            series: Restrict the response to one measure within this dataset. Case-insensitive. Carried here:
                `mainland_visitor_arrivals`, `macau_gateway_arrivals`, `total_arrivals`,
                `visitor_arrivals_total`, `visitor_arrivals_china`, `visitor_arrivals_indonesia`,
                `visitor_arrivals_india`, `visitor_arrivals_malaysia`, `visitor_arrivals_australia`. Omit it
                to receive every measure. A slug is unique within a publisher rather than globally, so where
                several publishers in this dataset use the same one, pair it with `market` or `source` - an
                ambiguous slug returns `400 invalidSeries` naming the alternatives rather than guessing which
                country you meant.
            source: Restrict the response to one publisher. Case-insensitive. Feeding this endpoint:
                `hk_immd_arrivals`, `singstat_arrivals`. Most useful as the disambiguator for a series slug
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
            "visitor_arrivals/",
            params={
                "from_date": date_param(from_date),
                "market": market,
                "to_date": date_param(to_date),
                "series": series,
                "source": source,
                "page": page,
                "page_size": page_size,
            },
            metered=False,
        )


class MarketEvents(Resource):
    """``/api/v11/enterprise/market/events/``."""

    def macro_events(
        self,
        *,
        from_date: DateLike,
        country: str | None = None,
        to_date: DateLike | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """Macro Events.

        The macroeconomic calendar: scheduled and released economic indicators - GDP, inflation, employment,
        central-bank decisions and more - with the actual print, the consensus expectation, the surprise
        versus that expectation and the previous value.

        Each row describes a country's release, not a company, so a request needs no instrument: narrow it
        with country, or omit country for every country covered.

        ``GET /api/v11/enterprise/market/events/macro_events/``. Not charged. Plans: enterprise.

        Args:
            from_date: Inclusive start of the returned date window. Format: YYYY-MM-DD.
            country: Limit the result to one country, as an ISO 3166-1 alpha-2 code (case-insensitive). Omit
                it for every country covered. A code that is not covered returns 400 invalidCountry, whose
                message lists the codes that are valid.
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
            An ``OrtexResponse`` whose rows carry ``actualValue``, ``category``, ``countryIso2``, ``date``,
            ``datetime``, ``expectation``, ``previous``, ``surprise``, ``title``.
        """
        return self._call(
            "GET",
            "macro_events/",
            params={
                "from_date": date_param(from_date),
                "country": country,
                "to_date": date_param(to_date),
                "page": page,
                "page_size": page_size,
            },
            metered=False,
        )
