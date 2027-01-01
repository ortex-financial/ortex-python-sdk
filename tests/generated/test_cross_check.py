"""Every operation in the merged spec has a method or a reasoned exclusion, and nothing else exists."""

from __future__ import annotations

import importlib
import inspect
import pkgutil

import pytest

import ortex._generated
from ortex._core.resource import Resource
from ortex._generated.manifest import OPERATIONS
from tests.generated.conftest import SpecOperation, resolve


def test_every_operation_is_surfaced_or_excluded(
    spec_operations: dict[str, SpecOperation], excluded: dict[str, str]
) -> None:
    missing = sorted(set(spec_operations) - set(OPERATIONS) - set(excluded))
    assert missing == []


def test_excluded_operations_exist_and_carry_a_reason(
    spec_operations: dict[str, SpecOperation], excluded: dict[str, str]
) -> None:
    assert excluded, "whoami is hand-written, so the list is never empty"
    for operation_id, reason in excluded.items():
        assert operation_id in spec_operations, f"{operation_id} is not in the specs"
        assert operation_id not in OPERATIONS, f"{operation_id} is both generated and excluded"
        assert len(reason.split()) >= 3, f"{operation_id} needs a real reason"


def test_manifest_names_only_spec_operations(spec_operations: dict[str, SpecOperation]) -> None:
    assert set(OPERATIONS) <= set(spec_operations)


@pytest.mark.parametrize("operation_id", sorted(OPERATIONS))
def test_every_method_parameter_exists_in_the_spec(
    operation_id: str, spec_operations: dict[str, SpecOperation]
) -> None:
    _, method = resolve(operation_id)
    names = {name for name in inspect.signature(method).parameters if name != "self"}

    assert names <= spec_operations[operation_id].parameter_names


def test_page_is_accepted_exactly_where_the_spec_declares_it(spec_operations: dict[str, SpecOperation]) -> None:
    declared = {
        operation_id
        for operation_id in OPERATIONS
        if any(
            p["in"] == "query" and p["name"] == "page"
            for p in map(spec_operations[operation_id].deref, spec_operations[operation_id].raw.get("parameters", []))
        )
    }
    accepting = {
        operation_id for operation_id in OPERATIONS if "page" in inspect.signature(resolve(operation_id)[1]).parameters
    }

    assert declared, "the specs paginate, so some operation declares page"
    assert accepting == declared
    assert all("format" not in inspect.signature(resolve(operation_id)[1]).parameters for operation_id in OPERATIONS)


def test_no_generated_method_is_outside_the_manifest() -> None:
    listed = {(module, cls, method) for module, cls, method in OPERATIONS.values()}
    found = set()
    for info in pkgutil.walk_packages(ortex._generated.__path__, "ortex._generated."):
        module = importlib.import_module(info.name)
        for class_name, cls in inspect.getmembers(module, inspect.isclass):
            if cls.__module__ != info.name or not issubclass(cls, Resource):
                continue
            for name, member in inspect.getmembers(cls):
                if (
                    not name.startswith("_")
                    and inspect.isfunction(member)
                    and member.__qualname__.startswith(class_name + ".")
                ):
                    found.add((info.name, class_name, name))
    assert found == listed
