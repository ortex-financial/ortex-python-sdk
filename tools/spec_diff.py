"""Describe what changed between two spec snapshots, operation by operation.

Usage::

    uv run python -m tools.spec_diff            # working tree against HEAD
    uv run python -m tools.spec_diff main       # working tree against the main branch
"""

from __future__ import annotations

import argparse
import json
import subprocess
import sys
from collections.abc import Mapping
from dataclasses import dataclass, field
from pathlib import Path

from tools.merge_specs import SpecConflictError, merge, merge_sources
from tools.spec_files import HTTP_METHODS, SOURCES, SPECS_DIR, JsonDict, source_file

Location = tuple[str, str]


@dataclass(frozen=True)
class SnapshotDiff:
    """Operations and components added, removed, moved or changed between two merged documents.

    An operation that keeps its id but changes path or HTTP method is moved, and is listed with
    its old and new location. It is also changed when its body differs.
    """

    added: dict[str, Location] = field(default_factory=dict)
    removed: dict[str, Location] = field(default_factory=dict)
    moved: dict[str, tuple[Location, Location]] = field(default_factory=dict)
    changed: dict[str, Location] = field(default_factory=dict)
    components_added: list[str] = field(default_factory=list)
    components_removed: list[str] = field(default_factory=list)
    components_changed: list[str] = field(default_factory=list)

    def is_empty(self) -> bool:
        """Return True when nothing differs."""
        return not any(
            (
                self.added,
                self.removed,
                self.moved,
                self.changed,
                self.components_added,
                self.components_removed,
                self.components_changed,
            )
        )

    def as_markdown(self) -> str:
        """Render the diff as Markdown for a merge request description."""
        if self.is_empty():
            return "No operation or component changed."
        lines: list[str] = []
        for heading, operations in (
            ("Added operations", self.added),
            ("Removed operations", self.removed),
            ("Changed operations", self.changed),
        ):
            if operations:
                lines.append(f"**{heading}** ({len(operations)})")
                lines.extend(
                    f"- `{operation_id}`: {method.upper()} `{path}`"
                    for operation_id, (method, path) in sorted(operations.items())
                )
                lines.append("")
            if heading == "Removed operations" and self.moved:
                lines.append(f"**Moved operations** ({len(self.moved)})")
                lines.extend(
                    f"- `{operation_id}`: {old[0].upper()} `{old[1]}` → {new[0].upper()} `{new[1]}`"
                    for operation_id, (old, new) in sorted(self.moved.items())
                )
                lines.append("")
        for heading, names in (
            ("Added components", self.components_added),
            ("Removed components", self.components_removed),
            ("Changed components", self.components_changed),
        ):
            if names:
                lines.append(f"**{heading}** ({len(names)}): " + ", ".join(f"`{name}`" for name in names))
                lines.append("")
        return "\n".join(lines).rstrip()


def operations(merged: JsonDict) -> dict[str, tuple[Location, JsonDict]]:
    """Index a merged document's operations by operation id."""
    index: dict[str, tuple[Location, JsonDict]] = {}
    for path, item in merged.get("paths", {}).items():
        for method, operation in item.items():
            if method in HTTP_METHODS:
                index[operation["operationId"]] = ((method, path), operation)
    return index


def components(merged: JsonDict) -> dict[str, JsonDict]:
    """Index a merged document's components as ``kind.name``."""
    return {
        f"{kind}.{name}": content
        for kind, members in merged.get("components", {}).items()
        for name, content in members.items()
    }


def diff(before: JsonDict, after: JsonDict) -> SnapshotDiff:
    """Compare two merged documents."""
    before_ops, after_ops = operations(before), operations(after)
    before_components, after_components = components(before), components(after)
    return SnapshotDiff(
        added={op: location for op, (location, _) in after_ops.items() if op not in before_ops},
        removed={op: location for op, (location, _) in before_ops.items() if op not in after_ops},
        moved={
            op: (before_ops[op][0], location)
            for op, (location, _) in after_ops.items()
            if op in before_ops and before_ops[op][0] != location
        },
        changed={
            op: location
            for op, (location, operation) in after_ops.items()
            if op in before_ops and before_ops[op][1] != operation
        },
        components_added=sorted(set(after_components) - set(before_components)),
        components_removed=sorted(set(before_components) - set(after_components)),
        components_changed=sorted(
            name
            for name, content in after_components.items()
            if name in before_components and before_components[name] != content
        ),
    )


def load_from_git(ref: str, directory: Path) -> dict[str, JsonDict]:
    """Load the vendored sources as they are at ``ref`` in the repository holding ``directory``."""
    prefix = subprocess.run(
        ["git", "-C", str(directory), "rev-parse", "--show-prefix"], check=True, capture_output=True, text=True
    ).stdout.strip()
    specs: dict[str, JsonDict] = {}
    for name in SOURCES:
        shown = subprocess.run(
            ["git", "-C", str(directory), "show", f"{ref}:{prefix}{source_file(name)}"], check=True, capture_output=True
        )
        document = json.loads(shown.stdout)
        if not isinstance(document, Mapping):
            raise ValueError(f"{source_file(name)} at {ref} does not hold a JSON object")
        specs[name] = dict(document)
    return specs


def main(argv: list[str] | None = None) -> int:
    """Command-line entry point."""
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("ref", nargs="?", default="HEAD", help="git ref to compare the working tree against")
    parser.add_argument("--dir", type=Path, default=SPECS_DIR, help="snapshot directory (default: specs/)")
    args = parser.parse_args(argv)
    try:
        before = merge(load_from_git(args.ref, args.dir))
        after = merge_sources(args.dir)
    except (SpecConflictError, subprocess.CalledProcessError, ValueError) as error:
        print(f"specs: {error}", file=sys.stderr)
        return 1
    print(diff(before, after).as_markdown())
    return 0


if __name__ == "__main__":
    sys.exit(main())
