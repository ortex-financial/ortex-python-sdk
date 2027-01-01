from __future__ import annotations

import importlib
from collections.abc import Callable
from datetime import date, datetime
from typing import Any, get_type_hints

import pytest

from ortex import Ortex, OrtexResponse
from ortex._generated.manifest import OPERATIONS
from tests.core.conftest import api  # noqa: F401
from tools.generate import API_PREFIX, TRANSPORT_PARAMS, load_config
from tools.merge_specs import merge_sources
from tools.spec_files import HTTP_METHODS, SPECS_DIR, JsonDict

PLACEHOLDERS = {"{namespace}": "NASDAQ", "{identifier}": "AAPL", "{universe_name}": "growth"}


class SpecOperation:
    """One operation of the merged spec with the lookups the guard tests need."""

    def __init__(self, document: JsonDict, path: str, method: str, operation: JsonDict) -> None:
        self.document = document
        self.path = path
        self.method = method.upper()
        self.raw = operation
        self.operation_id: str = operation["operationId"]

    def deref(self, value: Any) -> Any:
        while isinstance(value, dict) and "$ref" in value:
            target: Any = self.document
            for part in value["$ref"].lstrip("#/").split("/"):
                target = target[part]
            value = target
        return value

    @property
    def query(self) -> dict[str, JsonDict]:
        """Query parameters the method may expose, by name."""
        parameters = (self.deref(p) for p in self.raw.get("parameters", []))
        return {p["name"]: p for p in parameters if p["in"] == "query" and p["name"] not in TRANSPORT_PARAMS}

    @property
    def body(self) -> tuple[dict[str, JsonDict], set[str]]:
        """Request-body properties by name, and the required ones."""
        body = self.deref(self.raw.get("requestBody"))
        if not body:
            return {}, set()
        schema = self.deref(body["content"]["application/json"]["schema"])
        properties = {name: self.deref(prop) for name, prop in schema.get("properties", {}).items()}
        required = set(schema.get("required", [])) if body.get("required") else set()
        return properties, required

    @property
    def required(self) -> set[str]:
        names = {name for name, p in self.query.items() if p.get("required")}
        return names | self.body[1]

    @property
    def parameter_names(self) -> set[str]:
        return set(self.query) | set(self.body[0])

    @property
    def charged(self) -> bool:
        return bool(self.raw.get("x-ortex-credits", {}).get("charged", True))

    @property
    def relative_path(self) -> str:
        """The path under the API root with the placeholders filled in."""
        path = self.path[len(API_PREFIX) :]
        for placeholder, value in PLACEHOLDERS.items():
            path = path.replace(placeholder, value)
        return path

    def sample_arguments(self, *, all_parameters: bool) -> dict[str, Any]:
        """Keyword arguments that satisfy the method, typed from the spec."""
        arguments: dict[str, Any] = {}
        properties, _ = self.body
        for name, schema in {**self.query, **properties}.items():
            if not all_parameters and name not in self.required:
                continue
            arguments[name] = sample_value(self.deref(schema.get("schema", schema)))
        return arguments


def sample_value(schema: JsonDict) -> Any:
    if "enum" in schema:
        return schema["enum"][0]
    kind, form = schema.get("type"), schema.get("format")
    if kind == "string" and form == "date":
        return date(2026, 1, 2)
    if kind == "string" and form == "date-time":
        return datetime(2026, 1, 2, 3, 4, 5)  # noqa: DTZ001
    if kind == "string":
        return "x"
    if kind == "integer":
        return 7
    if kind == "number":
        return 1.5
    if kind == "boolean":
        return True
    if kind == "array":
        return [{"ortex_tid": 1}]
    raise AssertionError(f"no sample for {schema!r}")


@pytest.fixture(scope="session")
def merged() -> JsonDict:
    return merge_sources(SPECS_DIR)


@pytest.fixture(scope="session")
def spec_operations(merged: JsonDict) -> dict[str, SpecOperation]:
    operations = {}
    for path, item in merged["paths"].items():
        for method, operation in item.items():
            if method in HTTP_METHODS:
                spec = SpecOperation(merged, path, method, operation)
                operations[spec.operation_id] = spec
    return operations


@pytest.fixture(scope="session")
def excluded() -> dict[str, str]:
    return load_config()


def resolve(operation_id: str) -> tuple[type, Callable[..., Any]]:
    """The generated class and unbound method the manifest names for an operation."""
    module_name, class_name, method_name = OPERATIONS[operation_id]
    cls = getattr(importlib.import_module(module_name), class_name)
    return cls, getattr(cls, method_name)


def receiver(client: Ortex, spec: SpecOperation, method_name: str) -> Any:
    """Walk the client to the object that carries the method, following the URL path."""
    segments = [s for s in spec.path[len(API_PREFIX) :].split("/") if s]
    node: Any = client
    if segments[0] == "enterprise":
        node = client.enterprise
        segments = segments[1:]
    if segments[-1] == method_name:
        segments = segments[:-1]
    index = 0
    while index < len(segments):
        if segments[index : index + 2] == ["{namespace}", "{identifier}"]:
            node = node(PLACEHOLDERS["{namespace}"], PLACEHOLDERS["{identifier}"])
            index += 2
        elif segments[index].startswith("{"):
            node = node(PLACEHOLDERS[segments[index]])
            index += 1
        else:
            node = getattr(node, segments[index])
            index += 1
    return node


def hints(method: Callable[..., Any]) -> dict[str, Any]:
    """Resolved annotations of a generated method, including the names imported only for type checking."""
    module = importlib.import_module(method.__module__)
    namespace = {**vars(module), "Ortex": Ortex, "OrtexResponse": OrtexResponse}
    return get_type_hints(method, globalns=namespace)


@pytest.fixture
def client() -> Ortex:
    return Ortex(api_key="k.secret", requests_per_second=1000)
