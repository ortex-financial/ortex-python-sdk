from __future__ import annotations

import subprocess
from datetime import UTC, datetime
from pathlib import Path
from typing import Any

import pytest

from tests.tools.conftest import operation, spec
from tools import spec_diff as d
from tools.fetch_specs import write_snapshot
from tools.merge_specs import merge
from tools.spec_files import SOURCES, JsonDict, normalize


def _merged(**paths: JsonDict) -> JsonDict:
    return merge({"a": spec(dict(paths), {"schemas": {"Row": {"type": "object"}, "Gone": {}}})})


def test_diff_is_empty_for_identical_documents() -> None:
    merged = _merged(**{"/x/": {"get": operation("x_retrieve")}})

    result = d.diff(merged, merged)
    assert result.is_empty()
    assert result.as_markdown() == "No operation or component changed."


def test_an_operation_that_keeps_its_id_but_moves_is_reported() -> None:
    before = _merged(**{"/bulk/short/ctb/": {"get": operation("bulk_ctb_retrieve")}})
    after = _merged(**{"/bulk/lending/ctb/": {"post": operation("bulk_ctb_retrieve")}})

    result = d.diff(before, after)

    assert not result.is_empty()
    assert result.moved == {"bulk_ctb_retrieve": (("get", "/bulk/short/ctb/"), ("post", "/bulk/lending/ctb/"))}
    assert result.added == result.removed == result.changed == {}
    assert result.as_markdown() == (
        "**Moved operations** (1)\n- `bulk_ctb_retrieve`: GET `/bulk/short/ctb/` → POST `/bulk/lending/ctb/`"
    )


def test_diff_lists_added_removed_and_changed_operations_and_components() -> None:
    before = merge(
        {
            "a": spec(
                {"/x/": {"get": operation("x_retrieve")}, "/old/": {"get": operation("old_retrieve")}},
                {"schemas": {"Row": {"type": "object"}, "Gone": {}}},
            )
        }
    )
    after = merge(
        {
            "a": spec(
                {"/x/": {"get": operation("x_retrieve", deprecated=True)}, "/new/": {"post": operation("new_create")}},
                {"schemas": {"Row": {"type": "array"}, "Fresh": {}}},
            )
        }
    )

    result = d.diff(before, after)
    assert result.added == {"new_create": ("post", "/new/")}
    assert result.removed == {"old_retrieve": ("get", "/old/")}
    assert result.changed == {"x_retrieve": ("get", "/x/")}
    assert result.components_added == ["schemas.Fresh"]
    assert result.components_removed == ["schemas.Gone"]
    assert result.components_changed == ["schemas.Row"]
    markdown = result.as_markdown()
    assert "**Added operations** (1)\n- `new_create`: POST `/new/`" in markdown
    assert "**Removed operations** (1)\n- `old_retrieve`: GET `/old/`" in markdown
    assert "**Changed operations** (1)\n- `x_retrieve`: GET `/x/`" in markdown
    assert "**Changed components** (1): `schemas.Row`" in markdown


class _FakeGit:
    def __init__(self, files: dict[str, bytes]) -> None:
        self.files = files
        self.calls: list[list[str]] = []

    def __call__(self, args: list[str], **_kwargs: Any) -> subprocess.CompletedProcess[Any]:
        self.calls.append(args)
        if args[3] == "rev-parse":
            return subprocess.CompletedProcess(args, 0, stdout="specs/\n", stderr="")
        ref, _, shown = args[4].partition(":")
        assert ref == "v2"
        return subprocess.CompletedProcess(args, 0, stdout=self.files[shown], stderr=b"")


def test_load_from_git_reads_every_source_at_the_ref(
    monkeypatch: pytest.MonkeyPatch, six_specs: dict[str, JsonDict]
) -> None:
    fake = _FakeGit({f"specs/{name}.json": normalize(document) for name, document in six_specs.items()})
    monkeypatch.setattr(subprocess, "run", fake)

    assert d.load_from_git("v2", Path("specs")) == six_specs
    assert len(fake.calls) == len(SOURCES) + 1


def test_load_from_git_rejects_a_non_object(monkeypatch: pytest.MonkeyPatch) -> None:
    fake = _FakeGit({f"specs/{name}.json": b"[]" for name in SOURCES})
    monkeypatch.setattr(subprocess, "run", fake)

    with pytest.raises(ValueError, match="does not hold a JSON object"):
        d.load_from_git("v2", Path("specs"))


def test_main_prints_the_diff_against_a_ref(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path, six_specs: dict[str, JsonDict], capsys: pytest.CaptureFixture[str]
) -> None:
    fake = _FakeGit({f"specs/{name}.json": normalize(document) for name, document in six_specs.items()})
    monkeypatch.setattr(subprocess, "run", fake)
    changed = dict(six_specs)
    changed["stock"] = spec(
        {
            "/api/v11/stock/thing/": {"get": operation("stock_thing_retrieve")},
            "/api/v11/stock/new/": {"get": operation("stock_new_retrieve")},
        },
        {"schemas": {"Shared": {"type": "object"}}},
    )
    write_snapshot(tmp_path, changed, datetime(2026, 10, 30, tzinfo=UTC))

    assert d.main(["v2", "--dir", str(tmp_path)]) == 0
    assert "**Added operations** (1)\n- `stock_new_retrieve`: GET `/api/v11/stock/new/`" in capsys.readouterr().out


def test_main_fails_when_git_fails(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    def boom(args: list[str], **_kwargs: Any) -> subprocess.CompletedProcess[Any]:
        raise subprocess.CalledProcessError(128, args, stderr="fatal: bad revision")

    monkeypatch.setattr(subprocess, "run", boom)

    assert d.main(["nope", "--dir", str(tmp_path)]) == 1
    assert "specs:" in capsys.readouterr().err
