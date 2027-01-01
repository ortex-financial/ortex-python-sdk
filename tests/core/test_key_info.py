from __future__ import annotations

import logging
from datetime import UTC, datetime

import pytest

from ortex import KeyInfo, RateLimit
from ortex._core import key_info
from tests.core.conftest import whoami_payload


def test_structured_rate_limit_and_every_field() -> None:
    info = KeyInfo.from_payload(whoami_payload()["data"])

    assert info == KeyInfo(
        tier="Quant",
        rate_limit=RateLimit(requests=5, per="second"),
        credits_remaining=1234.5,
        expires_at=datetime(2027, 1, 15, 12, tzinfo=UTC),
        enterprise=False,
        region_restriction=None,
        max_page_size=500,
    )


def test_optional_fields_tolerate_absence_and_odd_types() -> None:
    info = KeyInfo.from_payload(
        {
            "rateLimit": {"requests": 10, "per": "minute"},
            "tier": None,
            "creditsRemaining": None,
            "expiresAt": None,
            "enterprise": "yes",
            "regionRestriction": ["US", 7, "GB"],
            "maxPageSize": "500",
        }
    )

    assert info.tier is None
    assert info.credits_remaining is None
    assert info.expires_at is None
    assert info.enterprise is False
    assert info.region_restriction == ("US", "GB")
    assert info.max_page_size is None
    assert info.rate_limit.window == 60.0


def test_integer_credits_become_float_and_bools_are_not_numbers() -> None:
    assert KeyInfo.from_payload({"rateLimit": "1/sec", "creditsRemaining": 7}).credits_remaining == 7.0
    assert KeyInfo.from_payload({"rateLimit": "1/sec", "creditsRemaining": True}).credits_remaining is None


@pytest.mark.parametrize(
    ("value", "expected"),
    [
        ({"requests": 5, "per": "second"}, RateLimit(5, "second")),
        ({"requests": 60, "per": "minute"}, RateLimit(60, "minute")),
        ({"requests": 1000, "per": "day"}, RateLimit(1000, "day")),
        ("5/sec", RateLimit(5, "second")),
        ("5/s", RateLimit(5, "second")),
        (" 5 / second ", RateLimit(5, "second")),
        ("60/min", RateLimit(60, "minute")),
        ("100/hour", RateLimit(100, "hour")),
        ("100/hr", RateLimit(100, "hour")),
        ("1000/day", RateLimit(1000, "day")),
        ("3/D", RateLimit(3, "day")),
    ],
)
def test_parse_rate_limit_accepts_both_forms(value: object, expected: RateLimit) -> None:
    assert key_info.parse_rate_limit(value) == expected


@pytest.mark.parametrize(
    "value",
    [
        None,
        42,
        {"requests": 42, "per": None},
        {"requests": 0, "per": "second"},
        {"requests": True, "per": "second"},
        {"requests": "5", "per": "second"},
        {"requests": 5, "per": "fortnight"},
        "5 per second",
        "0/sec",
        "5/fortnight",
        "fast",
    ],
)
def test_parse_rate_limit_rejects_everything_else(value: object) -> None:
    assert key_info.parse_rate_limit(value) is None


def test_unparseable_rate_limit_falls_back_and_warns(caplog: pytest.LogCaptureFixture) -> None:
    with caplog.at_level(logging.WARNING, logger="ortex"):
        info = KeyInfo.from_payload({"rateLimit": "fast"})

    assert info.rate_limit == key_info.FALLBACK_RATE_LIMIT == RateLimit(1, "second")
    assert "unparseable rateLimit 'fast'" in caplog.text


def test_unparseable_expiry_warns_and_a_naive_one_is_utc(caplog: pytest.LogCaptureFixture) -> None:
    with caplog.at_level(logging.WARNING, logger="ortex"):
        assert KeyInfo.from_payload({"rateLimit": "1/sec", "expiresAt": "tomorrow"}).expires_at is None
    assert "unparseable expiresAt 'tomorrow'" in caplog.text

    naive = KeyInfo.from_payload({"rateLimit": "1/sec", "expiresAt": "2027-01-15T12:00:00"}).expires_at
    assert naive == datetime(2027, 1, 15, 12, tzinfo=UTC)


def test_rate_limit_derived_values() -> None:
    limit = RateLimit(120, "minute")

    assert limit.window == 60.0
    assert limit.per_second == 2.0
    assert str(limit) == "120/minute"
    assert RateLimit(1, "day").per_second == pytest.approx(1 / 86400)
