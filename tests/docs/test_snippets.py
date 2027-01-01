"""Every Python example in the README and the guide runs, against the spec's own example responses.

A snippet that names a method, a parameter or a row field that does not exist fails here, so the
documentation cannot drift from the package. Each page starts with ``ortex`` imported and a
``client`` built, as the guide's first page shows.
"""

from __future__ import annotations

import copy
import re
import warnings
from pathlib import Path
from typing import Any

import httpx
import pytest
import respx

import ortex
from tests.core.conftest import BASE_URL, FakeClock, whoami_payload
from tools.generate import API_PREFIX
from tools.merge_specs import merge_sources
from tools.spec_files import HTTP_METHODS, SPECS_DIR

ROOT = Path(__file__).resolve().parents[2]
PAGES = [ROOT / "README.md", *sorted((ROOT / "docs" / "guide").rglob("*.md"))]
FENCE = re.compile(r"^```python\n(.*?)^```", re.DOTALL | re.MULTILINE)


def snippets(page: Path) -> list[str]:
    return FENCE.findall(page.read_text(encoding="utf-8"))


def example_router() -> list[tuple[str, re.Pattern[str], dict[str, Any]]]:
    """One ``(method, path pattern, typical example)`` per operation in the vendored specs."""
    merged = merge_sources(SPECS_DIR)
    routes = []
    for path, item in merged["paths"].items():
        pattern = re.compile("^" + re.sub(r"\{[^}]+\}", "[^/]+", path) + "$")
        for method, operation in item.items():
            if method not in HTTP_METHODS:
                continue
            response = operation["responses"].get("200") or operation["responses"]["201"]
            example = response["content"]["application/json"]["examples"]["typical"]
            routes.append((method.upper(), pattern, example.get("value", example)))
    return routes


ROUTES = example_router()


def answer(request: httpx.Request) -> httpx.Response:
    """The spec's typical example for the request, as two pages so page walks are exercised."""
    if request.url.path == f"{API_PREFIX}whoami/":
        return httpx.Response(200, json=whoami_payload())
    for method, pattern, example in ROUTES:
        if method == request.method and pattern.match(request.url.path):
            body = copy.deepcopy(example)
            if isinstance(body.get("pagination"), dict):
                on_first_page = request.url.params.get("page") != "2"
                following = request.url.copy_merge_params({"page": "2"})
                body["pagination"]["next"] = str(following) if on_first_page else None
            return httpx.Response(200, json=body)
    return httpx.Response(404, json={"error": {"status": 404, "code": "notFound", "message": str(request.url)}})


@pytest.fixture(autouse=True)
def offline(monkeypatch: pytest.MonkeyPatch) -> None:
    import random
    import time

    clock = FakeClock()
    monkeypatch.setattr(time, "monotonic", clock)
    monkeypatch.setattr(time, "sleep", clock.sleep)
    monkeypatch.setattr(random, "uniform", lambda _low, high: high)
    monkeypatch.setenv("ORTEX_API_KEY", "docs.example")


def test_the_pages_have_examples() -> None:
    assert sum(len(snippets(page)) for page in PAGES) >= 40


@pytest.mark.parametrize("page", PAGES, ids=lambda page: str(page.relative_to(ROOT)))
def test_examples_run(page: Path) -> None:
    blocks = snippets(page)
    if not blocks:
        pytest.skip("no Python examples on this page")
    with respx.mock(base_url=BASE_URL, assert_all_called=False) as router, warnings.catch_warnings():
        warnings.simplefilter("error")
        router.route().mock(side_effect=answer)
        namespace: dict[str, Any] = {"__name__": "__docs__", "ortex": ortex, "client": ortex.Ortex()}
        for number, block in enumerate(blocks, start=1):
            try:
                exec(compile(block, f"{page.name} example {number}", "exec"), namespace)
            except Exception as error:
                pytest.fail(
                    f"{page.relative_to(ROOT)} example {number} raised {type(error).__name__}: {error}\n\n{block}"
                )


PRIVATE_NAME = re.compile(r"(?:\.|\bimport\s+|\bfrom\s+)_(?!_)\w+")
"""An attribute, or an imported module or name, that starts with one underscore."""


@pytest.mark.parametrize("page", PAGES, ids=lambda page: str(page.relative_to(ROOT)))
def test_no_example_needs_a_private_name(page: Path) -> None:
    for block in snippets(page):
        assert PRIVATE_NAME.findall(block) == [], block


def test_the_private_name_pattern_sees_what_it_should() -> None:
    private = ["from ortex._generated import index", "import _thread", "client._http", "ortex._core.operations"]
    public = ["ortex.OPERATIONS", "response.__class__", "page_size=5", "snake_case.name", "for _ in rows:"]

    assert all(PRIVATE_NAME.search(line) for line in private)
    assert not any(PRIVATE_NAME.search(line) for line in public)


def test_the_operation_index_page_uses_every_public_name_of_the_index() -> None:
    examples = "\n".join(snippets(ROOT / "docs" / "guide" / "operations.md"))

    for name in (
        "ortex.OPERATIONS",
        "ortex.EXCLUDED_OPERATIONS",
        "client.method(",
        ".plans",
        ".addons",
        ".paginated",
        ".kind",
        ".many",
        ".description",
    ):
        assert name in examples, name


V1_FUNCTIONS = [
    "get_balance_sheet",
    "get_cash_flow",
    "get_client",
    "get_close_price",
    "get_cost_to_borrow",
    "get_days_to_cover",
    "get_earnings",
    "get_eu_short_positions",
    "get_eu_short_positions_history",
    "get_eu_short_total",
    "get_exchanges",
    "get_financial_ratios",
    "get_free_float",
    "get_fundamentals_summary",
    "get_income_statement",
    "get_index_cost_to_borrow",
    "get_index_days_to_cover",
    "get_index_short_availability",
    "get_index_short_interest",
    "get_macro_events",
    "get_official_short_interest",
    "get_options_chain",
    "get_options_details",
    "get_options_expiries",
    "get_options_sentiment",
    "get_price",
    "get_shares_outstanding",
    "get_short_availability",
    "get_short_interest",
    "get_stock_scores",
    "get_stock_scores_custom",
    "get_stock_splits",
    "get_us_government_trades",
    "get_valuation",
    "set_api_key",
]

V1_EXCEPTIONS = ["APIError", "AuthenticationError", "NetworkError", "NotFoundError", "RateLimitError", "ServerError"]


def test_the_migration_guide_names_every_1x_function_and_exception() -> None:
    guide = (ROOT / "docs" / "guide" / "migration.md").read_text(encoding="utf-8")

    assert len(V1_FUNCTIONS) == 35
    functions = [name for name in V1_FUNCTIONS if not re.search(rf"^\| `(?:ortex\.)?{name}\(", guide, re.M)]
    exceptions = [
        name
        for name in [*V1_EXCEPTIONS, "TimeoutError", "ValidationError"]
        if not re.search(rf"^\| `ortex\.{name}`", guide, re.M)
    ]
    assert functions == []
    assert exceptions == []


def test_every_replacement_in_the_migration_guide_exists() -> None:
    """Each ``s.<group>.<method>(`` and ``client.<...>.<method>(`` in the guide's tables resolves on a real client."""
    guide = (ROOT / "docs" / "guide" / "migration.md").read_text(encoding="utf-8")
    client = ortex.Ortex(api_key="docs.example", requests_per_second=1)
    roots = {"s": client.stock("NYSE", "AMC"), "client": client}
    calls = set(re.findall(r"`(s|client)((?:\.[a-z_]+)+)\(", guide))
    assert len(calls) >= 25
    for root, path in sorted(calls):
        target: Any = roots[root]
        for name in path.strip(".").split("."):
            assert hasattr(target, name), f"{root}{path} does not exist"
            target = getattr(target, name)
        assert callable(target)
