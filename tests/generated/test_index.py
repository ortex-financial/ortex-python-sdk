"""The public operation index says what the specs say, and every entry leads to its method."""

from __future__ import annotations

import inspect
import re
import tomllib
from typing import Any

import pytest

import ortex
from ortex import EXCLUDED_OPERATIONS, OPERATIONS, Ortex
from ortex._generated import manifest
from tests.generated.conftest import PLACEHOLDERS, SpecOperation, hints, resolve
from tools.generate import CONFIG_FILE
from tools.merge_specs import ALTERNATE_IDS_KEY
from tools.spec_files import HTTP_METHODS, SOURCES, SPECS_DIR, load_json, source_file


def path_arguments(operation: ortex.Operation) -> dict[str, str]:
    return {p.name: PLACEHOLDERS[f"{{{p.name}}}"] for p in operation.parameters if p.location == "path"}


def second_ids(spec_operations: dict[str, SpecOperation]) -> dict[str, str]:
    """Each id the merge set aside for a shared endpoint, with the id it kept."""
    return {
        alias: kept for kept, spec in spec_operations.items() for alias in spec.raw.get(ALTERNATE_IDS_KEY, {}).values()
    }


def test_the_index_and_the_exclusions_are_the_operations_of_the_specs(
    spec_operations: dict[str, SpecOperation],
) -> None:
    assert not set(OPERATIONS) & set(EXCLUDED_OPERATIONS)
    assert set(OPERATIONS) | set(EXCLUDED_OPERATIONS) == set(spec_operations) | set(second_ids(spec_operations))
    assert list(OPERATIONS) == sorted(OPERATIONS)


def test_every_operation_id_a_vendored_spec_publishes_is_in_one_of_the_mappings() -> None:
    published = {
        operation["operationId"]
        for name in SOURCES
        for item in load_json(SPECS_DIR / source_file(name))["paths"].values()
        for method, operation in item.items()
        if method in HTTP_METHODS
    }

    assert published == set(OPERATIONS) | set(EXCLUDED_OPERATIONS)


def test_the_index_lists_what_the_manifest_lists() -> None:
    assert set(OPERATIONS) == set(manifest.OPERATIONS)


def test_the_exclusions_are_the_exclusion_file_and_the_second_ids(spec_operations: dict[str, SpecOperation]) -> None:
    with CONFIG_FILE.open("rb") as handle:
        listed = tomllib.load(handle)["exclude"]
    aliases = second_ids(spec_operations)

    assert set(EXCLUDED_OPERATIONS) == set(listed) | set(aliases)
    assert list(EXCLUDED_OPERATIONS) == sorted(EXCLUDED_OPERATIONS)
    for operation_id, reason in listed.items():
        assert EXCLUDED_OPERATIONS[operation_id] == reason
    for alias, kept in aliases.items():
        assert EXCLUDED_OPERATIONS[alias].startswith(f"The same endpoint as {kept}")
        assert kept in OPERATIONS or EXCLUDED_OPERATIONS[alias].endswith(listed[kept])


def test_a_second_id_gets_its_reason_from_the_client(client: Ortex, spec_operations: dict[str, SpecOperation]) -> None:
    for alias in second_ids(spec_operations):
        with pytest.raises(ValueError, match="The same endpoint as"):
            client.method(alias)


@pytest.mark.parametrize("operation_id", sorted(OPERATIONS))
def test_an_entry_states_the_endpoint_as_the_spec_does(
    operation_id: str, spec_operations: dict[str, SpecOperation]
) -> None:
    operation, spec = OPERATIONS[operation_id], spec_operations[operation_id]
    credits = spec.raw.get("x-ortex-credits", {})

    assert operation.id == spec.operation_id
    assert operation.http_method == spec.method
    assert operation.path == spec.path
    assert operation.tree == ("enterprise" if spec.path.startswith("/api/v11/enterprise/") else "retail")
    assert operation.plans == tuple(spec.raw.get("x-ortex-plans", []))
    assert operation.addons == tuple(spec.raw.get("x-ortex-addons", []))
    assert operation.charged is spec.charged
    assert operation.charged_per_page is (spec.charged and credits.get("chargedPer") == "page" and rows_in(spec))
    assert operation.summary
    assert operation.paginated is ("page" in spec.query)


def rows_in(spec: SpecOperation) -> bool:
    """Whether the success response answers with rows, read from the spec: its ``data`` is an array."""
    responses = spec.raw["responses"]
    content = spec.deref(responses.get("200") or responses["201"])["content"]["application/json"]
    data = spec.deref(spec.deref(content["schema"])["properties"]["data"])
    return bool(data.get("type") == "array")


@pytest.mark.parametrize("operation_id", sorted(OPERATIONS))
def test_the_parameters_are_the_spec_parameters(operation_id: str, spec_operations: dict[str, SpecOperation]) -> None:
    operation, spec = OPERATIONS[operation_id], spec_operations[operation_id]
    body, _ = spec.body
    by_location: dict[str, list[ortex.Parameter]] = {"path": [], "query": [], "body": []}
    for parameter in operation.parameters:
        by_location[parameter.location].append(parameter)

    assert [p.location for p in operation.parameters] == sorted(
        (p.location for p in operation.parameters), key=["path", "query", "body"].index
    )
    assert [p.name for p in by_location["path"]] == re.findall(r"\{([^{}]+)\}", spec.path)
    assert all(p.required and p.type == "str" for p in by_location["path"])
    assert {p.name for p in by_location["query"]} == set(spec.query)
    assert {p.name for p in by_location["body"]} == set(body)
    for parameter in (*by_location["query"], *by_location["body"]):
        declared = spec.query.get(parameter.name) or body[parameter.name]
        schema = spec.deref(declared.get("schema", declared))
        assert parameter.required is (parameter.name in spec.required)
        assert parameter.choices == choices_in_the_spec(spec, schema)
        assert parameter.default == schema.get("default")
        assert (parameter.kind, parameter.many) == kind_in_the_spec(schema)
    assert all((p.kind, p.many) == ("string", False) for p in by_location["path"])


def choices_in_the_spec(spec: SpecOperation, schema: dict[str, Any]) -> tuple[object, ...] | None:
    """The values a parameter may take: its enumeration, or that of its items when it is an array."""
    if "enum" in schema:
        return tuple(schema["enum"])
    if schema.get("type") == "array":
        items = spec.deref(schema.get("items", {}))
        return tuple(items["enum"]) if "enum" in items else None
    return None


def kind_in_the_spec(schema: dict[str, Any]) -> tuple[str, bool]:
    """The kind and whether it is a sequence, read from the schema without the generator."""
    declared, form = schema.get("type"), schema.get("format")
    if declared == "array":
        items = schema.get("items", {})
        return ("object" if "$ref" in items else kind_in_the_spec(items)[0]), True
    if "enum" in schema:
        names = {str: "string", bool: "boolean", int: "integer", float: "number"}
        (kind,) = {names[type(value)] for value in schema["enum"]}
        return kind, False
    if declared == "string":
        return {"date": "date", "date-time": "datetime"}.get(str(form), "string"), False
    assert declared in ("integer", "number", "boolean", "object"), schema
    return str(declared), False


@pytest.mark.parametrize("operation_id", sorted(OPERATIONS))
def test_the_descriptions_are_the_words_of_the_docstring(operation_id: str) -> None:
    operation = OPERATIONS[operation_id]
    _, function = resolve(operation_id)
    docstring = " ".join((function.__doc__ or "").split())

    assert " ".join(operation.description.split()) in docstring
    for parameter in operation.parameters:
        assert parameter.description
        if parameter.location != "path":
            assert f"{parameter.name}: {' '.join(parameter.description.split())}" in docstring


def test_no_text_links_to_a_page_by_its_slug_on_the_documentation_site() -> None:
    for operation in OPERATIONS.values():
        texts = [operation.summary, operation.description, *(p.description for p in operation.parameters)]
        assert not [text for text in texts if "](doc:" in text], operation.id
    assert not [reason for reason in EXCLUDED_OPERATIONS.values() if "](doc:" in reason]


@pytest.mark.parametrize("operation_id", sorted(OPERATIONS))
def test_an_entry_resolves_to_the_method_it_describes(operation_id: str, client: Ortex) -> None:
    operation = OPERATIONS[operation_id]
    cls, function = resolve(operation_id)

    method: Any = client.method(operation_id, **path_arguments(operation))

    assert method.__func__ is function
    assert type(method.__self__) is cls
    described = {p.name: p.required for p in operation.parameters if p.location != "path"}
    accepted = {p.name: p.default is inspect.Parameter.empty for p in inspect.signature(method).parameters.values()}
    assert described == accepted


@pytest.mark.parametrize("operation_id", sorted(OPERATIONS))
def test_the_type_is_the_annotation_of_the_method(operation_id: str) -> None:
    operation = OPERATIONS[operation_id]
    _, function = resolve(operation_id)
    annotations = inspect.get_annotations(function)

    assert set(hints(function)) - {"return"} == {p.name for p in operation.parameters if p.location != "path"}
    for parameter in operation.parameters:
        if parameter.location == "path":
            continue
        written = annotations[parameter.name]
        expected = parameter.type if parameter.required else f"{parameter.type} | None"
        assert written.replace('"', "'") == expected


def test_a_query_or_body_parameter_follows_the_order_of_the_signature() -> None:
    for operation_id, operation in OPERATIONS.items():
        _, function = resolve(operation_id)
        order = [name for name in inspect.signature(function).parameters if name != "self"]
        for location in ("query", "body"):
            names = [p.name for p in operation.parameters if p.location == location]
            assert names == [name for name in order if name in names], operation_id
