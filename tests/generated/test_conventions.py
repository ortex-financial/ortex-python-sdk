"""The parameter and naming conventions of the generated methods, checked on every one of them."""

from __future__ import annotations

import inspect
import operator
import re
from functools import reduce
from typing import Any, get_args, get_origin

import pytest

from ortex import DateLike, DateTimeLike, OrtexResponse
from ortex._generated.manifest import OPERATIONS
from tests.generated.conftest import SpecOperation, hints, resolve
from tools.generate import API_PREFIX

VERBS = {"retrieve", "list", "create", "delete", "rename", "add", "remove"}


def expected_method_name(spec: SpecOperation, operations_on_path: int) -> str:
    """The method-naming rule, written out independently of the generator.

    The verb at the end of the operation id names the method, except that a path with a single
    operation is named after its last segment when the verb is ``retrieve`` or that segment.
    """
    segments = [s for s in spec.path[len(API_PREFIX) :].split("/") if s]
    verb = spec.operation_id.rsplit("_", 1)[-1]
    assert verb in VERBS, f"{spec.operation_id} ends in an unknown verb"
    last = segments[-1]
    if last.startswith("{"):
        return verb
    if operations_on_path == 1 and verb in ("retrieve", last):
        return last
    return verb


@pytest.mark.parametrize("operation_id", sorted(OPERATIONS))
def test_signature_follows_the_parameter_standards(
    operation_id: str, spec_operations: dict[str, SpecOperation]
) -> None:
    spec = spec_operations[operation_id]
    _, method = resolve(operation_id)
    signature = inspect.signature(method)
    typed = hints(method)
    parameters = [p for p in signature.parameters.values() if p.name != "self"]

    assert all(p.kind is inspect.Parameter.KEYWORD_ONLY for p in parameters), "only the identifier is positional"
    assert {p.name for p in parameters} == spec.parameter_names, "names come from the spec, nothing added or dropped"
    for parameter in parameters:
        if parameter.name in spec.required:
            assert parameter.default is inspect.Parameter.empty, f"{parameter.name} is required and must not default"
        else:
            assert parameter.default is None, f"{parameter.name} must default to None so the API applies its own"
            assert type(None) in get_args(typed[parameter.name]), f"{parameter.name} must accept None"
    assert typed["return"] is OrtexResponse
    names = [p.name for p in parameters]
    paging = [name for name in names if name in ("page", "page_size")]
    assert names[len(names) - len(paging) :] == paging, "the paging keywords close the signature"
    assert paging in ([], ["page", "page_size"]), "a paged method takes page, then page_size, and no other has either"
    if "page" in names:
        assert typed["page"] == int | None


@pytest.mark.parametrize("operation_id", sorted(OPERATIONS))
def test_types_follow_the_spec(operation_id: str, spec_operations: dict[str, SpecOperation]) -> None:
    spec = spec_operations[operation_id]
    _, method = resolve(operation_id)
    typed = hints(method)
    properties, _ = spec.body
    for name, schema in {**spec.query, **properties}.items():
        schema = spec.deref(schema.get("schema", schema))
        hint = typed[name]
        if name not in spec.required:
            hint = reduce(operator.or_, [a for a in get_args(hint) if a is not type(None)])
        if "enum" in schema:
            assert get_args(hint) == tuple(schema["enum"]), f"{name} must be a Literal of the spec's enum"
        elif schema.get("format") == "date":
            assert hint == DateLike
        elif schema.get("format") == "date-time":
            assert hint == DateTimeLike
        else:
            expected: dict[str, Any] = {"string": str, "integer": int, "number": float, "boolean": bool}
            if schema.get("type") in expected:
                assert hint is expected[schema["type"]], f"{name} should be {expected[schema['type']]}"
            else:
                assert get_origin(hint) is not None, f"{name} has an unhandled schema {schema!r}"


@pytest.mark.parametrize("operation_id", sorted(OPERATIONS))
def test_method_name_is_derived_from_the_url(operation_id: str, spec_operations: dict[str, SpecOperation]) -> None:
    spec = spec_operations[operation_id]
    on_path = sum(1 for other in spec_operations.values() if other.path == spec.path)
    module, _, method_name = OPERATIONS[operation_id]

    assert method_name == expected_method_name(spec, on_path)
    tree = "enterprise" if spec.path.startswith(API_PREFIX + "enterprise/") else "retail"
    shape = spec.path[len(API_PREFIX) :].removeprefix("enterprise/").split("/")[0]
    assert module == f"ortex._generated.{tree}.{shape}"


def test_docstrings_name_the_endpoint(spec_operations: dict[str, SpecOperation]) -> None:
    for operation_id in OPERATIONS:
        spec = spec_operations[operation_id]
        _, method = resolve(operation_id)
        doc = inspect.getdoc(method) or ""
        assert f"``{spec.method} {spec.path}``" in doc, operation_id
        assert doc.splitlines()[0].endswith("."), operation_id
        documented = set(re.findall(r"^\s{4}(\w+):", doc.split("Args:", 1)[-1].split("Returns:", 1)[0], re.M))
        assert documented == set(spec.parameter_names), operation_id
