"""The base of every generated resource group: a client and the path prefix the group lives under."""

from __future__ import annotations

from typing import TYPE_CHECKING, Any
from urllib.parse import quote

from ortex._core.params import page_number, path_segment

if TYPE_CHECKING:
    from ortex._core.client import Ortex
    from ortex._core.response import OrtexResponse


class Resource:
    """A node of the resource tree: ``client.bulk.short`` or ``client.universes("growth")``.

    Instances are cheap and hold no network state. Every generated method on a node calls
    ``_call`` with the endpoint's last path segment and the parameters it accepts.
    """

    __slots__ = ("_client", "_path")

    def __init__(self, client: Ortex, path: str) -> None:
        self._client = client
        self._path = path

    def __repr__(self) -> str:
        return f"<{type(self).__name__} {self._path}>"

    def _child(self, name: str, value: object) -> str:
        """The path of a child item named by a user-supplied segment."""
        return f"{self._path}{quote(path_segment(name, value), safe='')}/"

    def _call(
        self,
        method: str,
        segment: str,
        *,
        params: dict[str, Any] | None = None,
        json: dict[str, Any] | None = None,
        metered: bool = True,
    ) -> OrtexResponse:
        """Send one request for an endpoint under this node and return the response.

        ``None`` values are dropped from ``params`` and ``json`` so the API applies its own
        defaults. A ``page`` below 1, or a ``bool``, is refused here, before any request, for every
        paged method.
        """
        if params is not None:
            page_number(params.get("page"))
        body = {key: value for key, value in json.items() if value is not None} if json is not None else None
        return self._client.fetch(method, self._path + segment, params=params, json=body, metered=metered)
