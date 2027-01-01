"""Generated from the vendored v11 specs by tools/generate.py. Do not edit; regenerate instead."""

from __future__ import annotations

from typing import TYPE_CHECKING

from ortex._core.resource import Resource

if TYPE_CHECKING:
    from ortex._core.client import Ortex
    from ortex._core.response import OrtexResponse


class Reference(Resource):
    """``/api/v11/reference/``."""

    def __init__(self, client: Ortex) -> None:
        super().__init__(client, "reference/")

    @property
    def altdata(self) -> ReferenceAltdata:
        """The ``altdata`` endpoints.

        ``/api/v11/reference/altdata/``.
        """
        return ReferenceAltdata(self._client, self._path + "altdata/")

    @property
    def dividends(self) -> ReferenceDividends:
        """The ``dividends`` endpoints.

        ``/api/v11/reference/dividends/``.
        """
        return ReferenceDividends(self._client, self._path + "dividends/")

    @property
    def exchanges(self) -> ReferenceExchanges:
        """The ``exchanges`` endpoints.

        ``/api/v11/reference/exchanges/``.
        """
        return ReferenceExchanges(self._client, self._path + "exchanges/")

    @property
    def indices(self) -> ReferenceIndices:
        """The ``indices`` endpoints.

        ``/api/v11/reference/indices/``.
        """
        return ReferenceIndices(self._client, self._path + "indices/")

    @property
    def insiders(self) -> ReferenceInsiders:
        """The ``insiders`` endpoints.

        ``/api/v11/reference/insiders/``.
        """
        return ReferenceInsiders(self._client, self._path + "insiders/")

    @property
    def themes(self) -> ReferenceThemes:
        """The ``themes`` endpoints.

        ``/api/v11/reference/themes/``.
        """
        return ReferenceThemes(self._client, self._path + "themes/")


class ReferenceAltdata(Resource):
    """``/api/v11/reference/altdata/``."""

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

        ``GET /api/v11/reference/altdata/catalog/``. Charged per page. Plans: trader, quant, developer.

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
        )


class ReferenceDividends(Resource):
    """``/api/v11/reference/dividends/``."""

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

        ``GET /api/v11/reference/dividends/index_points/``. Charged per page. Plans: trader, quant, developer.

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

        ``GET /api/v11/reference/dividends/scorecard/``. Charged per page. Plans: trader, quant, developer.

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
        )


class ReferenceExchanges(Resource):
    """``/api/v11/reference/exchanges/``."""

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

        ``GET /api/v11/reference/exchanges/list/``. Charged per page. Plans: trader, quant, developer.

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
        )


class ReferenceIndices(Resource):
    """``/api/v11/reference/indices/``."""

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

        ``GET /api/v11/reference/indices/list/``. Charged per page. Plans: trader, quant, developer.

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
        )


class ReferenceInsiders(Resource):
    """``/api/v11/reference/insiders/``."""

    def coverage(
        self,
        *,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """Insider Coverage.

        What each official insider source publishes and how much of it ORTEX holds - the profile to read
        before comparing two markets, because they do not report the same things.

        One row per source. The shares are measured on the last twelve months of rows, so they describe the
        market as it is now rather than the whole archive.

        The 2iQ history appears as one source per market (2iq_<country>, publisher 2iQ, provenance licensed,
        served raw because ORTEX owns it). Its cadence says the feed has ended and its last date is where that
        market's 2iQ coverage stops; for a market with no venue row, that is where ORTEX's coverage of it
        stops.

        ``GET /api/v11/reference/insiders/coverage/``. Charged per page. Plans: trader, quant, developer.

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
        )


class ReferenceThemes(Resource):
    """``/api/v11/reference/themes/``."""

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

        ``GET /api/v11/reference/themes/catalog/``. Charged per page. Plans: trader, quant, developer.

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
        )
