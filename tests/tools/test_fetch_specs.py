from __future__ import annotations

from collections.abc import Iterator
from datetime import UTC, datetime
from pathlib import Path

import httpx
import pytest
import respx

from tests.tools.conftest import operation, spec
from tools import fetch_specs as f
from tools.spec_files import SOURCES, JsonDict, load_json, normalize, sha256_of, source_url

NOW = datetime(2026, 10, 30, 12, 0, tzinfo=UTC)


@pytest.fixture
def live(six_specs: dict[str, JsonDict]) -> Iterator[respx.MockRouter]:
    with respx.mock(assert_all_called=False) as router:
        for name, document in six_specs.items():
            router.get(source_url(name)).mock(return_value=httpx.Response(200, json=document))
        yield router


def test_validate_accepts_an_openapi_3_document() -> None:
    document = spec({"/x/": {"get": operation("x")}})

    assert f.validate("stock", document) is document


@pytest.mark.parametrize(
    ("document", "message"),
    [
        ("<html>", "response is not a JSON object"),
        ({"swagger": "2.0", "paths": {"/x/": {}}}, "not an OpenAPI 3 document"),
        ({"openapi": "3.0.3", "paths": {}}, "no paths"),
        ({"openapi": "3.0.3"}, "no paths"),
    ],
)
def test_validate_rejects_other_documents(document: object, message: str) -> None:
    with pytest.raises(f.SpecFormatError, match=f"stock: {message}"):
        f.validate("stock", document)


def test_fetch_all_downloads_every_source(live: respx.MockRouter, six_specs: dict[str, JsonDict]) -> None:
    with httpx.Client() as client:
        assert f.fetch_all(client) == six_specs
    assert all(route.called for route in live.routes)


def test_build_snapshot_records_each_source(six_specs: dict[str, JsonDict]) -> None:
    snapshot = f.build_snapshot(six_specs, NOW)

    assert snapshot["fetched_at"] == "2026-10-30T12:00:00Z"
    assert set(snapshot["sources"]) == set(SOURCES)
    stock = snapshot["sources"]["stock"]
    assert stock == {
        "url": source_url("stock"),
        "file": "stock.json",
        "sha256": sha256_of(normalize(six_specs["stock"])),
        "title": "t",
        "version": "1.0",
        "operations": 1,
    }


def test_write_snapshot_writes_canonical_files(tmp_path: Path, six_specs: dict[str, JsonDict]) -> None:
    written = f.write_snapshot(tmp_path / "specs", six_specs, NOW)

    assert [path.name for path in written] == [f"{name}.json" for name in SOURCES] + ["SNAPSHOT.json"]
    assert (tmp_path / "specs" / "stock.json").read_bytes() == normalize(six_specs["stock"])
    assert f.is_current(tmp_path / "specs", six_specs)


def test_is_current_is_false_without_a_snapshot_or_after_a_change(
    tmp_path: Path, six_specs: dict[str, JsonDict]
) -> None:
    assert not f.is_current(tmp_path, six_specs)
    f.write_snapshot(tmp_path, six_specs, NOW)
    changed = {**six_specs, "stock": spec({"/api/v11/stock/other/": {"get": operation("stock_other_retrieve")}})}

    assert not f.is_current(tmp_path, changed)


def test_is_current_is_false_when_a_vendored_file_is_damaged(tmp_path: Path, six_specs: dict[str, JsonDict]) -> None:
    f.write_snapshot(tmp_path, six_specs, NOW)
    (tmp_path / "bulk.json").unlink()

    assert not f.is_current(tmp_path, six_specs)


def test_main_refreshes_then_reports_up_to_date(
    live: respx.MockRouter, tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    assert f.main(["--dir", str(tmp_path)]) == 0
    out = capsys.readouterr().out
    assert "refreshed" in out
    assert "- Operations: 6 (6 GET)" in out
    first = load_json(tmp_path / "SNAPSHOT.json")

    assert f.main(["--dir", str(tmp_path)]) == 0
    assert "up to date" in capsys.readouterr().out
    assert load_json(tmp_path / "SNAPSHOT.json") == first


def test_main_force_rewrites_an_up_to_date_snapshot(
    live: respx.MockRouter, tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    assert f.main(["--dir", str(tmp_path)]) == 0
    assert f.main(["--dir", str(tmp_path), "--force"]) == 0

    assert capsys.readouterr().out.count("refreshed") == 2


def test_main_fails_on_an_http_error(
    live: respx.MockRouter, tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    live.get(source_url("bulk")).mock(return_value=httpx.Response(503))

    assert f.main(["--dir", str(tmp_path)]) == 1
    assert "fetch failed" in capsys.readouterr().err
    assert not (tmp_path / "stock.json").exists()


def test_main_fails_on_a_document_that_is_not_a_spec(
    live: respx.MockRouter, tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    live.get(source_url("reference")).mock(return_value=httpx.Response(200, text="<html>maintenance</html>"))

    assert f.main(["--dir", str(tmp_path)]) == 1
    assert "fetch failed" in capsys.readouterr().err


def test_main_fails_when_the_sources_do_not_merge(
    live: respx.MockRouter, tmp_path: Path, six_specs: dict[str, JsonDict], capsys: pytest.CaptureFixture[str]
) -> None:
    clash = spec({"/api/v11/stock/thing/": {"get": operation("bulk_thing_retrieve", deprecated=True)}})
    live.get(source_url("bulk")).mock(return_value=httpx.Response(200, json=clash))

    assert f.main(["--dir", str(tmp_path)]) == 1
    assert "do not merge" in capsys.readouterr().err
    assert (tmp_path / "SNAPSHOT.json").exists()
