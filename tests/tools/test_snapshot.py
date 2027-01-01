"""The vendored snapshot under specs/ is consistent and merges."""

from __future__ import annotations

from tools.merge_specs import check, merge_sources, report
from tools.spec_files import SOURCES, SPECS_DIR, load_json, source_file


def test_vendored_snapshot_is_consistent() -> None:
    assert check(SPECS_DIR) == []


def test_snapshot_records_exactly_the_known_sources() -> None:
    recorded = load_json(SPECS_DIR / "SNAPSHOT.json")["sources"]

    assert set(recorded) == set(SOURCES)
    assert all({"url", "file", "sha256", "operations"} <= set(entry) for entry in recorded.values())


def test_vendored_sources_merge_and_carry_whoami_once() -> None:
    merged = merge_sources(SPECS_DIR)
    summary = report(merged)

    assert summary.sources == tuple(sorted(SOURCES))
    assert summary.operations > 300
    whoami = merged["paths"]["/api/v11/whoami/"]
    assert whoami["get"]["operationId"] == "whoami_retrieve"
    carrying = sorted(
        name for name in SOURCES if "/api/v11/whoami/" in load_json(SPECS_DIR / source_file(name))["paths"]
    )
    assert len(carrying) > 1
    assert sorted(whoami["x-ortex-sources"]) == carrying
    assert list(merged["paths"]).count("/api/v11/whoami/") == 1
