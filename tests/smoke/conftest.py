"""Smoke tests run against the live API with the key in ``ORTEX_TEST_API_KEY`` and skip without it."""

from __future__ import annotations

import os
from collections.abc import Iterator

import pytest

from ortex import Ortex
from tests.generated.conftest import SpecOperation
from tools.merge_specs import merge_sources
from tools.spec_files import HTTP_METHODS, SPECS_DIR

KEY_ENV = "ORTEX_TEST_API_KEY"
REQUESTS_PER_SECOND = 0.5


def pytest_collection_modifyitems(items: list[pytest.Item]) -> None:
    if os.environ.get(KEY_ENV, "").strip():
        return
    skip = pytest.mark.skip(reason=f"{KEY_ENV} is not set")
    for item in items:
        if item.get_closest_marker("smoke") is not None:
            item.add_marker(skip)


@pytest.fixture(scope="session")
def client() -> Iterator[Ortex]:
    """One strict client for the whole run, throttled to half the TEST key's limit."""
    with Ortex(api_key=os.environ[KEY_ENV], requests_per_second=REQUESTS_PER_SECOND, strict=True) as instance:
        yield instance


@pytest.fixture(scope="session")
def spec_operations() -> dict[str, SpecOperation]:
    merged = merge_sources(SPECS_DIR)
    operations = {}
    for path, item in merged["paths"].items():
        for method, operation in item.items():
            if method in HTTP_METHODS:
                spec = SpecOperation(merged, path, method, operation)
                operations[spec.operation_id] = spec
    return operations
