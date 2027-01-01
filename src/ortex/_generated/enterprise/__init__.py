"""Generated from the vendored v11 specs by tools/generate.py. Do not edit; regenerate instead."""

from __future__ import annotations

from typing import TYPE_CHECKING

from ortex._generated.enterprise.bulk import Bulk
from ortex._generated.enterprise.logos import Logos
from ortex._generated.enterprise.market import Market
from ortex._generated.enterprise.reference import Reference
from ortex._generated.enterprise.stock import StockSelector

if TYPE_CHECKING:
    from ortex._core.client import Ortex


class Enterprise:
    """``client.enterprise``: the enterprise tree. Most stock timeseries endpoints need both dates."""

    def __init__(self, client: Ortex) -> None:
        self.bulk = Bulk(client)
        self.logos = Logos(client)
        self.market = Market(client)
        self.reference = Reference(client)
        self.stock = StockSelector(client, enterprise=True)

    def __repr__(self) -> str:
        return "<Enterprise client.enterprise>"


__all__ = [
    "Bulk",
    "Enterprise",
    "Logos",
    "Market",
    "Reference",
    "StockSelector",
]
