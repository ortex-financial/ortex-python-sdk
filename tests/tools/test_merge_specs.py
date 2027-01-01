from __future__ import annotations

import json
from datetime import UTC, datetime
from pathlib import Path

import pytest

from tests.tools.conftest import operation, spec
from tools import merge_specs as m
from tools.fetch_specs import write_snapshot
from tools.spec_files import SOURCES, JsonDict, load_json, normalize, sha256_of, source_file

NOW = datetime(2026, 10, 30, 12, 0, tzinfo=UTC)


def test_disjoint_paths_are_combined_and_sorted() -> None:
    merged = m.merge(
        {"a": spec({"/b/": {"get": operation("b_retrieve")}}), "b": spec({"/a/": {"get": operation("a_retrieve")}})}
    )

    assert list(merged["paths"]) == ["/a/", "/b/"]
    assert merged["paths"]["/a/"]["x-ortex-sources"] == ["b"]
    assert merged["paths"]["/b/"]["x-ortex-sources"] == ["a"]
    assert m.report(merged).operations == 2


def test_identical_shared_path_is_kept_once_with_both_sources() -> None:
    item: JsonDict = {"get": operation("whoami_retrieve")}
    merged = m.merge(
        {"reference": spec({"/whoami/": item}), "enterprise": spec({"/whoami/": json.loads(json.dumps(item))})}
    )

    assert list(merged["paths"]) == ["/whoami/"]
    assert merged["paths"]["/whoami/"]["x-ortex-sources"] == ["reference", "enterprise"]
    assert "x-ortex-alternate-operation-ids" not in merged["paths"]["/whoami/"]["get"]
    assert m.report(merged).shared_paths == 1


def test_shared_path_differing_only_in_operation_id_keeps_the_first_and_records_the_other() -> None:
    merged = m.merge(
        {
            "reference": spec({"/whoami/": {"get": operation("whoami_retrieve")}}),
            "enterprise": spec({"/whoami/": {"get": operation("enterprise_whoami_retrieve")}}),
        }
    )

    get = merged["paths"]["/whoami/"]["get"]
    assert get["operationId"] == "whoami_retrieve"
    assert get["x-ortex-alternate-operation-ids"] == {"enterprise": "enterprise_whoami_retrieve"}
    summary = m.report(merged)
    assert summary.alternate_ids == {"whoami_retrieve": {"enterprise": "enterprise_whoami_retrieve"}}
    assert "`whoami_retrieve` is also published as `enterprise_whoami_retrieve` (enterprise)" in summary.as_markdown()


def test_shared_path_with_different_parameters_is_a_conflict() -> None:
    with pytest.raises(m.PathConflictError, match=r"'/x/' differs between 'a' and 'b'"):
        m.merge(
            {
                "a": spec({"/x/": {"get": operation("x_retrieve", parameters=[{"name": "p", "in": "query"}])}}),
                "b": spec({"/x/": {"get": operation("x_retrieve", parameters=[{"name": "q", "in": "query"}])}}),
            }
        )


def test_shared_path_with_different_methods_is_a_conflict() -> None:
    with pytest.raises(m.PathConflictError):
        m.merge(
            {
                "a": spec({"/x/": {"get": operation("x_retrieve")}}),
                "b": spec({"/x/": {"get": operation("x_retrieve"), "delete": operation("x_delete")}}),
            }
        )


def test_duplicate_operation_id_on_another_path_is_a_conflict() -> None:
    with pytest.raises(m.DuplicateOperationIdError, match=r"'x_retrieve' names GET /x/ in 'a' and GET /y/ in 'b'"):
        m.merge(
            {"a": spec({"/x/": {"get": operation("x_retrieve")}}), "b": spec({"/y/": {"get": operation("x_retrieve")}})}
        )


def test_alternate_operation_id_colliding_elsewhere_is_a_conflict() -> None:
    with pytest.raises(m.DuplicateOperationIdError):
        m.merge(
            {
                "a": spec({"/x/": {"get": operation("x_retrieve")}}),
                "b": spec({"/x/": {"get": operation("y_retrieve")}}),
                "c": spec({"/y/": {"get": operation("y_retrieve")}}),
            }
        )


def test_missing_operation_id_is_an_error() -> None:
    with pytest.raises(m.MissingOperationIdError, match="GET /x/ in 'a' has no operationId"):
        m.merge({"a": spec({"/x/": {"get": {"responses": {}}}})})


def test_component_with_different_content_is_a_conflict() -> None:
    with pytest.raises(m.ComponentConflictError, match=r"components\.schemas\.Row differs between 'a' and 'b'"):
        m.merge(
            {
                "a": spec({}, {"schemas": {"Row": {"type": "object"}}}),
                "b": spec({}, {"schemas": {"Row": {"type": "array"}}}),
            }
        )


def test_identical_component_is_kept_once_and_components_are_sorted() -> None:
    merged = m.merge(
        {
            "a": spec(
                {}, {"schemas": {"Row": {"type": "object"}, "B": {}}, "securitySchemes": {"key": {"type": "apiKey"}}}
            ),
            "b": spec({}, {"schemas": {"Row": {"type": "object"}, "A": {}}}),
        }
    )

    assert list(merged["components"]) == ["schemas", "securitySchemes"]
    assert list(merged["components"]["schemas"]) == ["A", "B", "Row"]
    assert m.report(merged).components == {"schemas": 3, "securitySchemes": 1}


def test_openapi_versions_must_agree() -> None:
    with pytest.raises(m.OpenApiVersionError, match=r"3\.0\.3, 3\.1\.0"):
        m.merge({"a": spec(openapi="3.0.3"), "b": spec(openapi="3.1.0")})


def test_servers_and_tags_are_unioned_and_versions_listed() -> None:
    merged = m.merge(
        {
            "a": spec(servers=[{"url": "https://api/"}], tags=[{"name": "Short"}], version="1.0"),
            "b": spec(
                servers=[{"url": "https://api/"}, {"url": "https://other/"}],
                tags=[{"name": "Short"}, {"name": "Alt"}],
                version="1.1",
            ),
        }
    )

    assert merged["servers"] == [{"url": "https://api/"}, {"url": "https://other/"}]
    assert merged["tags"] == [{"name": "Alt"}, {"name": "Short"}]
    assert merged["info"]["version"] == "1.0, 1.1"
    assert merged["info"]["x-ortex-source-versions"] == {"a": "1.0", "b": "1.1"}


def test_merge_without_servers_or_tags_omits_them() -> None:
    merged = m.merge({"a": spec()})

    assert "servers" not in merged
    assert "tags" not in merged
    assert m.report(merged).as_markdown().startswith("- Sources: \n- Paths: 0")


def test_normalized_output_is_stable() -> None:
    specs = {"a": spec({"/x/": {"get": operation("x_retrieve")}})}

    assert normalize(m.merge(specs)) == normalize(m.merge(json.loads(json.dumps(specs))))


@pytest.fixture
def snapshot_dir(tmp_path: Path, six_specs: dict[str, JsonDict]) -> Path:
    write_snapshot(tmp_path, six_specs, NOW)
    return tmp_path


def _rewrite_hash(directory: Path, name: str) -> None:
    snapshot = load_json(directory / "SNAPSHOT.json")
    snapshot["sources"][name]["sha256"] = sha256_of((directory / source_file(name)).read_bytes())
    (directory / "SNAPSHOT.json").write_bytes(normalize(snapshot))


def test_check_passes_on_a_fresh_snapshot(snapshot_dir: Path) -> None:
    assert m.check(snapshot_dir) == []


def test_check_reports_a_missing_snapshot(tmp_path: Path) -> None:
    assert m.check(tmp_path) == ["SNAPSHOT.json is missing"]


def test_check_reports_an_edited_source(snapshot_dir: Path) -> None:
    path = snapshot_dir / "stock.json"
    path.write_bytes(path.read_bytes().replace(b"stock_thing_retrieve", b"stock_other_retrieve"))

    assert m.check(snapshot_dir) == ["stock.json does not match the SHA-256 in SNAPSHOT.json"]


def test_check_reports_a_non_canonical_source(snapshot_dir: Path) -> None:
    path = snapshot_dir / "bulk.json"
    path.write_text(json.dumps(load_json(path), indent=4))
    _rewrite_hash(snapshot_dir, "bulk")

    assert m.check(snapshot_dir) == ["bulk.json is not in canonical form"]


def test_check_reports_missing_and_extra_files(snapshot_dir: Path) -> None:
    (snapshot_dir / "reference.json").unlink()
    (snapshot_dir / "merged.json").write_text("{}")

    assert m.check(snapshot_dir) == ["reference.json is missing", "merged.json is not part of the snapshot"]


def test_check_reports_snapshot_entries_that_do_not_match_the_sources(snapshot_dir: Path) -> None:
    snapshot = load_json(snapshot_dir / "SNAPSHOT.json")
    snapshot["sources"]["legacy"] = snapshot["sources"].pop("stock")
    (snapshot_dir / "SNAPSHOT.json").write_bytes(normalize(snapshot))

    assert m.check(snapshot_dir) == [
        "SNAPSHOT.json lists 'legacy', which is not a known source",
        "SNAPSHOT.json does not record 'stock'",
    ]


def test_check_reports_sources_that_do_not_merge(snapshot_dir: Path) -> None:
    path = snapshot_dir / "bulk.json"
    document = load_json(path)
    document["paths"]["/api/v11/stock/thing/"] = {
        "get": operation("bulk_clash_retrieve", parameters=[{"name": "p", "in": "query"}])
    }
    path.write_bytes(normalize(document))
    _rewrite_hash(snapshot_dir, "bulk")

    assert m.check(snapshot_dir) == [
        "the sources do not merge: path '/api/v11/stock/thing/' differs between 'stock' and 'bulk'"
    ]


def test_main_check_reports_and_fails(snapshot_dir: Path, capsys: pytest.CaptureFixture[str]) -> None:
    assert m.main(["--check", "--dir", str(snapshot_dir)]) == 0
    assert "is consistent" in capsys.readouterr().out

    (snapshot_dir / "stock.json").unlink()
    assert m.main(["--check", "--dir", str(snapshot_dir)]) == 1
    assert "stock.json is missing" in capsys.readouterr().err


def test_main_prints_a_report_and_writes_the_merged_document(
    snapshot_dir: Path, tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    out = tmp_path / "out" / "merged.json"
    out.parent.mkdir()

    assert m.main(["--dir", str(snapshot_dir), "--out", str(out)]) == 0
    printed = capsys.readouterr().out
    assert f"written to {out}" in printed
    assert f"- Operations: {len(SOURCES)} ({len(SOURCES)} GET)" in printed
    assert load_json(out)["paths"].keys() == {f"/api/v11/{name}/thing/" for name in SOURCES}


def test_main_fails_on_a_conflict(snapshot_dir: Path, capsys: pytest.CaptureFixture[str]) -> None:
    path = snapshot_dir / "bulk.json"
    document = load_json(path)
    document["paths"]["/api/v11/stock/thing/"] = {"get": operation("stock_thing_retrieve"), "post": operation("x")}
    path.write_bytes(normalize(document))

    assert m.main(["--dir", str(snapshot_dir)]) == 1
    assert "differs between" in capsys.readouterr().err
