"""Generate the resource trees under ``src/ortex/_generated/`` from the vendored v11 specs.

The SDK path mirrors the URL path. Every segment of ``[enterprise/]{shape}/.../{endpoint}/``
becomes an attribute or a call, and the operation's verb becomes the method name except that a
lone ``retrieve`` is dropped, so ``stock/{namespace}/{identifier}/short/short_interest/`` is
``client.stock(...).short.short_interest()``. Operation ids supply only the verb; the rest of the
id is not regular enough to build names from.

Usage::

    uv run python -m tools.generate            # write src/ortex/_generated/
    uv run python -m tools.generate --check    # fail if the committed tree differs
"""

from __future__ import annotations

import argparse
import html
import keyword
import re
import subprocess
import sys
import textwrap
import tomllib
from collections import defaultdict
from collections.abc import Iterable, Mapping, Sequence
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

from tools.merge_specs import ALTERNATE_IDS_KEY, merge_sources
from tools.spec_files import HTTP_METHODS, SPECS_DIR, JsonDict

ROOT = Path(__file__).resolve().parent.parent
OUTPUT_DIR = ROOT / "src" / "ortex" / "_generated"
CONFIG_FILE = ROOT / "tools" / "generate.toml"
API_PREFIX = "/api/v11/"
STOCK_PAIR = "{namespace}/{identifier}"
TRANSPORT_PARAMS = frozenset({"format"})
PAGING_PARAMS = ("page", "page_size")
WIDTH = 110
HEADER = '"""Generated from the vendored v11 specs by tools/generate.py. Do not edit; regenerate instead."""'
PAGE_DOC = (
    "The page to fetch, counted from 1: a value below 1 raises ``ValueError``, and ``True`` or ``False`` "
    "``TypeError``, before any request is sent. "
    "The API's default is the first page. ``pages()``, ``all()`` and "
    "``iter_rows()`` on the response continue from the page fetched. Which rows a page holds depends on "
    "``page_size``, so pass the same ``page_size`` with every ``page``: after a first page the client lowered, "
    "that is the lowered value. The TEST trial key always serves the first page."
)
PAGE_SIZE_DOC = (
    "Rows per page. Above the key's maximum the API answers 400. When the walk starts at the first page the client "
    "lowers a larger value to that maximum, once it has read it from whoami; with a ``page`` after the first it sends "
    "the value as given, because lowering it would return different rows. The following pages are reached through "
    "the response, or one at a time with ``page``."
)
KINDS = ("string", "integer", "number", "boolean", "date", "datetime", "object")
BOILERPLATE = (
    "Try it out",
    "Trial key",
    "Get full access",
    "sales@ortex.com",
    "app.ortex.com/apis",
    "<strong>Enterprise API:</strong>",
    "<strong>Retail API:</strong>",
)
PUNCTUATION = {"—": " - ", "–": "-", "…": "...", "‘": "'", "’": "'", "“": '"', "”": '"'}  # noqa: RUF001


class GenerationError(Exception):
    """The specs cannot be turned into the SDK surface without a decision a human must make."""


@dataclass(frozen=True)
class Param:
    """One method parameter, from a query parameter or a request-body property."""

    name: str
    annotation: str
    required: bool
    description: str
    default: object = None
    convert: str | None = None
    location: str = "query"
    choices: tuple[object, ...] | None = None
    kind: str = "string"
    many: bool = False

    @property
    def signature(self) -> str:
        """The parameter as it appears in the ``def`` line."""
        return f"{self.name}: {self.annotation}" if self.required else f"{self.name}: {self.annotation} | None = None"

    @property
    def value(self) -> str:
        """The expression that puts the argument into the request."""
        return f"{self.convert}({self.name})" if self.convert else self.name


@dataclass(frozen=True)
class Operation:
    """One endpoint and where it lands in the tree."""

    operation_id: str
    http_method: str
    path: str
    tree: str
    chain: tuple[str, ...]
    method_name: str
    segment: str
    params: tuple[Param, ...]
    metered: bool
    summary: str
    intro: str
    plans: tuple[str, ...]
    addons: tuple[str, ...]
    rows: tuple[str, ...]
    single_object: bool
    charged_per_page: bool = False
    path_params: tuple[Param, ...] = ()
    alternate_ids: tuple[str, ...] = ()

    @property
    def query(self) -> tuple[Param, ...]:
        """The query parameters."""
        return tuple(p for p in self.params if p.location == "query")

    @property
    def body(self) -> tuple[Param, ...]:
        """The request-body parameters."""
        return tuple(p for p in self.params if p.location == "body")

    @property
    def accessors(self) -> tuple[str | tuple[str, ...], ...]:
        """The way from the client to the object carrying the method.

        A string is an attribute to read; a tuple names the path parameters of a call, in order.
        """
        steps: list[str | tuple[str, ...]] = ["enterprise"] if self.tree == "enterprise" else []
        for segment in self.chain:
            if segment == STOCK_PAIR:
                steps.append(("namespace", "identifier"))
            elif segment.startswith("{"):
                steps.append((segment.strip("{}"),))
            else:
                steps.append(segment)
        return tuple(steps)


@dataclass
class Node:
    """A class in the tree: a shape root, a resource group, an item reached by a call, or the stock handle."""

    tree: str
    chain: tuple[str, ...]
    children: dict[str, Node] = field(default_factory=dict)
    item: Node | None = None
    methods: list[Operation] = field(default_factory=list)

    @property
    def shape(self) -> str:
        """The first URL segment after the tree, which names the module."""
        return self.chain[0]

    @property
    def kind(self) -> str:
        """``root``, ``group``, ``item`` or ``stock``."""
        if len(self.chain) == 1:
            return "root"
        if self.chain[-1] == STOCK_PAIR:
            return "stock"
        return "item" if self.chain[-1].startswith("{") else "group"

    @property
    def class_name(self) -> str:
        """The class name derived from the chain; a path parameter restarts it."""
        if self.chain == ("stock",):
            return "StockSelector"
        parts: list[str] = []
        for segment in self.chain:
            if segment == STOCK_PAIR:
                parts = ["Stock"]
            elif segment.startswith("{"):
                parts = [camel(re.sub(r"_(name|id)$", "", segment.strip("{}")))]
            else:
                parts.append(camel(segment))
        return "".join(parts)

    @property
    def url_prefix(self) -> str:
        """The URL prefix the node's endpoints share, for docstrings."""
        tree = "enterprise/" if self.tree == "enterprise" else ""
        return API_PREFIX + tree + "".join(f"{segment}/" for segment in self.chain)

    @property
    def item_param(self) -> str:
        """The path parameter a call on this node fills in."""
        assert self.item is not None
        return self.item.chain[-1].strip("{}")


# --- reading the spec -------------------------------------------------------------------------


def load_config(path: Path = CONFIG_FILE) -> dict[str, str]:
    """The operation ids deliberately not surfaced, each with its reason."""
    with path.open("rb") as handle:
        config = tomllib.load(handle)
    excluded = config.get("exclude", {})
    for operation_id, reason in excluded.items():
        if not isinstance(reason, str) or not reason.strip():
            raise GenerationError(f"exclusion {operation_id!r} needs a reason")
    return dict(excluded)


def deref(document: JsonDict, value: Any) -> Any:
    """Follow ``$ref`` pointers into ``components``."""
    seen = 0
    while isinstance(value, Mapping) and "$ref" in value:
        target: Any = document
        for part in value["$ref"].lstrip("#/").split("/"):
            target = target[part]
        value = target
        seen += 1
        if seen > 20:
            raise GenerationError(f"$ref chain too deep at {value!r}")
    return value


def derive(path: str, operation_id: str, operations_on_path: int) -> tuple[str, tuple[str, ...], str, str]:
    """Where an endpoint lands: ``(tree, chain, method_name, segment)``.

    The chain is the URL path after the tree prefix with the stock pair collapsed to one marker.
    A lone ``retrieve`` is dropped and the last segment becomes the method; a verb that repeats
    the last segment (``constituents/remove/`` with ``remove``) is collapsed the same way; any
    other verb is the method name on the class the whole path names.
    """
    if not path.startswith(API_PREFIX):
        raise GenerationError(f"{path!r} is not under {API_PREFIX}")
    segments = [s for s in path[len(API_PREFIX) :].split("/") if s]
    tree = "retail"
    if segments and segments[0] == "enterprise":
        tree = "enterprise"
        segments = segments[1:]
    if not segments:
        raise GenerationError(f"{path!r} has no shape segment")
    collapsed: list[str] = []
    index = 0
    while index < len(segments):
        if segments[index : index + 2] == ["{namespace}", "{identifier}"]:
            collapsed.append(STOCK_PAIR)
            index += 2
            continue
        segment = segments[index]
        if segment in ("{namespace}", "{identifier}"):
            raise GenerationError(f"{path!r} uses the stock pair out of order")
        collapsed.append(segment)
        index += 1
    for segment in collapsed:
        name = segment.strip("{}") if segment != STOCK_PAIR else "stock"
        if not name.isidentifier() or keyword.iskeyword(name):
            raise GenerationError(f"path segment {segment!r} of {path!r} is not a Python identifier")
    verb = operation_id.rsplit("_", 1)[-1]
    if not verb.isidentifier() or keyword.iskeyword(verb):
        raise GenerationError(f"verb {verb!r} of {operation_id!r} is not a Python identifier")
    last = collapsed[-1]
    if last.startswith("{"):
        return tree, tuple(collapsed), verb, ""
    if operations_on_path == 1 and verb in ("retrieve", last):
        if len(collapsed) == 1:
            raise GenerationError(
                f"{path!r} is a single segment under the tree, so it has no class to live on; "
                f"exclude {operation_id!r} in {CONFIG_FILE} or give it a hand-written home"
            )
        return tree, tuple(collapsed[:-1]), last, f"{last}/"
    return tree, tuple(collapsed), verb, ""


def q(value: str) -> str:
    """A double-quoted Python string literal, as the formatter wants it."""
    return '"' + value.replace("\\", "\\\\").replace('"', '\\"') + '"'


def camel(segment: str) -> str:
    """``short_interest`` to ``ShortInterest``."""
    return "".join(part[:1].upper() + part[1:] for part in segment.split("_") if part)


HTML_TAG = re.compile(
    r"</?(?:a|b|blockquote|br|code|div|em|h[1-6]|hr|i|img|li|ol|p|pre|script|span|strong|style|sub|sup|table|tbody|td"
    r"|th|thead|tr|u|ul)\b[^<>]*>",
    flags=re.IGNORECASE,
)
"""An HTML tag by name. A placeholder such as ``<country>`` is text and is kept."""

DOC_LINK = re.compile(r"\[([^\]]+)\]\(doc:[^)\s]*\)")
"""A Markdown link to a page of the API documentation by its slug, which resolves nowhere else."""

OPERATION_ID = re.compile(r"[A-Za-z0-9_]+")


def plain(text: str) -> str:
    """Spec prose for a docstring: entities decoded, tags removed, punctuation normalized, whitespace collapsed.

    A link to a page of the API documentation keeps its text and loses its target.

    Every piece of prose that comes from a spec passes through here before it is written into
    source, so it can neither close the docstring it lands in nor carry markup into the built
    pages. A value, such as a member of an enumeration, is not prose: it is written exactly, as
    a literal.
    """
    text = DOC_LINK.sub(r"\1", HTML_TAG.sub("", html.unescape(text)))
    for source, target in PUNCTUATION.items():
        text = text.replace(source, target)
    text = text.replace('"""', "'''").replace("\\", "/")
    return re.sub(r"\s+", " ", text).strip()


LIST_ITEM = re.compile(r"^\s*(?:[-*+]|\d+[.)])\s+")
"""A Markdown list item: a bullet, or a number followed by a period or parenthesis."""

EXAMPLE_REFERENCE = re.compile(r"\bfrom the examples\b", flags=re.IGNORECASE)
"""Parameter text that points at the spec's examples, which a docstring has to show for it to make sense."""


def lines_of(text: str) -> str:
    """Spec prose for an argument: each paragraph and each Markdown list item on a line of its own.

    Every line passes through ``plain``, so the result is as safe to write into source as its
    output; only the line breaks between paragraphs and list items survive.
    """
    blocks: list[list[str]] = []
    current: list[str] = []
    for raw in text.splitlines():
        if not raw.strip():
            if current:
                blocks.append(current)
            current = []
        elif LIST_ITEM.match(raw):
            if current:
                blocks.append(current)
            current = ["- " + LIST_ITEM.sub("", raw, count=1)]
        else:
            current.append(raw)
    if current:
        blocks.append(current)
    lines = []
    for block in blocks:
        item = block[0].startswith("- ")
        line = plain(" ".join([block[0][2:] if item else block[0], *block[1:]]))
        if line:
            lines.append(("- " if item else "") + line)
    return "\n".join(lines)


def example_values(parameter: Mapping[str, Any]) -> list[str]:
    """The example values a parameter declares, in the spec's order."""
    examples = parameter.get("examples")
    if isinstance(examples, Mapping):
        values = [example.get("value") for example in examples.values() if isinstance(example, Mapping)]
    elif "example" in parameter:
        values = [parameter["example"]]
    else:
        values = []
    return [plain(str(value)).replace("`", "'") for value in values if value is not None]


def argument_text(parameter: Mapping[str, Any]) -> str:
    """A parameter's description, with its examples when the text tells the reader to pick from them."""
    text = lines_of(parameter.get("description") or "")
    values = example_values(parameter)
    if values and EXAMPLE_REFERENCE.search(text):
        text += " Examples: " + ", ".join(f"``{value}``" for value in values) + "."
    return text


def sentence(text: str) -> str:
    """A one-line summary that ends with a period."""
    text = plain(text)
    return text if text.endswith((".", "!", "?")) else text + "."


def intro(description: str) -> str:
    """The paragraphs of an endpoint description before its first heading, as plain text.

    The plan badges, the sign-up boilerplate and the pointer to the same data on the other API are
    dropped; lists keep one line per item.
    """
    body = description.split("<h3", 1)[0]
    body = re.sub(r"<span[^>]*>.*?</span>", "", body, flags=re.S)
    body = re.sub(r"<img[^>]*>", "", body)
    paragraphs: list[str] = []
    for raw in re.split(r"</?p>|</?ul>", body):
        chunk = raw.strip()
        if not chunk or any(marker in chunk for marker in BOILERPLATE):
            continue
        items = [item for item in re.split(r"<li>", chunk) if item.strip()]
        lines = []
        for position, item in enumerate(items):
            text = re.sub(r"<code>(.*?)</code>", r"``\1``", item, flags=re.S)
            text = re.sub(r"<br\s*/?>", " ", text)
            text = plain(text)
            if text:
                lines.append(("- " if len(items) > 1 or position > 0 or chunk.startswith("<li>") else "") + text)
        if lines:
            paragraphs.append("\n".join(lines))
    return "\n\n".join(paragraphs)


def python_type(schema: Mapping[str, Any], name: str) -> tuple[str, str | None]:
    """The annotation and the converter for a parameter schema."""
    if "enum" in schema:
        values = ", ".join(repr(value) for value in schema["enum"])
        return f"Literal[{values}]", None
    kind = schema.get("type")
    form = schema.get("format")
    if kind == "string" and form == "date":
        return "DateLike", "date_param"
    if kind == "string" and form == "date-time":
        return "DateTimeLike", "datetime_param"
    if kind == "string":
        return "str", None
    if kind == "integer":
        return "int", None
    if kind == "number":
        return "float", None
    if kind == "boolean":
        return "bool", None
    if kind == "array":
        items = schema.get("items", {})
        if (isinstance(items, Mapping) and items.get("type") == "object") or "$ref" in items:
            return "Sequence[dict[str, Any]]", "list"
        inner, _ = python_type(items, name)
        return f"Sequence[{inner}]", "list"
    if kind == "object":
        return "dict[str, Any]", None
    raise GenerationError(f"parameter {name!r}: unsupported schema {dict(schema)!r}")


ENUM_KINDS = {str: "string", bool: "boolean", int: "integer", float: "number"}


def kind_of(schema: Mapping[str, Any], name: str) -> tuple[str, bool]:
    """The kind of value a parameter takes, one of ``KINDS``, and whether it takes a sequence of them.

    It says in a closed vocabulary what ``python_type`` says as an annotation, so the two are
    read from the same schema fields in the same order.
    """
    if "enum" in schema:
        kinds = {ENUM_KINDS.get(type(value)) for value in schema["enum"]}
        if len(kinds) != 1 or None in kinds:
            raise GenerationError(f"parameter {name!r}: the enumeration {schema['enum']!r} mixes kinds of value")
        return str(kinds.pop()), False
    kind = schema.get("type")
    form = schema.get("format")
    if kind == "string":
        return {"date": "date", "date-time": "datetime"}.get(str(form), "string"), False
    if kind in ("integer", "number", "boolean", "object"):
        return kind, False
    if kind == "array":
        items = schema.get("items", {})
        if "$ref" in items:
            return "object", True
        inner, many = kind_of(items, name)
        if many:
            raise GenerationError(f"parameter {name!r}: a sequence of sequences has no kind")
        return inner, True
    raise GenerationError(f"parameter {name!r}: unsupported schema {dict(schema)!r}")


def choices_of(schema: Mapping[str, Any]) -> tuple[object, ...] | None:
    """The values a parameter may take: its ``enum``, or the ``enum`` of its items when it is an array."""
    if "enum" in schema:
        return tuple(schema["enum"])
    items = schema.get("items")
    if schema.get("type") == "array" and isinstance(items, Mapping) and "enum" in items:
        return tuple(items["enum"])
    return None


def literal(value: object) -> str:
    """A spec default as the API spells it."""
    if isinstance(value, bool):
        return "true" if value else "false"
    return plain(str(value))


def read_params(document: JsonDict, operation: JsonDict) -> list[Param]:
    """The method parameters of an operation: query parameters, then request-body properties."""
    params: list[Param] = []
    for raw in operation.get("parameters", []):
        parameter = deref(document, raw)
        if parameter.get("in") != "query" or parameter["name"] in TRANSPORT_PARAMS:
            continue
        name = parameter["name"]
        if not name.isidentifier() or keyword.iskeyword(name):
            raise GenerationError(f"parameter {name!r} of {operation['operationId']} is not a Python identifier")
        schema = deref(document, parameter.get("schema", {}))
        annotation, convert = python_type(schema, name)
        kind, many = kind_of(schema, name)
        params.append(
            Param(
                name=name,
                annotation=annotation,
                required=bool(parameter.get("required")),
                description=argument_text(parameter),
                default=schema.get("default"),
                convert=convert,
                choices=choices_of(schema),
                kind=kind,
                many=many,
            )
        )
    body = deref(document, operation.get("requestBody"))
    if body:
        content = body.get("content", {})
        if "application/json" not in content:
            raise GenerationError(f"{operation['operationId']} has a request body without application/json")
        schema = deref(document, content["application/json"]["schema"])
        required = set(schema.get("required", [])) if body.get("required") else set()
        for name, raw_property in schema.get("properties", {}).items():
            prop = deref(document, raw_property)
            if not name.isidentifier() or keyword.iskeyword(name):
                raise GenerationError(
                    f"body property {name!r} of {operation['operationId']} is not a Python identifier"
                )
            annotation, convert = python_type(prop, name)
            kind, many = kind_of(prop, name)
            params.append(
                Param(
                    name=name,
                    annotation=annotation,
                    required=name in required,
                    description=argument_text(prop),
                    default=prop.get("default"),
                    convert=convert,
                    location="body",
                    choices=choices_of(prop),
                    kind=kind,
                    many=many,
                )
            )
    names = [p.name for p in params]
    if len(set(names)) != len(names):
        raise GenerationError(f"{operation['operationId']} declares a parameter twice: {names}")
    params.sort(key=lambda p: (not p.required, PAGING_PARAMS.index(p.name) + 1 if p.name in PAGING_PARAMS else 0))
    return params


PATH_PARAMETER = re.compile(r"\{([^{}]+)\}")


def read_path_params(document: JsonDict, path: str, operation: JsonDict) -> tuple[Param, ...]:
    """The path parameters of an operation, in the order the path template names them.

    The template decides which there are; the spec's declaration of each, when it has one, adds
    the description, the enumeration and the default. A declaration the template does not name
    is an inconsistency in the spec.
    """
    declared: dict[str, Mapping[str, Any]] = {}
    for raw in operation.get("parameters", []):
        parameter = deref(document, raw)
        if parameter.get("in") == "path":
            declared[parameter["name"]] = parameter
    names = PATH_PARAMETER.findall(path)
    stray = sorted(set(declared) - set(names))
    if stray:
        raise GenerationError(f"{operation['operationId']} declares path parameters {stray} that {path!r} lacks")
    params = []
    for name in names:
        parameter = declared.get(name, {})
        schema = deref(document, parameter.get("schema", {})) or {}
        params.append(
            Param(
                name=name,
                annotation="str",
                required=True,
                description=argument_text(parameter),
                default=schema.get("default"),
                location="path",
                choices=choices_of(schema),
            )
        )
    return tuple(params)


def read_rows(document: JsonDict, operation: JsonDict) -> tuple[tuple[str, ...], bool]:
    """The row field names of the success response, and whether ``data`` is one object."""
    for status in ("200", "201"):
        response = deref(document, operation.get("responses", {}).get(status))
        if not response:
            continue
        schema = deref(document, response.get("content", {}).get("application/json", {}).get("schema", {}))
        data = deref(document, schema.get("properties", {}).get("data", {}))
        if data.get("type") == "array":
            items = deref(document, data.get("items", {}))
            return tuple(plain(str(name)) for name in items.get("properties", {})), False
        if data:
            return tuple(plain(str(name)) for name in data.get("properties", {})), True
    return (), False


def read_operations(document: JsonDict, excluded: Mapping[str, str]) -> list[Operation]:
    """Every operation in the merged document that is not excluded, placed in the tree."""
    operations: list[Operation] = []
    seen_ids: set[str] = set()
    for path, item in document["paths"].items():
        methods = [m for m in item if m in HTTP_METHODS]
        for http_method in methods:
            operation = item[http_method]
            operation_id = operation["operationId"]
            alternate_ids = tuple(sorted(operation.get(ALTERNATE_IDS_KEY, {}).values()))
            for written in (operation_id, *alternate_ids):
                if not isinstance(written, str) or not OPERATION_ID.fullmatch(written):
                    raise GenerationError(
                        f"operation id {written!r} on {path!r} is not letters, digits and underscores"
                    )
            seen_ids.add(operation_id)
            if operation_id in excluded:
                continue
            tree, chain, method_name, segment = derive(path, operation_id, len(methods))
            credits = operation.get("x-ortex-credits", {})
            rows, single_object = read_rows(document, operation)
            operations.append(
                Operation(
                    operation_id=operation_id,
                    http_method=http_method.upper(),
                    path=path,
                    tree=tree,
                    chain=chain,
                    method_name=method_name,
                    segment=segment,
                    params=tuple(read_params(document, operation)),
                    metered=bool(credits.get("charged", True)),
                    summary=sentence(operation.get("summary") or method_name.replace("_", " ")),
                    intro=intro(operation.get("description") or ""),
                    plans=tuple(plain(str(plan)) for plan in operation.get("x-ortex-plans", [])),
                    addons=tuple(plain(str(addon)) for addon in operation.get("x-ortex-addons", [])),
                    rows=rows,
                    single_object=single_object,
                    charged_per_page=credits.get("chargedPer") == "page",
                    path_params=read_path_params(document, path, operation),
                    alternate_ids=alternate_ids,
                )
            )
    stale = sorted(set(excluded) - seen_ids)
    if stale:
        raise GenerationError(f"excluded operations not in the specs: {stale}")
    return operations


def exclusions(document: JsonDict, operations: Sequence[Operation], excluded: Mapping[str, str]) -> dict[str, str]:
    """Every operation id of the specs that has no entry in the index, with the reason.

    That is the exclusion list, and every second id a shared endpoint carries. Where two of the
    specs publish one URL under two ids, the merge keeps one and records the other; the other is
    listed here, pointing at the one kept, so that every id the specs publish is accounted for.
    """
    reasons = dict(excluded)
    aliases: dict[str, str] = {}
    for operation in operations:
        for alias in operation.alternate_ids:
            aliases[alias] = f"The same endpoint as {operation.operation_id}, which has the method."
    for item in document["paths"].values():
        for http_method in item:
            if http_method in HTTP_METHODS and item[http_method]["operationId"] in excluded:
                kept = item[http_method]["operationId"]
                for alias in item[http_method].get(ALTERNATE_IDS_KEY, {}).values():
                    aliases[alias] = f"The same endpoint as {kept}. {excluded[kept]}"
    clash = sorted(set(aliases) & (set(reasons) | {operation.operation_id for operation in operations}))
    if clash:
        raise GenerationError(f"operation ids published for two different endpoints: {clash}")
    return {**reasons, **aliases}


def build_tree(operations: Iterable[Operation]) -> dict[tuple[str, tuple[str, ...]], Node]:
    """Group operations into nodes keyed by ``(tree, chain)``, creating every ancestor."""
    nodes: dict[tuple[str, tuple[str, ...]], Node] = {}

    def node_for(tree: str, chain: tuple[str, ...]) -> Node:
        key = (tree, chain)
        if key not in nodes:
            nodes[key] = Node(tree=tree, chain=chain)
            if len(chain) > 1:
                parent = node_for(tree, chain[:-1])
                if chain[-1].startswith("{"):
                    if parent.item is not None and parent.item is not nodes[key]:
                        raise GenerationError(f"{parent.class_name} has two path parameters")
                    parent.item = nodes[key]
                else:
                    parent.children[chain[-1]] = nodes[key]
        return nodes[key]

    for operation in sorted(operations, key=lambda o: (o.tree, o.chain, o.method_name)):
        node_for(operation.tree, operation.chain).methods.append(operation)
    for node in nodes.values():
        names = [m.method_name for m in node.methods] + list(node.children)
        if len(set(names)) != len(names):
            raise GenerationError(f"{node.tree} {node.class_name}: name clash among {sorted(names)}")
        if node.chain[-1] == STOCK_PAIR and node.methods:
            raise GenerationError(f"{node.class_name} has methods directly on the stock pair")
    return nodes


# --- writing Python ---------------------------------------------------------------------------


def wrap(text: str, indent: int, first_indent: int | None = None) -> list[str]:
    """Wrap one paragraph to the docstring width, keeping list items on their own lines.

    A dash between words stays on the line of the word before it, so a wrapped line never starts
    with ``- `` and looks like a list item it is not.
    """
    lines: list[str] = []
    for line in text.split("\n"):
        prefix = " " * indent
        item = line.startswith("- ")
        subsequent = prefix + ("  " if item else "")
        initial = " " * (indent if first_indent is None else first_indent)
        marker, body = ("- ", line[2:]) if item else ("", line)
        wrapped = textwrap.wrap(
            marker + body.replace(" - ", "\0- "),
            width=WIDTH,
            initial_indent=initial,
            subsequent_indent=subsequent,
            break_long_words=False,
            break_on_hyphens=False,
        )
        lines.extend([part.replace("\0", " ") for part in wrapped] or [initial.rstrip()])
        first_indent = None
    return lines


def charged_per_page(operation: Operation) -> bool:
    """Whether every page fetched is charged, which takes a charged operation that answers with rows."""
    return operation.metered and operation.charged_per_page and not operation.single_object


def charge(operation: Operation) -> str:
    """Whether a call is charged, as one sentence."""
    if not operation.metered:
        return "Not charged."
    if charged_per_page(operation):
        return "Charged per page."
    return "Charged."


def param_description(param: Param) -> str:
    """What a parameter does, with the API's default when the spec's own text does not give it."""
    if param.name == "page":
        return PAGE_DOC
    if param.name == "page_size":
        return PAGE_SIZE_DOC
    description = param.description or "As documented for the endpoint."
    if param.default is not None and "default" not in description.lower():
        description += f" The API's default is ``{literal(param.default)}``."
    return description


def method_docstring(operation: Operation) -> list[str]:
    """The docstring lines of a generated method, indented for a method body."""
    lines = [f'        """{operation.summary}']
    if operation.intro:
        for paragraph in operation.intro.split("\n\n"):
            lines.append("")
            lines.extend(wrap(paragraph, 8))
    plans = ", ".join(operation.plans)
    endpoint = f"``{operation.http_method} {operation.path}``. {charge(operation)}"
    endpoint += f" Plans: {plans}." if plans else ""
    for addon in operation.addons:
        endpoint += f" Requires the {addon} add-on."
    lines.append("")
    lines.extend(wrap(endpoint, 8))
    if operation.params:
        lines.append("")
        lines.append("        Args:")
        for param in operation.params:
            lines.extend(wrap(f"{param.name}: {param_description(param)}", 16, first_indent=12))
    lines.append("")
    lines.append("        Returns:")
    if operation.rows:
        fields = ", ".join(f"``{name}``" for name in operation.rows)
        shape = "whose ``data`` is one object with" if operation.single_object else "whose rows carry"
        lines.extend(wrap(f"An ``OrtexResponse`` {shape} {fields}.", 12))
    else:
        lines.append("            An ``OrtexResponse`` over the envelope.")
    lines.append('        """')
    return lines


def method_source(operation: Operation) -> list[str]:
    """One generated method."""
    lines: list[str] = []
    if operation.params:
        lines.append(f"    def {operation.method_name}(")
        lines.append("        self,")
        lines.append("        *,")
        lines.extend(f"        {param.signature}," for param in operation.params)
        lines.append("    ) -> OrtexResponse:")
    else:
        lines.append(f"    def {operation.method_name}(self) -> OrtexResponse:")
    lines.extend(method_docstring(operation))
    call_args = [q(operation.http_method), q(operation.segment)]
    blocks: list[tuple[str, tuple[Param, ...]]] = [("params", operation.query), ("json", operation.body)]
    exploded = [(keyword_, params) for keyword_, params in blocks if params]
    trailer = ", metered=False" if not operation.metered else ""
    if not exploded:
        lines.append(f"        return self._call({', '.join(call_args)}{trailer})")
        return lines
    lines.append("        return self._call(")
    lines.extend(f"            {arg}," for arg in call_args)
    for keyword_, params in exploded:
        lines.append(f"            {keyword_}={{")
        lines.extend(f'                "{param.name}": {param.value},' for param in params)
        lines.append("            },")
    if trailer:
        lines.append("            metered=False,")
    lines.append("        )")
    return lines


def class_source(node: Node) -> list[str]:
    """One generated class with its properties, call and methods."""
    lines: list[str] = []
    if node.kind == "stock":
        lines.append(f"class {node.class_name}(StockHandle):")
        lines.append(f'    """An instrument on the {node.tree} stock tree, with its resource groups."""')
        lines.append("")
        lines.append("    __slots__ = ()")
    else:
        lines.append(f"class {node.class_name}(Resource):")
        lines.append(f'    """``{node.url_prefix}``."""')
    if node.kind == "root":
        lines.append("")
        lines.append("    def __init__(self, client: Ortex) -> None:")
        lines.append(f"        super().__init__(client, {q(node.url_prefix[len(API_PREFIX) :])})")
    for name, child in sorted(node.children.items()):
        lines.append("")
        lines.append("    @property")
        lines.append(f"    def {name}(self) -> {child.class_name}:")
        lines.append(f'        """The ``{name}`` endpoints.')
        lines.append("")
        lines.extend(wrap(f"``{child.url_prefix}``.", 8))
        lines.append('        """')
        base = "self.path" if node.kind == "stock" else "self._path"
        lines.append(f"        return {child.class_name}(self._client, {base} + {q(name + '/')})")
    if node.item is not None:
        parameter = node.item_param
        lines.append("")
        lines.append(f"    def __call__(self, {parameter}: str) -> {node.item.class_name}:")
        lines.append(f'        """The ``{node.item.url_prefix}`` endpoints for one ``{parameter}``."""')
        lines.append(f"        return {node.item.class_name}(self._client, self._child({q(parameter)}, {parameter}))")
    for operation in sorted(node.methods, key=lambda o: o.method_name):
        lines.append("")
        lines.extend(method_source(operation))
    return lines


def selector_source(node: Node) -> list[str]:
    """The stock selector of a tree: the core selector bound to this tree's handle class."""
    handle = node.item.class_name if node.item is not None else "Stock"
    attribute = "client.enterprise.stock" if node.tree == "enterprise" else "client.stock"
    return [
        f"class StockSelector(_StockSelector[{handle}]):",
        f'    """``{attribute}``: names an instrument on the {node.tree} tree."""',
        "",
        f"    handle_type = {handle}",
    ]


def module_source(tree: str, shape: str, nodes: list[Node]) -> str:
    """One module: every class of one shape in one tree, in chain order."""
    bodies: list[list[str]] = []
    for node in sorted(nodes, key=lambda n: (len(n.chain), n.chain)):
        if node.chain == ("stock",):
            continue
        bodies.append(class_source(node))
    stock_root = next((n for n in nodes if n.chain == ("stock",)), None)
    if stock_root is not None:
        bodies.append(selector_source(stock_root))
    text = "\n\n\n".join("\n".join(body) for body in bodies)
    imports = _imports(text, stock=stock_root is not None)
    return f"{HEADER}\n\n{imports}\n\n\n{text}\n"


def _imports(text: str, *, stock: bool) -> str:
    typing_names = ["TYPE_CHECKING"] + [
        name for name in ("Any", "Literal") if f"{name}[" in text or f", {name}]" in text
    ]
    lines = ["from __future__ import annotations", ""]
    if "Sequence[" in text:
        lines.append("from collections.abc import Sequence")
    lines.append(f"from typing import {', '.join(typing_names)}")
    lines.append("")
    if stock:
        lines.append("from ortex._core.instrument import StockHandle")
        lines.append("from ortex._core.instrument import StockSelector as _StockSelector")
    params = [name for name in ("DateLike", "DateTimeLike") if f": {name}" in text]
    params += [name for name in ("date_param", "datetime_param") if f"{name}(" in text]
    if params:
        lines.append(f"from ortex._core.params import {', '.join(params)}")
    if "(Resource)" in text:
        lines.append("from ortex._core.resource import Resource")
    lines.append("")
    lines.append("if TYPE_CHECKING:")
    if "client: Ortex" in text:
        lines.append("    from ortex._core.client import Ortex")
    lines.append("    from ortex._core.response import OrtexResponse")
    return "\n".join(lines)


def package_source(tree: str, roots: list[Node]) -> str:
    """The package ``__init__``: exports for the retail tree, the ``Enterprise`` container for the other."""
    exports: list[tuple[str, str]] = []
    for root in sorted(roots, key=lambda n: n.shape):
        exports.append((root.shape, root.class_name))
    lines = [HEADER, "", "from __future__ import annotations", ""]
    if tree == "enterprise":
        lines.append("from typing import TYPE_CHECKING")
        lines.append("")
    lines.extend(f"from ortex._generated.{tree}.{shape} import {name}" for shape, name in exports)
    if tree == "enterprise":
        lines.append("")
        lines.append("if TYPE_CHECKING:")
        lines.append("    from ortex._core.client import Ortex")
        lines.append("")
        lines.append("")
        lines.append("class Enterprise:")
        lines.append(
            '    """``client.enterprise``: the enterprise tree. Most stock timeseries endpoints need both dates."""'
        )
        lines.append("")
        lines.append("    def __init__(self, client: Ortex) -> None:")
        for shape, name in exports:
            argument = "client, enterprise=True" if shape == "stock" else "client"
            lines.append(f"        self.{shape} = {name}({argument})")
        lines.append("")
        lines.append("    def __repr__(self) -> str:")
        lines.append('        return "<Enterprise client.enterprise>"')
        lines.append("")
        lines.append("")
        lines.append("__all__ = [")
        lines.extend(f'    "{name}",' for name in sorted([n for _, n in exports] + ["Enterprise"]))
        lines.append("]")
    else:
        lines.append("")
        lines.append("__all__ = [")
        lines.extend(f'    "{name}",' for _, name in sorted(exports, key=lambda e: e[1]))
        lines.append("]")
    return "\n".join(lines) + "\n"


def manifest_source(operations: Iterable[Operation], nodes: Mapping[tuple[str, tuple[str, ...]], Node]) -> str:
    """``manifest.py``: operation id to ``(module, class, method)`` for the guard tests."""
    lines = [HEADER, "", "OPERATIONS: dict[str, tuple[str, str, str]] = {"]
    for operation in sorted(operations, key=lambda o: o.operation_id):
        node = nodes[(operation.tree, operation.chain)]
        module = f"ortex._generated.{operation.tree}.{node.shape}"
        lines.append(f'    "{operation.operation_id}": (')
        lines.append(f'        "{module}",')
        lines.append(f'        "{node.class_name}",')
        lines.append(f'        "{operation.method_name}",')
        lines.append("    ),")
    lines.append("}")
    return "\n".join(lines) + "\n"


SCALARS = (str, int, float, bool)
INDEX_TYPES = """\
from typing import Literal

Scalar = str | int | float | bool
Kind = Literal["string", "integer", "number", "boolean", "date", "datetime", "object"]
ParameterRecord = tuple[
    str, Literal["path", "query", "body"], bool, str, Kind, bool, tuple[Scalar, ...] | None, Scalar | None, int
]
OperationRecord = tuple[
    str,
    str,
    str,
    Literal["retail", "enterprise"],
    str,
    str,
    tuple[ParameterRecord, ...],
    tuple[str, ...],
    tuple[str, ...],
    bool,
    bool,
    tuple[str | tuple[str, ...], ...],
    str,
]"""


def text(value: str) -> str:
    """A string literal, written as adjacent pieces when it is too long for one line.

    The pieces are broken after a line break and at spaces, and read back as exactly the value:
    no character is added, dropped or replaced.
    """
    pieces = [
        piece
        for line in value.splitlines(keepends=True)
        for piece in textwrap.wrap(
            line,
            width=WIDTH - 30,
            drop_whitespace=False,
            break_long_words=False,
            expand_tabs=False,
            replace_whitespace=False,
        )
    ] or [""]
    if "".join(pieces) != value:
        raise GenerationError(f"{value!r} cannot be written in pieces that read back whole")
    return " ".join(repr(piece) for piece in pieces)


def scalar(value: object, where: str) -> str:
    """A spec value as a Python literal, refused when it is not a string, a number or a boolean.

    A string is written exactly as the spec has it, the way the method's ``Literal`` annotation
    writes it, so the index and the signature cannot name two different values.
    """
    if value is not None and not isinstance(value, SCALARS):
        raise GenerationError(f"{where}: {value!r} is not a string, a number or a boolean")
    return text(value) if isinstance(value, str) else repr(value)


def parameter_record(operation: Operation, param: Param, descriptions: Mapping[str, int]) -> str:
    """One parameter of the operation index, in the order of the fields of ``ortex.Parameter``.

    The last field is the position of the description in ``DESCRIPTIONS``: most descriptions are
    shared by hundreds of parameters, and writing each once keeps the file a tenth of the size.
    """
    where = f"parameter {param.name!r} of {operation.operation_id}"
    choices = "None"
    if param.choices is not None:
        choices = "(" + "".join(f"{scalar(value, where)}, " for value in param.choices) + ")"
    fields = [
        repr(param.name),
        repr(param.location),
        repr(param.required),
        text(param.annotation),
        repr(param.kind),
        repr(param.many),
        choices,
        scalar(param.default, where),
        repr(descriptions[param_description(param)]),
    ]
    return f"({', '.join(fields)})"


def index_source(operations: Iterable[Operation], excluded: Mapping[str, str]) -> str:
    """``index.py``: every operation as plain data, and the operations left out with the reason for each.

    ``ortex.OPERATIONS`` and ``ortex.EXCLUDED_OPERATIONS`` are built from it, and ``Ortex.method``
    walks the last two fields of a record, the accessors and the method name, to reach the method.
    Path parameters come first in path order, then the query parameters, then the body's, each in
    the order of the method's signature. ``excluded`` is what ``exclusions`` returns.
    """
    ordered = sorted(operations, key=lambda o: o.operation_id)
    wording = sorted({param_description(param) for o in ordered for param in (*o.path_params, *o.query, *o.body)})
    descriptions = {description: position for position, description in enumerate(wording)}
    lines = [HEADER, "", INDEX_TYPES, "", "DESCRIPTIONS: tuple[str, ...] = ("]
    lines.extend(f"    {text(description)}," for description in wording)
    lines.extend([")", "", "OPERATIONS: tuple[OperationRecord, ...] = ("])
    for operation in ordered:
        params = (*operation.path_params, *operation.query, *operation.body)
        lines.append("    (")
        lines.append(f"        {operation.operation_id!r},")
        lines.append(f"        {operation.http_method!r},")
        lines.append(f"        {operation.path!r},")
        lines.append(f"        {operation.tree!r},")
        lines.append(f"        {text(operation.summary)},")
        lines.append(f"        {text(operation.intro)},")
        lines.append("        (")
        lines.extend(f"            {parameter_record(operation, param, descriptions)}," for param in params)
        lines.append("        ),")
        lines.append(f"        {operation.plans!r},")
        lines.append(f"        {operation.addons!r},")
        lines.append(f"        {operation.metered!r},")
        lines.append(f"        {charged_per_page(operation)!r},")
        lines.append(f"        {operation.accessors!r},")
        lines.append(f"        {operation.method_name!r},")
        lines.append("    ),")
    lines.append(")")
    lines.append("")
    lines.append("EXCLUDED: dict[str, str] = {")
    lines.extend(f"    {operation_id!r}: {text(plain(reason))}," for operation_id, reason in sorted(excluded.items()))
    lines.append("}")
    return "\n".join(lines) + "\n"


def render(document: JsonDict, excluded: Mapping[str, str]) -> dict[str, str]:
    """Every generated file, keyed by its path relative to the output directory."""
    operations = read_operations(document, excluded)
    nodes = build_tree(operations)
    by_module: dict[tuple[str, str], list[Node]] = defaultdict(list)
    for node in nodes.values():
        by_module[(node.tree, node.shape)].append(node)
    files: dict[str, str] = {"__init__.py": HEADER + "\n"}
    for (tree, shape), shape_nodes in sorted(by_module.items()):
        files[f"{tree}/{shape}.py"] = module_source(tree, shape, shape_nodes)
    for tree in sorted({tree for tree, _ in by_module}):
        roots = [node for node in nodes.values() if node.tree == tree and node.kind == "root"]
        files[f"{tree}/__init__.py"] = package_source(tree, roots)
    files["manifest.py"] = manifest_source(operations, nodes)
    files["index.py"] = index_source(operations, exclusions(document, operations, excluded))
    return {name: formatted(content, name) for name, content in files.items()}


def formatted(source: str, name: str) -> str:
    """Run the project's formatter over generated source so the committed tree is canonical.

    Runs from the repository root, where ruff finds the project's settings, so the result does
    not depend on the directory the generator was started in.
    """
    command = [sys.executable, "-m", "ruff", "format", "--stdin-filename", name, "-"]
    try:
        result = subprocess.run(
            command, input=source, capture_output=True, text=True, encoding="utf-8", check=False, cwd=ROOT
        )
    except FileNotFoundError as error:
        raise GenerationError(f"ruff is needed to format generated code: {error}") from error
    if result.returncode != 0:
        raise GenerationError(f"ruff format failed on {name}: {result.stderr.strip()}")
    return result.stdout


def existing_files(directory: Path) -> dict[str, str]:
    """The ``.py`` files currently under the output directory."""
    if not directory.exists():
        return {}
    return {
        str(path.relative_to(directory)).replace("\\", "/"): path.read_text(encoding="utf-8")
        for path in sorted(directory.rglob("*.py"))
        if "__pycache__" not in path.parts
    }


def drift(generated: Mapping[str, str], committed: Mapping[str, str]) -> list[str]:
    """Human-readable differences between what would be written and what is on disk."""
    problems = []
    for name in sorted(set(generated) | set(committed)):
        if name not in committed:
            problems.append(f"missing: {name}")
        elif name not in generated:
            problems.append(f"stray: {name}")
        elif generated[name] != committed[name]:
            problems.append(f"differs: {name}")
    return problems


def write(generated: Mapping[str, str], directory: Path) -> None:
    """Replace the output directory's ``.py`` files with the generated set."""
    for name in existing_files(directory):
        if name not in generated:
            (directory / name).unlink()
    for name, content in generated.items():
        target = directory / name
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(content, encoding="utf-8", newline="\n")


def main(argv: list[str] | None = None) -> int:
    """Command-line entry point."""
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--check", action="store_true", help="fail if the committed tree differs from the specs")
    parser.add_argument("--specs", type=Path, default=SPECS_DIR, help="directory of vendored specs")
    parser.add_argument("--out", type=Path, default=OUTPUT_DIR, help="directory to write")
    parser.add_argument("--config", type=Path, default=CONFIG_FILE, help="exclusion list")
    args = parser.parse_args(argv)
    try:
        generated = render(merge_sources(args.specs), load_config(args.config))
    except GenerationError as error:
        print(f"generate: {error}", file=sys.stderr)
        return 2
    if args.check:
        problems = drift(generated, existing_files(args.out))
        for problem in problems:
            print(problem, file=sys.stderr)
        if problems:
            print(f"{args.out} is out of date; run `uv run python -m tools.generate`", file=sys.stderr)
            return 1
        print(f"{args.out} matches the specs ({len(generated)} files)")
        return 0
    write(generated, args.out)
    print(f"wrote {len(generated)} files to {args.out}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
