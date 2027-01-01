"""Generated from the vendored v11 specs by tools/generate.py. Do not edit; regenerate instead."""

from __future__ import annotations

from collections.abc import Sequence
from typing import TYPE_CHECKING, Any

from ortex._core.params import DateLike, date_param
from ortex._core.resource import Resource

if TYPE_CHECKING:
    from ortex._core.client import Ortex
    from ortex._core.response import OrtexResponse


class Universes(Resource):
    """``/api/v11/universes/``."""

    def __init__(self, client: Ortex) -> None:
        super().__init__(client, "universes/")

    def __call__(self, universe_name: str) -> Universe:
        """The ``/api/v11/universes/{universe_name}/`` endpoints for one ``universe_name``."""
        return Universe(self._client, self._child("universe_name", universe_name))

    def create(
        self,
        *,
        name: str,
    ) -> OrtexResponse:
        """Create a universe.

        Create a new, empty universe. Names are unique per user (case-insensitive), may not contain spaces,
        and are limited to 60 characters. Add constituents in a separate call.

        Universe maintenance requires a Quant, Developer or Professional API plan. Trader, Custom and
        Enterprise keys, and the ``TEST`` trial key, are rejected with ``403 insufficientSubscription``. Quant
        keys may hold up to 250 constituents per universe; Developer and Professional keys are unlimited.
        Every call costs a flat 0.1 credits.

        ``POST /api/v11/universes/``. Charged. Plans: quant, developer.

        Args:
            name: Universe name - unique per user (case-insensitive), no spaces, max 60 characters.

        Returns:
            An ``OrtexResponse`` whose ``data`` is one object with ``constituentCount``, ``createdAt``,
            ``name``, ``updatedAt``.
        """
        return self._call(
            "POST",
            "",
            json={
                "name": name,
            },
        )

    def list(
        self,
        *,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """List your universes.

        List every universe you own. A universe is a named set of trading items you maintain yourself and then
        reference from the ORTEX bulk data endpoints.

        Universe maintenance requires a Quant, Developer or Professional API plan. Trader, Custom and
        Enterprise keys, and the ``TEST`` trial key, are rejected with ``403 insufficientSubscription``. Quant
        keys may hold up to 250 constituents per universe; Developer and Professional keys are unlimited.
        Every call costs a flat 0.1 credits.

        ``GET /api/v11/universes/``. Charged per page. Plans: quant, developer.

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
            An ``OrtexResponse`` whose rows carry ``constituentCount``, ``createdAt``, ``name``,
            ``updatedAt``.
        """
        return self._call(
            "GET",
            "",
            params={
                "page": page,
                "page_size": page_size,
            },
        )


class Universe(Resource):
    """``/api/v11/universes/{universe_name}/``."""

    @property
    def constituents(self) -> UniverseConstituents:
        """The ``constituents`` endpoints.

        ``/api/v11/universes/{universe_name}/constituents/``.
        """
        return UniverseConstituents(self._client, self._path + "constituents/")

    def delete(self) -> OrtexResponse:
        """Delete a universe.

        Permanently delete a universe you own and all of its constituents. Returns the name of the deleted
        universe.

        Universe maintenance requires a Quant, Developer or Professional API plan. Trader, Custom and
        Enterprise keys, and the ``TEST`` trial key, are rejected with ``403 insufficientSubscription``. Quant
        keys may hold up to 250 constituents per universe; Developer and Professional keys are unlimited.
        Every call costs a flat 0.1 credits.

        ``DELETE /api/v11/universes/{universe_name}/``. Charged. Plans: quant, developer.

        Returns:
            An ``OrtexResponse`` whose ``data`` is one object with ``deleted``, ``name``.
        """
        return self._call("DELETE", "")

    def rename(
        self,
        *,
        name: str | None = None,
    ) -> OrtexResponse:
        """Rename a universe.

        Rename a universe you own. The new name must be unique for you (case-insensitive), must not contain
        spaces, and is limited to 60 characters.

        Universe maintenance requires a Quant, Developer or Professional API plan. Trader, Custom and
        Enterprise keys, and the ``TEST`` trial key, are rejected with ``403 insufficientSubscription``. Quant
        keys may hold up to 250 constituents per universe; Developer and Professional keys are unlimited.
        Every call costs a flat 0.1 credits.

        ``PATCH /api/v11/universes/{universe_name}/``. Charged. Plans: quant, developer.

        Args:
            name: Universe name - unique per user (case-insensitive), no spaces, max 60 characters.

        Returns:
            An ``OrtexResponse`` whose ``data`` is one object with ``constituentCount``, ``createdAt``,
            ``name``, ``updatedAt``.
        """
        return self._call(
            "PATCH",
            "",
            json={
                "name": name,
            },
        )

    def retrieve(self) -> OrtexResponse:
        """Retrieve a universe.

        Retrieve a single universe you own, including its current constituent count.

        Universe maintenance requires a Quant, Developer or Professional API plan. Trader, Custom and
        Enterprise keys, and the ``TEST`` trial key, are rejected with ``403 insufficientSubscription``. Quant
        keys may hold up to 250 constituents per universe; Developer and Professional keys are unlimited.
        Every call costs a flat 0.1 credits.

        ``GET /api/v11/universes/{universe_name}/``. Charged. Plans: quant, developer.

        Returns:
            An ``OrtexResponse`` whose ``data`` is one object with ``constituentCount``, ``createdAt``,
            ``name``, ``updatedAt``.
        """
        return self._call("GET", "")


class UniverseConstituents(Resource):
    """``/api/v11/universes/{universe_name}/constituents/``."""

    def add(
        self,
        *,
        constituents: Sequence[dict[str, Any]],
        as_of: DateLike | None = None,
    ) -> OrtexResponse:
        """Add constituents.

        Add one or more constituents to a universe you own. Identify each by ``ortex_tid`` (ORTEX tradeable
        item id) or by ``exchange_symbol`` + ``ticker`` - supply one shape or the other, not both
        (``exchange`` is still accepted as a deprecated alias of ``exchange_symbol``). The call is idempotent:
        constituents already present are reported under ``alreadyPresent``, and identifiers that cannot be
        resolved are returned under ``notFound``, each with a ``reason``.

        ``exchange_symbol`` + ``ticker`` resolves to the listing trading under that ticker today. To add a
        delisted name, or the original company behind a ticker that has since been reused, give the item an
        ``as_of`` date (YYYY-MM-DD) on which the ticker identified the listing you mean, or identify it by
        ``ortex_tid``. A top-level ``as_of`` applies to every ``exchange_symbol`` + ``ticker`` item without
        its own. An undated ticker that only matches a past listing comes back in ``notFound`` with reason
        ``historicalListingOnly``. Check ``active`` on each added constituent to see whether the listing still
        trades.

        On a Quant key, an add that would push the universe over 250 constituents is rejected with 409
        ``universeSizeExceeded`` and no constituents are added. The same limit applies when a universe is
        read: a Quant key cannot query a universe of more than 250 constituents with the bulk endpoints (for
        example one built on a higher plan). Developer and Professional keys are unlimited.

        Universe maintenance requires a Quant, Developer or Professional API plan. Trader, Custom and
        Enterprise keys, and the ``TEST`` trial key, are rejected with ``403 insufficientSubscription``. Quant
        keys may hold up to 250 constituents per universe; Developer and Professional keys are unlimited.
        Every call costs a flat 0.1 credits.

        ``POST /api/v11/universes/{universe_name}/constituents/``. Charged. Plans: quant, developer.

        Args:
            constituents: A non-empty list of constituent identifiers.
            as_of: Default as_of (YYYY-MM-DD) for every exchange_symbol + ticker item that does not carry its
                own.

        Returns:
            An ``OrtexResponse`` whose ``data`` is one object with ``added``, ``alreadyPresent``,
            ``notFound``.
        """
        return self._call(
            "POST",
            "",
            json={
                "constituents": list(constituents),
                "as_of": date_param(as_of),
            },
        )

    def list(
        self,
        *,
        page: int | None = None,
        page_size: int | None = None,
    ) -> OrtexResponse:
        """List universe constituents.

        List the constituents (trading items) currently in a universe you own.

        Universe maintenance requires a Quant, Developer or Professional API plan. Trader, Custom and
        Enterprise keys, and the ``TEST`` trial key, are rejected with ``403 insufficientSubscription``. Quant
        keys may hold up to 250 constituents per universe; Developer and Professional keys are unlimited.
        Every call costs a flat 0.1 credits.

        ``GET /api/v11/universes/{universe_name}/constituents/``. Charged per page. Plans: quant, developer.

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
            An ``OrtexResponse`` whose rows carry ``active``, ``companyName``, ``exchange``, ``isin``,
            ``ortexCid``, ``ortexSid``, ``ortexTid``, ``ticker``.
        """
        return self._call(
            "GET",
            "",
            params={
                "page": page,
                "page_size": page_size,
            },
        )

    def remove(
        self,
        *,
        constituents: Sequence[dict[str, Any]],
        as_of: DateLike | None = None,
    ) -> OrtexResponse:
        """Remove constituents.

        Remove one or more constituents from a universe you own. Identify each by ``ortex_tid`` or
        ``exchange_symbol`` + ``ticker``, not both; as on add, an ``as_of`` date resolves a delisted or reused
        ticker. Identifiers that are not in the universe (or cannot be resolved) are returned under
        ``notFound``.

        Universe maintenance requires a Quant, Developer or Professional API plan. Trader, Custom and
        Enterprise keys, and the ``TEST`` trial key, are rejected with ``403 insufficientSubscription``. Quant
        keys may hold up to 250 constituents per universe; Developer and Professional keys are unlimited.
        Every call costs a flat 0.1 credits.

        ``POST /api/v11/universes/{universe_name}/constituents/remove/``. Charged. Plans: quant, developer.

        Args:
            constituents: A non-empty list of constituent identifiers.
            as_of: Default as_of (YYYY-MM-DD) for every exchange_symbol + ticker item that does not carry its
                own.

        Returns:
            An ``OrtexResponse`` whose ``data`` is one object with ``notFound``, ``removed``.
        """
        return self._call(
            "POST",
            "remove/",
            json={
                "constituents": list(constituents),
                "as_of": date_param(as_of),
            },
        )
