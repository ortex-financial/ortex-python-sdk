"""Merge the vendored v11 specs into one document and check the snapshot for consistency.

The merged document is derived from the six vendored files whenever it is needed and is never
committed: it would double the size of every refresh for no information.

Usage::

    uv run python -m tools.merge_specs                 # merge in memory and print a summary
    uv run python -m tools.merge_specs --check         # fail if the snapshot is inconsistent
    uv run python -m tools.merge_specs --out FILE      # write the merged document
"""

from __future__ import annotations

import argparse
import sys
from collections import Counter
from collections.abc import Mapping
from dataclasses import dataclass, field
from pathlib import Path

from tools.spec_files import (
    HTTP_METHODS,
    SNAPSHOT_FILE,
    SOURCES,
    SPECS_DIR,
    JsonDict,
    count_operations,
    load_json,
    normalize,
    sha256_of,
    source_file,
)

SOURCES_KEY = "x-ortex-sources"
ALTERNATE_IDS_KEY = "x-ortex-alternate-operation-ids"


class SpecConflictError(Exception):
    """Two vendored specs disagree in a way the generator cannot resolve."""


class OpenApiVersionError(SpecConflictError):
    """The specs declare different OpenAPI versions."""


class MissingOperationIdError(SpecConflictError):
    """An operation has no ``operationId``, so it cannot be named."""


class DuplicateOperationIdError(SpecConflictError):
    """The same ``operationId`` names two different operations."""


class PathConflictError(SpecConflictError):
    """The same path carries different operations in two specs."""


class ComponentConflictError(SpecConflictError):
    """The same component name has different content in two specs."""


@dataclass(frozen=True)
class MergeReport:
    """Counts describing a merged document."""

    sources: tuple[str, ...]
    paths: int
    shared_paths: int
    operations: int
    by_method: dict[str, int]
    components: dict[str, int] = field(default_factory=dict)
    alternate_ids: dict[str, dict[str, str]] = field(default_factory=dict)

    def as_markdown(self) -> str:
        """Render the report as a short Markdown block."""
        methods = ", ".join(f"{count} {method.upper()}" for method, count in sorted(self.by_method.items()))
        components = ", ".join(f"{count} {kind}" for kind, count in sorted(self.components.items()))
        return "\n".join(
            [
                f"- Sources: {', '.join(self.sources)}",
                f"- Paths: {self.paths} ({self.shared_paths} shared between sources)",
                f"- Operations: {self.operations} ({methods})",
                f"- Components: {components}",
            ]
            + [
                f"- `{operation_id}` is also published as "
                + ", ".join(f"`{alias}` ({source})" for source, alias in sorted(aliases.items()))
                for operation_id, aliases in sorted(self.alternate_ids.items())
            ]
        )


def _comparable(item: JsonDict) -> JsonDict:
    """Return a path item without the merge annotations and without operation ids."""
    stripped: JsonDict = {}
    for key, value in item.items():
        if key == SOURCES_KEY:
            continue
        if key in HTTP_METHODS:
            value = {k: v for k, v in value.items() if k not in {"operationId", ALTERNATE_IDS_KEY}}
        stripped[key] = value
    return stripped


def merge(specs: Mapping[str, JsonDict]) -> JsonDict:
    """Merge several OpenAPI documents into one.

    Sources are processed in the order given. A path that appears in more than one source must
    describe the same operations; the first source's ``operationId`` is kept and any other
    source's id is recorded on the operation under ``x-ortex-alternate-operation-ids``. Each path
    item records the sources it came from under ``x-ortex-sources``. ``load_sources`` yields the
    retail sources first, so a shared endpoint carries its retail id.

    Raises:
        OpenApiVersionError: the documents declare different ``openapi`` versions.
        MissingOperationIdError: an operation has no ``operationId``.
        DuplicateOperationIdError: an ``operationId`` is used for two different operations.
        PathConflictError: a path appears in two documents with different content.
        ComponentConflictError: a component name appears in two documents with different content.
    """
    names = list(specs)
    versions = {str(specs[name].get("openapi")) for name in names}
    if len(versions) > 1:
        raise OpenApiVersionError(f"openapi versions differ: {', '.join(sorted(versions))}")

    paths: dict[str, JsonDict] = {}
    path_source: dict[str, str] = {}
    operations: dict[str, tuple[str, str, str]] = {}
    components: dict[str, dict[str, JsonDict]] = {}
    component_source: dict[tuple[str, str], str] = {}
    servers: list[JsonDict] = []
    tags: dict[str, JsonDict] = {}
    info_versions: dict[str, str] = {}

    for name in names:
        spec = specs[name]
        info_versions[name] = str(spec.get("info", {}).get("version", ""))
        for server in spec.get("servers", []):
            if server not in servers:
                servers.append(server)
        for tag in spec.get("tags", []):
            tags.setdefault(tag["name"], tag)

        for path, item in spec.get("paths", {}).items():
            for method, operation in item.items():
                if method in HTTP_METHODS and not operation.get("operationId"):
                    raise MissingOperationIdError(f"{method.upper()} {path} in {name!r} has no operationId")
            if path not in paths:
                paths[path] = {**item, SOURCES_KEY: [name]}
                path_source[path] = name
            elif _comparable(paths[path]) != _comparable(item):
                raise PathConflictError(f"path {path!r} differs between {path_source[path]!r} and {name!r}")
            else:
                paths[path][SOURCES_KEY].append(name)
                for method in item:
                    if method in HTTP_METHODS and item[method]["operationId"] != paths[path][method]["operationId"]:
                        paths[path][method].setdefault(ALTERNATE_IDS_KEY, {})[name] = item[method]["operationId"]
            for method, operation in item.items():
                if method not in HTTP_METHODS:
                    continue
                operation_id = operation["operationId"]
                seen = operations.get(operation_id)
                if seen is not None and seen[:2] != (path, method):
                    raise DuplicateOperationIdError(
                        f"operationId {operation_id!r} names {seen[1].upper()} {seen[0]} in {seen[2]!r} "
                        f"and {method.upper()} {path} in {name!r}"
                    )
                operations.setdefault(operation_id, (path, method, name))

        for kind, members in spec.get("components", {}).items():
            bucket = components.setdefault(kind, {})
            for component_name, content in members.items():
                if component_name in bucket:
                    if bucket[component_name] != content:
                        raise ComponentConflictError(
                            f"components.{kind}.{component_name} differs between "
                            f"{component_source[kind, component_name]!r} and {name!r}"
                        )
                else:
                    bucket[component_name] = content
                    component_source[kind, component_name] = name

    unique_versions = sorted(set(info_versions.values()))
    merged: JsonDict = {
        "openapi": versions.pop(),
        "info": {
            "title": "ORTEX API v11",
            "version": ", ".join(unique_versions),
            "description": "Merged from the vendored specs by tools/merge_specs.py. "
            f"Sources and hashes are in specs/{SNAPSHOT_FILE}.",
            "x-ortex-source-versions": info_versions,
        },
        "paths": dict(sorted(paths.items())),
        "components": {kind: dict(sorted(members.items())) for kind, members in sorted(components.items())},
    }
    if servers:
        merged["servers"] = servers
    if tags:
        merged["tags"] = [tags[name] for name in sorted(tags)]
    return merged


def report(merged: JsonDict) -> MergeReport:
    """Summarize a merged document."""
    sources: set[str] = set()
    by_method: Counter[str] = Counter()
    shared = 0
    alternate_ids: dict[str, dict[str, str]] = {}
    for item in merged.get("paths", {}).values():
        item_sources = item.get(SOURCES_KEY, [])
        sources.update(item_sources)
        if len(item_sources) > 1:
            shared += 1
        for method in item:
            if method in HTTP_METHODS:
                by_method[method] += 1
                if ALTERNATE_IDS_KEY in item[method]:
                    alternate_ids[item[method]["operationId"]] = item[method][ALTERNATE_IDS_KEY]
    return MergeReport(
        sources=tuple(sorted(sources)),
        paths=len(merged.get("paths", {})),
        shared_paths=shared,
        operations=count_operations(merged),
        by_method=dict(by_method),
        components={kind: len(members) for kind, members in merged.get("components", {}).items()},
        alternate_ids=alternate_ids,
    )


def load_sources(directory: Path) -> dict[str, JsonDict]:
    """Load the vendored source documents from ``directory``, retail sources first."""
    return {name: load_json(directory / source_file(name)) for name in SOURCES}


def merge_sources(directory: Path) -> JsonDict:
    """Merge the vendored sources in ``directory``."""
    return merge(load_sources(directory))


def check(directory: Path) -> list[str]:
    """Return every way the snapshot in ``directory`` is inconsistent, or an empty list."""
    problems: list[str] = []
    snapshot_path = directory / SNAPSHOT_FILE
    if not snapshot_path.is_file():
        return [f"{snapshot_path.name} is missing"]
    snapshot = load_json(snapshot_path)
    recorded = snapshot.get("sources", {})

    for name in sorted(set(SOURCES) | set(recorded)):
        if name not in SOURCES:
            problems.append(f"{snapshot_path.name} lists {name!r}, which is not a known source")
            continue
        if name not in recorded:
            problems.append(f"{snapshot_path.name} does not record {name!r}")
            continue
        path = directory / source_file(name)
        if not path.is_file():
            problems.append(f"{path.name} is missing")
            continue
        data = path.read_bytes()
        if sha256_of(data) != recorded[name].get("sha256"):
            problems.append(f"{path.name} does not match the SHA-256 in {snapshot_path.name}")
        elif normalize(load_json(path)) != data:
            problems.append(f"{path.name} is not in canonical form")

    expected = {source_file(name) for name in SOURCES} | {SNAPSHOT_FILE}
    problems.extend(
        f"{path.name} is not part of the snapshot"
        for path in sorted(directory.glob("*.json"))
        if path.name not in expected
    )
    if problems:
        return problems
    try:
        merge(load_sources(directory))
    except SpecConflictError as error:
        problems.append(f"the sources do not merge: {error}")
    return problems


def main(argv: list[str] | None = None) -> int:
    """Command-line entry point."""
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--dir", type=Path, default=SPECS_DIR, help="snapshot directory (default: specs/)")
    parser.add_argument("--check", action="store_true", help="verify the snapshot instead of merging")
    parser.add_argument("--out", type=Path, help="write the merged document to this file")
    args = parser.parse_args(argv)

    if args.check:
        problems = check(args.dir)
        for problem in problems:
            print(f"specs: {problem}", file=sys.stderr)
        if problems:
            return 1
        print(f"specs: snapshot in {args.dir} is consistent")
        return 0

    try:
        merged = merge_sources(args.dir)
    except SpecConflictError as error:
        print(f"specs: {error}", file=sys.stderr)
        return 1
    if args.out is not None:
        args.out.write_bytes(normalize(merged))
        print(f"specs: merged document written to {args.out}")
    print(report(merged).as_markdown())
    return 0


if __name__ == "__main__":
    sys.exit(main())
