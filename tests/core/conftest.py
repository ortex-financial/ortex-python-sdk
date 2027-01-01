from __future__ import annotations

import random
import time
from collections.abc import Iterator
from typing import Any

import httpx
import pytest
import respx

from ortex import Ortex

BASE_URL = "https://api.ortex.com/api/v11/"
GENERATED_AT = "2026-11-04T12:00:00Z"

JsonDict = dict[str, Any]


def envelope(data: Any = None, *, meta: JsonDict | None = None, **blocks: Any) -> JsonDict:
    rows = [] if data is None else data
    body: JsonDict = {
        "request": {},
        "pagination": {"next": None, "previous": None, "rowsThisPage": len(rows) if isinstance(rows, list) else 1},
        "data": rows,
        "meta": {"responseGeneratedAt": GENERATED_AT, **(meta or {})},
    }
    body.update(blocks)
    return body


def whoami_payload(**overrides: Any) -> JsonDict:
    data: JsonDict = {
        "keyPrefix": "abc123",
        "tier": "Quant",
        "rateLimit": {"requests": 5, "per": "second"},
        "maxPageSize": 500,
        "creditsRemaining": 1234.5,
        "expiresAt": "2027-01-15T12:00:00Z",
        "enterprise": False,
        "regionRestriction": None,
        "viewGroups": ["Full Access"],
    }
    data.update(overrides)
    return envelope(data)


def error_body(status: int, code: str, message: str = "Something went wrong", **extra: Any) -> JsonDict:
    error: JsonDict = {
        "status": status,
        "code": code,
        "message": message,
        "retryable": False,
        "details": None,
        "help": {"summary": None, "url": f"https://docs.ortex.com/errors#{code}", "examples": []},
        "context": None,
        "request": None,
        "requestId": "req-1",
    }
    error.update(extra)
    return {"error": error}


class FakeClock:
    """A monotonic clock that only moves when something sleeps on it."""

    def __init__(self) -> None:
        self.now = 1000.0
        self.slept: list[float] = []

    def __call__(self) -> float:
        return self.now

    def sleep(self, seconds: float) -> None:
        self.slept.append(seconds)
        self.now += seconds


@pytest.fixture(autouse=True)
def clock(monkeypatch: pytest.MonkeyPatch) -> FakeClock:
    """Replace the clock the client, the limiter and the retry loop see, so every wait is exact."""
    fake = FakeClock()
    monkeypatch.setattr(time, "monotonic", fake)
    monkeypatch.setattr(time, "sleep", fake.sleep)
    monkeypatch.setattr(random, "uniform", lambda _low, high: high)
    return fake


@pytest.fixture
def sleeps(clock: FakeClock) -> list[float]:
    return clock.slept


@pytest.fixture
def api() -> Iterator[respx.MockRouter]:
    with respx.mock(base_url=BASE_URL, assert_all_called=False, assert_all_mocked=True) as router:
        yield router


@pytest.fixture
def whoami(api: respx.MockRouter) -> respx.Route:
    return api.get("whoami/").mock(return_value=httpx.Response(200, json=whoami_payload()))


@pytest.fixture
def client() -> Iterator[Ortex]:
    with Ortex(api_key="k.secret") as instance:
        yield instance
