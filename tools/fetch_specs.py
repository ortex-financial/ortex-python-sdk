"""Fetch the published v11 OpenAPI specs and refresh the vendored snapshot under ``specs/``.

Usage::

    uv run python -m tools.fetch_specs            # refresh if any source changed
    uv run python -m tools.fetch_specs --force    # rewrite even when nothing changed

The six sources are served without a key. Each is written in canonical form and ``SNAPSHOT.json``
records the fetch time and a SHA-256 per source. The merge is run afterwards so a refresh that
the sources cannot agree on fails here rather than in the generator.
"""

from __future__ import annotations

import argparse
import sys
from datetime import UTC, datetime
from pathlib import Path

import httpx

from tools.merge_specs import SpecConflictError, check, merge_sources, report
from tools.spec_files import (
    SNAPSHOT_FILE,
    SOURCES,
    SPECS_DIR,
    JsonDict,
    count_operations,
    load_json,
    normalize,
    sha256_of,
    source_file,
    source_url,
)

USER_AGENT = "ortex-python-sdk-tools (+https://github.com/ortex-financial/ortex-python-sdk)"


class SpecFormatError(Exception):
    """A downloaded document is not an OpenAPI 3 spec."""


def validate(name: str, document: object) -> JsonDict:
    """Check that a downloaded document looks like an OpenAPI 3 spec and return it typed."""
    if not isinstance(document, dict):
        raise SpecFormatError(f"{name}: response is not a JSON object")
    if not str(document.get("openapi", "")).startswith("3."):
        raise SpecFormatError(f"{name}: not an OpenAPI 3 document")
    if not isinstance(document.get("paths"), dict) or not document["paths"]:
        raise SpecFormatError(f"{name}: no paths")
    return document


def fetch_all(client: httpx.Client) -> dict[str, JsonDict]:
    """Download every source and validate it."""
    specs: dict[str, JsonDict] = {}
    for name in SOURCES:
        response = client.get(source_url(name))
        response.raise_for_status()
        specs[name] = validate(name, response.json())
    return specs


def build_snapshot(specs: dict[str, JsonDict], fetched_at: datetime) -> JsonDict:
    """Describe a set of fetched specs: time, and per source the URL, file, hash and size."""
    return {
        "fetched_at": fetched_at.isoformat(timespec="seconds").replace("+00:00", "Z"),
        "sources": {
            name: {
                "url": source_url(name),
                "file": source_file(name),
                "sha256": sha256_of(normalize(document)),
                "title": document.get("info", {}).get("title", ""),
                "version": document.get("info", {}).get("version", ""),
                "operations": count_operations(document),
            }
            for name, document in specs.items()
        },
    }


def is_current(directory: Path, specs: dict[str, JsonDict]) -> bool:
    """Return True when the snapshot in ``directory`` is consistent and already holds exactly these specs."""
    if check(directory):
        return False
    recorded = load_json(directory / SNAPSHOT_FILE)["sources"]
    return set(recorded) == set(specs) and all(
        recorded[name]["sha256"] == sha256_of(normalize(document)) for name, document in specs.items()
    )


def write_snapshot(directory: Path, specs: dict[str, JsonDict], fetched_at: datetime) -> list[Path]:
    """Write the sources and ``SNAPSHOT.json`` to ``directory`` and return the files written."""
    directory.mkdir(parents=True, exist_ok=True)
    written: list[Path] = []
    for name, document in specs.items():
        path = directory / source_file(name)
        path.write_bytes(normalize(document))
        written.append(path)
    snapshot_path = directory / SNAPSHOT_FILE
    snapshot_path.write_bytes(normalize(build_snapshot(specs, fetched_at)))
    written.append(snapshot_path)
    return written


def main(argv: list[str] | None = None) -> int:
    """Command-line entry point."""
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--dir", type=Path, default=SPECS_DIR, help="snapshot directory (default: specs/)")
    parser.add_argument("--force", action="store_true", help="rewrite the snapshot even when nothing changed")
    args = parser.parse_args(argv)

    try:
        with httpx.Client(timeout=60.0, headers={"User-Agent": USER_AGENT}) as client:
            specs = fetch_all(client)
    except (httpx.HTTPError, SpecFormatError, ValueError) as error:
        print(f"specs: fetch failed: {error}", file=sys.stderr)
        return 1

    if not args.force and is_current(args.dir, specs):
        print(f"specs: snapshot in {args.dir} is up to date")
        return 0

    write_snapshot(args.dir, specs, datetime.now(UTC))
    try:
        merged = merge_sources(args.dir)
    except SpecConflictError as error:
        print(f"specs: written, but the sources do not merge: {error}", file=sys.stderr)
        return 1
    print(f"specs: snapshot in {args.dir} refreshed")
    print(report(merged).as_markdown())
    return 0


if __name__ == "__main__":
    sys.exit(main())
