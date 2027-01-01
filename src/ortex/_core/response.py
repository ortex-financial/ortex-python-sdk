"""The v11 success envelope as frozen dataclasses, and ``OrtexResponse`` over it.

Rows are returned exactly as the API sends them, camelCase keys included, so a user can
cross-reference the endpoint documentation. The envelope blocks around the rows are typed and
snake_case. Pages are walked through the same client, throttled and retried like any request.
"""

from __future__ import annotations

import logging
import sys
import warnings
from collections.abc import Iterator, Mapping
from dataclasses import dataclass, field
from datetime import UTC, date, datetime
from typing import TYPE_CHECKING, Any

from ortex._core.errors import IgnoredParameterError, IgnoredParameterWarning, OrtexError

if TYPE_CHECKING:
    import pandas as pd

    from ortex._core.client import Ortex

logger = logging.getLogger("ortex")

JsonDict = dict[str, Any]


@dataclass(frozen=True, slots=True)
class Credits:
    """Credit cost of the request and the balance after it. Both ``None`` on the TEST key."""

    used: float | None
    remaining: float | None


@dataclass(frozen=True, slots=True)
class Pagination:
    """Page links and row counts. The links are absolute URLs, or ``None`` at either end."""

    next: str | None
    previous: str | None
    rows_this_page: int | None
    total_rows: int | None

    @property
    def has_next(self) -> bool:
        """Whether a next page exists."""
        return self.next is not None


@dataclass(frozen=True, slots=True)
class Availability:
    """The full date range this instrument has data for. Sent only on an empty result."""

    from_date: date | None
    to_date: date | None


@dataclass(frozen=True, slots=True)
class Restriction:
    """The window actually served when the key's allowed range cut the one requested."""

    from_date: date | None
    to_date: date | None
    message: str | None


@dataclass(frozen=True, slots=True)
class Meta:
    """Cross-cutting response metadata. Blocks that do not apply are ``None``."""

    response_generated_at: datetime | None
    credits: Credits | None
    empty_reason: str | None
    availability: Availability | None
    restriction: Restriction | None
    test_key_note: str | None
    raw: Mapping[str, Any] = field(repr=False, compare=False)


@dataclass(frozen=True, slots=True)
class IgnoredParameter:
    """A query parameter the endpoint does not accept. It was not applied."""

    parameter: str
    reason: str
    note: str | None


@dataclass(frozen=True, slots=True)
class Instrument:
    """The listing the request resolved to, as at the anchor date.

    The first ten fields are on every stock response. The rest are the extended enterprise
    block and are ``None`` on retail responses. ``raw`` is the block as received.
    """

    exchange_symbol: str | None
    ticker: str | None
    company_name: str | None
    ortex_cid: int | None
    ortex_sid: int | None
    ortex_tid: int | None
    isin: str | None
    figi: str | None
    mic: str | None
    operating_mic: str | None
    exchange_country: str | None = None
    main_tid: bool | None = None
    share_class_figi: str | None = None
    tid_currency: str | None = None
    changes: tuple[Mapping[str, Any], ...] = field(default=(), hash=False)
    raw: Mapping[str, Any] = field(default_factory=dict, repr=False, compare=False)


@dataclass(frozen=True, slots=True)
class FundInstrument:
    """The exchange-traded product the request resolved to, from the fund master."""

    exchange_symbol: str | None
    ticker: str | None
    exchange: str | None
    mic: str | None
    isin: str | None
    fund_name: str | None
    provider: str | None
    product_type: str | None
    country: str | None
    ortex_fund_id: int | None
    fund_currency: str | None
    listing_currency: str | None
    raw: Mapping[str, Any] = field(default_factory=dict, repr=False, compare=False)


class OrtexResponse:
    """One page of a v11 response, with the envelope typed and the rows as received.

    Attributes:
        raw: The whole envelope as decoded.
        data: The ``data`` block as received: a list of rows, or a dict on single-object
            endpoints such as whoami.
        request: The parameters the server understood, under the names they were sent.
        resolved: What the server actually used, including defaults; ``defaultedFields`` names
            the parameters it chose.
        scope: What a bulk or regional endpoint queried: the selection and the snapshot date.
            ``None`` elsewhere.
        instrument: The listing or fund the request resolved to, or ``None`` off the stock trees.
        ignored: Parameters the server did not apply. Non-empty means the request did not mean
            what the result answers; see ``strict`` on the client.
        pagination: Page links and counts.
        meta: Credits, empty reason, availability, restriction and generation time.
        request_id: The ``Ortex-Request-Id`` header, which identifies the request to ORTEX
            support; ``None`` when the response carried none. Each page has its own.
    """

    def __init__(
        self,
        raw: Mapping[str, Any],
        *,
        client: Ortex,
        metered: bool = True,
        strict: bool = False,
        request_id: str | None = None,
    ) -> None:
        self.raw = raw
        self.request_id = request_id
        self._client = client
        self._metered = metered
        self.data: Any = raw.get("data")
        self.request: Mapping[str, Any] = _mapping(raw.get("request"))
        self.resolved: Mapping[str, Any] = _mapping(raw.get("resolved"))
        self.scope: Mapping[str, Any] | None = raw.get("scope") if isinstance(raw.get("scope"), Mapping) else None
        self.instrument = parse_instrument(raw.get("instrument"))
        self.ignored = parse_ignored(raw.get("ignored"))
        self.pagination = parse_pagination(raw.get("pagination"))
        self.meta = parse_meta(raw.get("meta"))
        self._df: pd.DataFrame | None = None
        self._rows: list[JsonDict] | None = None
        self._report(strict)

    def __repr__(self) -> str:
        return (
            f"OrtexResponse(rows={len(self)}, total_rows={self.pagination.total_rows}, "
            f"has_next={self.pagination.has_next})"
        )

    def __len__(self) -> int:
        return len(self.rows)

    @property
    def rows(self) -> list[JsonDict]:
        """The rows of this page as dicts: those of ``data``, or one row for a single-object response.

        Built on first access and kept, so repeated access costs nothing.
        """
        if self._rows is None:
            if isinstance(self.data, list):
                self._rows = [row for row in self.data if isinstance(row, dict)]
            elif isinstance(self.data, dict):
                self._rows = [self.data]
            else:
                self._rows = []
        return self._rows

    @property
    def credits(self) -> Credits | None:
        """Credits used and remaining, or ``None`` when the response carries no credits block."""
        return self.meta.credits

    @property
    def df(self) -> pd.DataFrame:
        """This page as a DataFrame, built on first access and kept."""
        if self._df is None:
            import pandas as pd

            self._df = pd.DataFrame(self.rows)
        return self._df

    def pages(self) -> Iterator[OrtexResponse]:
        """This page, then every following page, fetched through the client as needed.

        Raises:
            OrtexError: The server returned a next link that was already walked, or one outside
                the client's ``base_url``. The TEST key does the first on any multi-page result,
                since it always serves the first page.
        """
        page = self
        seen: set[str] = set()
        yield page
        while page.pagination.next is not None:
            url = page.pagination.next
            if url in seen:
                note = f" ({page.meta.test_key_note})" if page.meta.test_key_note else ""
                raise OrtexError(f"pagination loop: {url} was already fetched{note}", body=url)
            seen.add(url)
            try:
                page = self._client.fetch("GET", url, metered=self._metered)
            except ValueError as exc:
                raise OrtexError(f"the server sent a next link the client will not follow: {exc}", body=url) from exc
            yield page

    def iter_rows(self) -> Iterator[JsonDict]:
        """Every row across every page, fetched as the iteration reaches them."""
        for page in self.pages():
            yield from page.rows

    def all(self) -> pd.DataFrame:
        """Every row across every page as one DataFrame.

        Column types are inferred over the whole result, so they do not depend on where the page
        boundaries fell. Each call walks the pages again; keep the frame if you need it twice.
        """
        import pandas as pd

        frames = [page.df for page in self.pages()]
        if len(frames) == 1:
            return frames[0]
        combined = pd.concat([frame for frame in frames if not frame.empty] or frames[:1], ignore_index=True)
        return combined.infer_objects()

    def _report(self, strict: bool) -> None:
        if self.ignored:
            summary = "; ".join(
                f"{item.parameter} ({item.reason}{': ' + item.note if item.note else ''})" for item in self.ignored
            )
            message = (
                f"the server ignored {len(self.ignored)} parameter(s), so the result does not reflect them: {summary}"
            )
            if strict:
                raise IgnoredParameterError(message, ignored=self.ignored)
            warnings.warn(IgnoredParameterWarning(message), stacklevel=_stacklevel_outside_package())
        if not self.rows:
            availability = self.meta.availability
            logger.info(
                "empty result: %s; available %s to %s",
                self.meta.empty_reason or "no reason given",
                availability.from_date if availability else None,
                availability.to_date if availability else None,
            )


def _stacklevel_outside_package() -> int:
    """The ``stacklevel`` that attributes a warning to the first caller outside this package.

    Counted for the function that calls this one and then ``warnings.warn``. A response is built
    several frames below the user's line, and by a different number of them for a generated
    method, a direct ``fetch`` and a page walk, so the level is found rather than fixed. Python
    keeps one warning per source line by default, which is only right when that line is the
    user's.
    """
    package = __name__.partition(".")[0]
    frame = sys._getframe(1)
    level = 1
    while frame.f_back is not None and frame.f_globals.get("__name__", "").partition(".")[0] == package:
        frame = frame.f_back
        level += 1
    return level


def parse_instrument(value: object) -> Instrument | FundInstrument | None:
    """The instrument block as a dataclass, telling a fund from a listing by ``ortexFundId``."""
    if not isinstance(value, Mapping):
        return None
    if "ortexFundId" in value:
        return FundInstrument(
            exchange_symbol=_string(value.get("exchange_symbol")),
            ticker=_string(value.get("ticker")),
            exchange=_string(value.get("exchange")),
            mic=_string(value.get("mic")),
            isin=_string(value.get("isin")),
            fund_name=_string(value.get("fundName")),
            provider=_string(value.get("provider")),
            product_type=_string(value.get("productType")),
            country=_string(value.get("country")),
            ortex_fund_id=_int(value.get("ortexFundId")),
            fund_currency=_string(value.get("fundCurrency")),
            listing_currency=_string(value.get("listingCurrency")),
            raw=value,
        )
    changes = value.get("changes")
    return Instrument(
        exchange_symbol=_string(value.get("exchange_symbol")),
        ticker=_string(value.get("ticker")),
        company_name=_string(value.get("companyName")),
        ortex_cid=_int(value.get("ortexCid")),
        ortex_sid=_int(value.get("ortexSid")),
        ortex_tid=_int(value.get("ortexTid")),
        isin=_string(value.get("isin")),
        figi=_string(value.get("figi")),
        mic=_string(value.get("mic")),
        operating_mic=_string(value.get("operatingMic")),
        exchange_country=_string(value.get("exchangeCountry")),
        main_tid=value.get("mainTid") if isinstance(value.get("mainTid"), bool) else None,
        share_class_figi=_string(value.get("shareClassFigi")),
        tid_currency=_string(value.get("tidCurrency")),
        changes=tuple(item for item in changes if isinstance(item, Mapping)) if isinstance(changes, list) else (),
        raw=value,
    )


def parse_ignored(value: object) -> tuple[IgnoredParameter, ...]:
    """The ``ignored`` block as dataclasses; entries without a parameter name are dropped."""
    if not isinstance(value, list):
        return ()
    items = []
    for entry in value:
        if not isinstance(entry, Mapping):
            continue
        parameter = _string(entry.get("parameter"))
        if parameter is None:
            continue
        items.append(
            IgnoredParameter(
                parameter=parameter,
                reason=_string(entry.get("reason")) or "unknown",
                note=_string(entry.get("note")),
            )
        )
    return tuple(items)


def parse_pagination(value: object) -> Pagination:
    """The ``pagination`` block; every field ``None`` when the block is absent."""
    block = _mapping(value)
    return Pagination(
        next=_string(block.get("next")),
        previous=_string(block.get("previous")),
        rows_this_page=_int(block.get("rowsThisPage")),
        total_rows=_int(block.get("totalRows")),
    )


def parse_meta(value: object) -> Meta:
    """The ``meta`` block; every optional part ``None`` when absent."""
    block = _mapping(value)
    credits = block.get("credits")
    availability = block.get("availability")
    restriction = block.get("restriction")
    return Meta(
        response_generated_at=_datetime(block.get("responseGeneratedAt")),
        credits=Credits(used=_number(credits.get("used")), remaining=_number(credits.get("remaining")))
        if isinstance(credits, Mapping)
        else None,
        empty_reason=_string(block.get("emptyReason")),
        availability=Availability(
            from_date=_date(availability.get("from_date")), to_date=_date(availability.get("to_date"))
        )
        if isinstance(availability, Mapping)
        else None,
        restriction=Restriction(
            from_date=_date(restriction.get("fromDate")),
            to_date=_date(restriction.get("toDate")),
            message=_string(restriction.get("message")),
        )
        if isinstance(restriction, Mapping)
        else None,
        test_key_note=_string(block.get("testKeyNote")),
        raw=block,
    )


def _mapping(value: object) -> Mapping[str, Any]:
    return value if isinstance(value, Mapping) else {}


def _string(value: object) -> str | None:
    return value if isinstance(value, str) and value else None


def _int(value: object) -> int | None:
    return value if isinstance(value, int) and not isinstance(value, bool) else None


def _number(value: object) -> float | None:
    if isinstance(value, bool) or not isinstance(value, int | float):
        return None
    return float(value)


def _date(value: object) -> date | None:
    if not isinstance(value, str):
        return None
    try:
        return date.fromisoformat(value)
    except ValueError:
        return None


def _datetime(value: object) -> datetime | None:
    if not isinstance(value, str):
        return None
    try:
        parsed = datetime.fromisoformat(value)
    except ValueError:
        return None
    return parsed if parsed.tzinfo is not None else parsed.replace(tzinfo=UTC)
