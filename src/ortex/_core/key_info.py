"""What ``/whoami/`` says about the key: its plan, rate limit and credits.

The client fetches this once, under a lock, before the first request that needs it, and
configures the throttler from ``rate_limit``. It also lowers ``page_size`` to ``max_page_size`` and
reads ``credits_remaining`` to decide whether metered requests may resume.
"""

from __future__ import annotations

import logging
import re
from collections.abc import Mapping
from dataclasses import dataclass
from datetime import UTC, datetime
from typing import Any, Literal

logger = logging.getLogger("ortex")

Per = Literal["second", "minute", "hour", "day"]

PER_SECONDS: dict[str, int] = {"second": 1, "minute": 60, "hour": 3600, "day": 86400}

_UNIT_ALIASES: dict[str, Per] = {
    "s": "second",
    "sec": "second",
    "secs": "second",
    "second": "second",
    "seconds": "second",
    "m": "minute",
    "min": "minute",
    "mins": "minute",
    "minute": "minute",
    "minutes": "minute",
    "h": "hour",
    "hr": "hour",
    "hrs": "hour",
    "hour": "hour",
    "hours": "hour",
    "d": "day",
    "day": "day",
    "days": "day",
}

_RATE_STRING = re.compile(r"^\s*(\d{1,9})\s*/\s*([A-Za-z]+)\s*$")


@dataclass(frozen=True, slots=True)
class RateLimit:
    """How many requests the key may send per unit of time.

    Attributes:
        requests: The count per unit.
        per: The unit: ``second``, ``minute``, ``hour`` or ``day``.
    """

    requests: int
    per: Per

    @property
    def window(self) -> float:
        """The unit in seconds."""
        return float(PER_SECONDS[self.per])

    @property
    def per_second(self) -> float:
        """The rate as requests per second, for comparison across units."""
        return self.requests / self.window

    def __str__(self) -> str:
        return f"{self.requests}/{self.per}"


FALLBACK_RATE_LIMIT = RateLimit(requests=1, per="second")
"""The conservative rate used before whoami answers and when its rate limit cannot be parsed."""


@dataclass(frozen=True, slots=True)
class KeyInfo:
    """The ``/whoami/`` answer for a key.

    Attributes:
        tier: The API plan the key's limits come from, ``"test"`` for the TEST key, or ``None``.
        rate_limit: The rate the key is throttled at.
        credits_remaining: Credits left this cycle, or ``None`` on plans that are not charged.
        expires_at: When the key stops working, or ``None`` when it does not expire.
        enterprise: Whether the key may call the enterprise endpoints.
        region_restriction: Regions or ISO 3166-1 alpha-2 countries the key is limited to, or
            ``None`` when unrestricted.
        max_page_size: The largest ``page_size`` the key may ask for, or ``None`` when whoami
            did not report one.
    """

    tier: str | None
    rate_limit: RateLimit
    credits_remaining: float | None
    expires_at: datetime | None
    enterprise: bool
    region_restriction: tuple[str, ...] | None
    max_page_size: int | None

    @classmethod
    def from_payload(cls, data: Mapping[str, Any]) -> KeyInfo:
        """Build from the ``data`` block of the whoami envelope, tolerating missing or odd fields."""
        rate_limit = parse_rate_limit(data.get("rateLimit"))
        if rate_limit is None:
            logger.warning(
                "whoami reported an unparseable rateLimit %r; throttling at %s until refresh_key_info()",
                data.get("rateLimit"),
                FALLBACK_RATE_LIMIT,
            )
            rate_limit = FALLBACK_RATE_LIMIT
        regions = data.get("regionRestriction")
        return cls(
            tier=_string(data.get("tier")),
            rate_limit=rate_limit,
            credits_remaining=_number(data.get("creditsRemaining")),
            expires_at=_datetime(data.get("expiresAt")),
            enterprise=data.get("enterprise") is True,
            region_restriction=tuple(r for r in regions if isinstance(r, str)) if isinstance(regions, list) else None,
            max_page_size=_positive_int(data.get("maxPageSize")),
        )


def parse_rate_limit(value: object) -> RateLimit | None:
    """Parse the structured ``{"requests": N, "per": "second"}`` form or the ``"N/sec"`` string.

    Returns ``None`` for anything else; the caller decides the fallback.
    """
    if isinstance(value, Mapping):
        requests = _positive_int(value.get("requests"))
        per = value.get("per")
        if requests is not None and isinstance(per, str) and per in PER_SECONDS:
            return RateLimit(requests=requests, per=per)  # type: ignore[arg-type]
        return None
    if isinstance(value, str):
        match = _RATE_STRING.match(value)
        if match is None:
            return None
        requests = int(match.group(1))
        unit = _UNIT_ALIASES.get(match.group(2).lower())
        if requests < 1 or unit is None:
            return None
        return RateLimit(requests=requests, per=unit)
    return None


def _positive_int(value: object) -> int | None:
    if isinstance(value, bool) or not isinstance(value, int) or value < 1:
        return None
    return value


def _number(value: object) -> float | None:
    if isinstance(value, bool) or not isinstance(value, int | float):
        return None
    return float(value)


def _string(value: object) -> str | None:
    return value if isinstance(value, str) and value else None


def _datetime(value: object) -> datetime | None:
    if not isinstance(value, str):
        return None
    try:
        parsed = datetime.fromisoformat(value)
    except ValueError:
        logger.warning("whoami reported an unparseable expiresAt %r", value)
        return None
    return parsed if parsed.tzinfo is not None else parsed.replace(tzinfo=UTC)
