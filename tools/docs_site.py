"""Render the SDK documentation for docs.ortex.com, and the Python sample of every endpoint.

docs.ortex.com is published from a Git repository of Markdown pages. This tool writes the
``Python SDK`` guide category of that repository from three sources, so none of it is typed
twice:

- the guide pages under ``docs/guide/``, with their links turned into site links;
- the docstrings of the public classes, as the client, response and exception reference;
- the vendored v11 specs, as one entry per generated method that links to its endpoint page.

It also writes ``sdk-samples.json``: the SDK call for every operation id, which the API
repository attaches to each endpoint page as its Python sample.

Usage::

    uv run python -m tools.docs_site --out ../readme            # write the pages into a checkout
    uv run python -m tools.docs_site --out ../readme --check    # fail if that checkout differs
    uv run python -m tools.docs_site --samples sdk-samples.json # write the samples file
    uv run python -m tools.docs_site                            # render and validate only
"""

from __future__ import annotations

import argparse
import dataclasses
import inspect
import json
import re
import sys
from collections.abc import Callable, Iterable, Mapping, Sequence
from dataclasses import dataclass
from pathlib import Path
from typing import Any

import ortex
from ortex._core import errors
from tools.generate import (
    ROOT,
    STOCK_PAIR,
    GenerationError,
    Operation,
    Param,
    build_tree,
    charge,
    deref,
    load_config,
    param_description,
    read_operations,
)
from tools.merge_specs import merge_sources
from tools.spec_files import HTTP_METHODS, SPECS_DIR, JsonDict

SITE = "https://docs.ortex.com"
ENTERPRISE_VERSION = "v1.1-enterprise"
GUIDE_DIR = ROOT / "docs" / "guide"
CATEGORY = "docs/Python SDK"
REFERENCE = "python-sdk-reference"
LANDING_PAGE = "reference/ORTEX TOOLS/python-sdk.md"
SAMPLES_FILE = "sdk-samples.json"
INSTALL = "pip install ortex"
PRODUCT = "Python SDK"
WIDTH = 100

GUIDES: tuple[tuple[str, str, str | None], ...] = (
    ("index.md", "python-sdk-quickstart", "Quickstart"),
    ("client.md", "python-sdk-client", None),
    ("instruments.md", "python-sdk-instruments", None),
    ("endpoints.md", "python-sdk-endpoints", None),
    ("responses.md", "python-sdk-responses", None),
    ("operations.md", "python-sdk-operations", None),
    ("errors.md", "python-sdk-errors", None),
    ("cookbook.md", "python-sdk-cookbook", None),
    ("migration.md", "python-sdk-migration", None),
)
"""Each guide page: its file under ``docs/guide/``, its slug on the site, and a title override."""

SHAPE_TITLES = {
    "stock": "Stock",
    "bulk": "Bulk",
    "market": "Market",
    "reference": "Reference",
    "universes": "Universes",
    "logos": "Logos",
}
SHAPE_ORDER = tuple(SHAPE_TITLES)

SAMPLE_STOCK = ("NASDAQ", "AAPL")
SAMPLE_PATH_VALUES = {"universe_name": "growth"}
SAMPLE_OPTIONAL: dict[str, dict[str, object]] = {"universes_rename": {"name": "quality"}}
"""Optional arguments a sample needs to mean anything, by operation id."""
SPLIT_ABOVE = 30
"""A resource group with more methods than this gets a page of its own."""
DESCRIPTION_LIMIT = 400
"""Parameter text longer than this is cut at a sentence or list boundary, with a pointer to the endpoint page."""
SAMPLE_VALUES: dict[str, object] = {
    "from_date": "2026-01-01",
    "to_date": "2026-01-31",
    "expiry": "2026-12-18",
    "name": "growth",
    "constituents": [{"exchange_symbol": "NASDAQ", "ticker": "AAPL"}],
}
"""Sample arguments for required parameters, by name. Anything else comes from the spec's examples."""


class DocsError(Exception):
    """The pages cannot be rendered, or a rendered page would not display as written."""


@dataclass(frozen=True)
class Page:
    """One page of the site."""

    path: str
    title: str
    excerpt: str
    body: str
    meta_title: str = ""
    keywords: tuple[str, ...] = ()

    @property
    def slug(self) -> str:
        """The slug the site serves the page under: its file name, or its folder for an index."""
        parts = Path(self.path)
        return parts.parent.name if parts.name == "index.md" else parts.stem

    @property
    def site_title(self) -> str:
        """The title the site shows, which names the SDK.

        The site lists these pages among its API guides and titles each browser tab from this
        field alone, so "Errors" or "Migrating from 1.x" would read as a page about the API.
        """
        return self.title if PRODUCT in self.title else f"{PRODUCT}: {self.title}"

    def text(self) -> str:
        """The file as written: front matter, then the body."""
        lines = [
            "---",
            f"title: {json.dumps(self.site_title, ensure_ascii=False)}",
            f"excerpt: {json.dumps(self.excerpt, ensure_ascii=False)}",
            "deprecated: false",
            "hidden: false",
            "metadata:",
            f"  title: {json.dumps(self.meta_title or self.title + ' | ORTEX Python SDK', ensure_ascii=False)}",
            f"  description: {json.dumps(self.excerpt, ensure_ascii=False)}",
        ]
        if self.keywords:
            lines.append("  keywords:")
            lines.extend(f"    - {json.dumps(keyword, ensure_ascii=False)}" for keyword in self.keywords)
        lines += ["  robots: index", "---", self.body.strip("\n"), ""]
        return "\n".join(lines)


# --- Markdown that the site's MDX parser reads as written ----------------------------------------

CODE_SPAN = re.compile(r"(`+)(.+?)\1", flags=re.S)
FENCE = re.compile(r"^```.*?^```[ \t]*$", flags=re.S | re.M)


def escape(text: str, *, cell: bool = False) -> str:
    """Prose that is safe in a page: braces and angle brackets outside code are escaped.

    The site parses pages as MDX, where a bare ``{`` opens an expression and a bare ``<`` opens a
    tag. In a table cell the pipe is escaped as well, inside code spans too.
    """
    parts: list[str] = []
    position = 0
    for match in CODE_SPAN.finditer(text):
        parts.append(re.sub(r"(?<!\\)([{}<])", r"\\\1", text[position : match.start()]))
        parts.append(match.group(0))
        position = match.end()
    parts.append(re.sub(r"(?<!\\)([{}<])", r"\\\1", text[position:]))
    escaped = "".join(parts)
    return re.sub(r"(?<!\\)\|", r"\\|", escaped) if cell else escaped


def from_rst(text: str) -> str:
    """Docstring prose as Markdown: double backticks become single."""
    return re.sub(r"``(.+?)``", r"`\1`", text, flags=re.S)


def prose(text: str) -> str:
    """One docstring block as Markdown paragraphs, keeping list items on their own lines."""
    paragraphs: list[str] = []
    for block in re.split(r"\n\s*\n", text.strip()):
        lines: list[str] = []
        for raw in block.splitlines():
            line = raw.strip()
            if line.startswith("- ") or not lines:
                lines.append(line)
            else:
                lines[-1] += " " + line
        paragraphs.append("\n".join(escape(from_rst(line)) for line in lines))
    return "\n\n".join(paragraphs)


def slugify(heading: str) -> str:
    """The anchor the site gives a heading."""
    text = re.sub(r"[`*]", "", heading).strip().lower()
    return re.sub(r"\s+", "-", re.sub(r"[^\w\s-]", "", text))


def headings(body: str) -> set[str]:
    """Every anchor on a page."""
    return {slugify(match) for match in re.findall(r"^#{2,6}\s+(.+?)\s*$", FENCE.sub("", body), flags=re.M)}


def table(header: Sequence[str], rows: Iterable[Sequence[str]]) -> list[str]:
    """A Markdown table."""
    lines = ["| " + " | ".join(header) + " |", "|" + "---|" * len(header)]
    lines.extend("| " + " | ".join(row) + " |" for row in rows)
    return lines


def code(text: str, language: str = "python") -> list[str]:
    """A fenced block."""
    return [f"```{language}", text, "```"]


# --- the guide pages ------------------------------------------------------------------------------

FRONT_MATTER = re.compile(r"\A---\n(.*?)\n---\n", flags=re.S)
LINK = re.compile(r"\]\(([^)\s]+)\)")


def read_guide(name: str) -> tuple[dict[str, str], str]:
    """A guide page's front matter and its body without the top heading."""
    text = (GUIDE_DIR / name).read_text(encoding="utf-8")
    match = FRONT_MATTER.match(text)
    if not match:
        raise DocsError(f"docs/guide/{name} has no front matter")
    fields: dict[str, str] = {}
    for line in match.group(1).splitlines():
        key, separator, value = line.partition(":")
        if not separator or not value.strip() or value.strip() in (">", ">-", "|"):
            raise DocsError(f"docs/guide/{name}: front matter line {line!r} is not `key: value` on one line")
        fields[key.strip()] = value.strip().strip('"')
    body = text[match.end() :].lstrip("\n")
    if not body.startswith("# "):
        raise DocsError(f"docs/guide/{name} does not open with its title as a heading")
    return fields, body.split("\n", 1)[1].lstrip("\n")


def site_links(body: str, source: str, slugs: Mapping[str, str]) -> str:
    """A guide body with its links to other guide pages turned into links by slug."""

    def rewrite(match: re.Match[str]) -> str:
        target = match.group(1)
        if target.startswith(f"{SITE}/docs/"):
            return f"](doc:{target[len(SITE) + 6 :]})"
        if target.startswith(("http://", "https://", "#", "mailto:", "doc:", "ref:")):
            return match.group(0)
        file, _, anchor = target.partition("#")
        if file not in slugs:
            raise DocsError(f"docs/guide/{source} links to {target!r}, which is not a guide page")
        return f"](doc:{slugs[file]}{'#' + anchor if anchor else ''})"

    pieces: list[str] = []
    position = 0
    for fence in FENCE.finditer(body):
        pieces.append(LINK.sub(rewrite, body[position : fence.start()]))
        pieces.append(fence.group(0))
        position = fence.end()
    pieces.append(LINK.sub(rewrite, body[position:]))
    return "".join(pieces)


def guide_pages() -> list[Page]:
    """The hand-written guide, one page per file."""
    slugs = {name: slug for name, slug, _ in GUIDES}
    pages = []
    for name, slug, title in GUIDES:
        fields, body = read_guide(name)
        pages.append(
            Page(
                path=f"{CATEGORY}/{slug}.md",
                title=title or fields["title"],
                excerpt=fields["description"],
                body=site_links(body, name, slugs),
            )
        )
    return pages


def landing_page(quickstart: Page) -> Page:
    """The SDK page in the API reference sidebar: the quickstart, where API readers will find it."""
    return Page(
        path=LANDING_PAGE,
        title="ORTEX Python SDK",
        excerpt=(
            "Official Python SDK for the ORTEX API. Every v1.1 endpoint as a method, pandas DataFrames, "
            "rate limiting, retries and typed errors. Install with pip install ortex."
        ),
        body=quickstart.body,
        meta_title="ORTEX Python SDK - Short Interest & Market Data Library",
        keywords=(
            "ORTEX Python SDK",
            "Python short interest",
            "financial data Python",
            "stock market API Python",
            "pandas financial data",
            "securities lending Python",
            "pip install ortex",
        ),
    )


# --- the reference built from docstrings ----------------------------------------------------------

ALIASES = {"H": "StockHandle", "Identifier": "str | int"}
"""Annotations that name a type variable or a private alias, and what a reader should see instead."""

SECTION = re.compile(r"^(Args|Attributes|Raises|Returns|Yields):\s*$")


@dataclass
class Docstring:
    """A Google-style docstring, split into its description and its sections."""

    description: str = ""
    entries: dict[str, list[tuple[str, str]]] = dataclasses.field(default_factory=dict)
    returns: str = ""


def parse_docstring(obj: object) -> Docstring:
    """The docstring of a class, function or property."""
    parsed = Docstring()
    lines = inspect.cleandoc(getattr(obj, "__doc__", None) or "").splitlines()
    section: str | None = None
    description: list[str] = []
    returns: list[str] = []
    for line in lines:
        header = SECTION.match(line)
        if header:
            section = header.group(1)
            if section not in ("Returns", "Yields"):
                parsed.entries.setdefault(section, [])
            continue
        if section is None:
            description.append(line)
        elif section in ("Returns", "Yields"):
            returns.append(line.strip())
        elif line.startswith("    ") and not line.startswith("     ") and ":" in line:
            name, _, text = line.strip().partition(":")
            parsed.entries[section].append((name.strip(), text.strip()))
        elif line.strip() and parsed.entries[section]:
            name, text = parsed.entries[section][-1]
            parsed.entries[section][-1] = (name, f"{text} {line.strip()}")
    parsed.description = "\n".join(description).strip()
    parsed.returns = " ".join(part for part in returns if part)
    return parsed


def annotation(value: object) -> str:
    """An annotation as source text."""
    if value is inspect.Parameter.empty:
        return ""
    text = value if isinstance(value, str) else getattr(value, "__name__", str(value))
    return ALIASES.get(text, text)


def signature(name: str, function: Callable[..., Any], *, bound: bool = True) -> str:
    """A call signature as it would be written, wrapped when it is long."""
    parameters = list(inspect.signature(function).parameters.values())[1 if bound else 0 :]
    parts: list[str] = []
    keyword_marker = False
    positional_only = False
    for parameter in parameters:
        if positional_only and parameter.kind is not parameter.POSITIONAL_ONLY:
            parts.append("/")
        positional_only = parameter.kind is parameter.POSITIONAL_ONLY
        if parameter.kind is parameter.KEYWORD_ONLY and not keyword_marker:
            parts.append("*")
            keyword_marker = True
        text = parameter.name
        if parameter.kind is parameter.VAR_POSITIONAL:
            text, keyword_marker = "*" + text, True
        elif parameter.kind is parameter.VAR_KEYWORD:
            text = "**" + text
        if annotation(parameter.annotation):
            text += f": {annotation(parameter.annotation)}"
        if parameter.default is not parameter.empty:
            default = parameter.default
            text += " = " + (json.dumps(default) if isinstance(default, str) else repr(default))
        parts.append(text)
    if positional_only:
        parts.append("/")
    returns = annotation(inspect.signature(function).return_annotation)
    tail = f" -> {returns}" if returns and returns != "None" else ""
    one_line = f"{name}({', '.join(parts)}){tail}"
    if len(one_line) <= WIDTH:
        return one_line
    return "\n".join([f"{name}(", *(f"    {part}," for part in parts), f"){tail}"])


def entry_table(title: str, header: Sequence[str], rows: list[Sequence[str]]) -> list[str]:
    """A titled table, or nothing when there are no rows."""
    return ["", f"**{title}**", "", *table(header, rows)] if rows else []


def field_types(cls: type) -> dict[str, str]:
    """The annotated attributes of a class and its bases, as source text."""
    types: dict[str, str] = {}
    for base in reversed(cls.__mro__):
        for name, value in vars(base).get("__annotations__", {}).items():
            if not name.startswith("_"):
                types[name] = annotation(value)
    return types


def callable_block(heading: str, name: str, function: Callable[..., Any], *, bound: bool = True) -> list[str]:
    """A function or method: signature, description, parameters, what it returns and raises."""
    doc = parse_docstring(function)
    types = {p.name: annotation(p.annotation) for p in inspect.signature(function).parameters.values()}
    lines = [heading, "", *code(signature(name, function, bound=bound))]
    if doc.description:
        lines += ["", prose(doc.description)]
    lines += entry_table(
        "Parameters",
        ("Name", "Type", "Description"),
        [
            (
                f"`{name}`",
                f"`{escape(types.get(name.lstrip('*'), ''), cell=True)}`",
                escape(from_rst(text), cell=True),
            )
            for name, text in doc.entries.get("Args", [])
        ],
    )
    if doc.returns:
        lines += ["", f"**Returns:** {escape(from_rst(doc.returns))}"]
    lines += raises_table(doc)
    return lines


def raises_table(doc: Docstring) -> list[str]:
    """The exceptions a docstring names."""
    return entry_table(
        "Raises",
        ("Exception", "When"),
        [(f"`{name}`", escape(from_rst(text), cell=True)) for name, text in doc.entries.get("Raises", [])],
    )


def class_block(cls: type, *, constructor: bool = False, call_as: str = "") -> list[str]:
    """A class: what it is, how it is built when users build it, its attributes and its members.

    ``call_as`` is how a callable instance is reached, for the heading and signature of its call.
    """
    name = cls.__name__
    doc = parse_docstring(cls)
    lines = [f"## `{name}`", ""]
    if constructor:
        lines += [*code(signature(f"ortex.{name}", cls, bound=False)), ""]
    if doc.description:
        lines.append(prose(doc.description))
    if constructor:
        types = {p.name: annotation(p.annotation) for p in inspect.signature(cls).parameters.values()}
        lines += entry_table(
            "Parameters",
            ("Name", "Type", "Description"),
            [
                (f"`{arg}`", f"`{escape(types.get(arg, ''), cell=True)}`", escape(from_rst(text), cell=True))
                for arg, text in doc.entries.get("Args", [])
            ],
        )
        lines += raises_table(doc)
    types = field_types(cls)
    described = dict(doc.entries.get("Attributes", []))
    attributes = list(described)
    if dataclasses.is_dataclass(cls):
        attributes += [
            f.name for f in dataclasses.fields(cls) if f.name not in described and not f.name.startswith("_")
        ]
    if described:
        rows: list[Sequence[str]] = [
            (
                f"`{attribute}`",
                f"`{escape(types[attribute], cell=True)}`" if attribute in types else "",
                escape(from_rst(described.get(attribute, "")), cell=True),
            )
            for attribute in attributes
        ]
        lines += entry_table("Attributes", ("Name", "Type", "Description"), rows)
    else:
        rows = [(f"`{attribute}`", f"`{escape(types.get(attribute, ''), cell=True)}`") for attribute in attributes]
        lines += entry_table("Attributes", ("Name", "Type"), rows)
    for member, value in vars(cls).items():
        if member.startswith("_") and not (member == "__call__" and call_as):
            continue
        label = call_as if member == "__call__" else f"{name}.{member}"
        if isinstance(value, property) and value.__doc__:
            assert value.fget is not None
            returns = annotation(inspect.signature(value.fget).return_annotation)
            lines += [
                "",
                f"### `{label}`",
                "",
                f"Property, `{returns}`.",
                "",
                prose(parse_docstring(value).description),
            ]
        elif inspect.isfunction(value) and value.__doc__:
            call = call_as if member == "__call__" else member
            lines += ["", *callable_block(f"### `{label}()`", call, value)]
    return lines


def client_reference() -> Page:
    """The client, the stock selector and handle, what whoami reports, and the operation index."""
    lines = [
        "The classes you construct or hold: the client, the two objects that name a stock, the key",
        "information the client reads from whoami, and the entries of the operation index. Generated from",
        "the docstrings in the package.",
        "",
        *class_block(ortex.Ortex, constructor=True),
        "",
        *class_block(ortex.StockSelector, call_as="client.stock"),
        "",
        *class_block(ortex.StockHandle),
        "",
        *class_block(ortex.KeyInfo),
        "",
        *class_block(ortex.RateLimit),
        "",
        *class_block(ortex.Operation),
        "",
        *class_block(ortex.Parameter),
        "",
        "## The operation index",
        "",
        "`ortex.OPERATIONS` is a read-only mapping from operation id to `Operation`, one entry for every",
        "endpoint method, in the order of the ids. `ortex.EXCLUDED_OPERATIONS` is a read-only mapping from",
        "each operation id that is not in `OPERATIONS` to the reason. `Ortex.method()` turns an id into",
        "the method. See [The operation index](doc:python-sdk-operations).",
        "",
        "## Date arguments",
        "",
        "Parameters typed `DateLike` take a `datetime.date`, a `datetime.datetime` or an ISO 8601 string",
        'such as `"2026-01-01"`. Parameters typed `DateTimeLike` take a `datetime.datetime` or an ISO 8601',
        "string. The SDK sends them as the API expects them.",
    ]
    return Page(
        path=f"{CATEGORY}/{REFERENCE}/python-sdk-client-reference.md",
        title="Client reference",
        excerpt="Reference for ortex.Ortex, the stock selector and handle, and the key information read from whoami.",
        body="\n".join(lines),
    )


def response_reference() -> Page:
    """The response object and the typed blocks of the envelope."""
    classes = (
        ortex.OrtexResponse,
        ortex.Instrument,
        ortex.FundInstrument,
        ortex.Pagination,
        ortex.Meta,
        ortex.Credits,
        ortex.Availability,
        ortex.Restriction,
        ortex.IgnoredParameter,
    )
    lines = [
        "What every endpoint method returns, and the typed blocks of the",
        "[v1.1 response envelope](doc:the-v11-response-envelope) it carries. Generated from the docstrings",
        "in the package.",
    ]
    for cls in classes:
        lines += ["", *class_block(cls)]
    return Page(
        path=f"{CATEGORY}/{REFERENCE}/python-sdk-response-reference.md",
        title="Response reference",
        excerpt="Reference for OrtexResponse and the typed envelope blocks: instrument, pagination, meta and credits.",
        body="\n".join(lines),
    )


def exception_classes() -> list[type]:
    """Every exception and warning class the SDK defines, in source order."""
    return [
        value
        for value in vars(errors).values()
        if inspect.isclass(value) and value.__module__ == errors.__name__ and not value.__name__.startswith("_")
    ]


def exceptions_reference() -> Page:
    """Every exception class, with the class it derives from."""
    classes = exception_classes()
    children: dict[type, list[type]] = {}
    for cls in classes:
        children.setdefault(cls.__mro__[1], []).append(cls)

    def tree(parent: type, depth: int) -> list[str]:
        lines = []
        for child in children.get(parent, []):
            lines.append("    " * depth + child.__name__)
            lines += tree(child, depth + 1)
        return lines

    roots = [cls for cls in classes if cls.__mro__[1] not in classes]
    hierarchy: list[str] = []
    for root in roots:
        hierarchy.append(f"{root.__name__} ({root.__mro__[1].__name__})")
        hierarchy += tree(root, 1)
    lines = [
        "Every exception the SDK raises derives from `OrtexError`. Which error code raises which class is",
        "in [Errors](doc:python-sdk-errors); the codes themselves are in",
        "[Response & Error Codes](doc:v11-response-error-codes). Generated from the docstrings in the package.",
        "",
        "## Hierarchy",
        "",
        *code("\n".join(hierarchy), "text"),
    ]
    for cls in classes:
        doc = parse_docstring(cls)
        lines += ["", f"## `{cls.__name__}`", "", f"Derives from `{cls.__mro__[1].__name__}`."]
        if doc.description:
            lines += ["", prose(doc.description)]
        lines += entry_table(
            "Attributes",
            ("Name", "Description"),
            [(f"`{name}`", escape(from_rst(text), cell=True)) for name, text in doc.entries.get("Attributes", [])],
        )
    return Page(
        path=f"{CATEGORY}/{REFERENCE}/python-sdk-exceptions-reference.md",
        title="Exceptions reference",
        excerpt="Reference for every exception and warning class the ORTEX Python SDK raises, with the hierarchy.",
        body="\n".join(lines),
    )


# --- the method reference built from the specs ----------------------------------------------------


def spec_examples(document: JsonDict) -> dict[str, dict[str, object]]:
    """The first example value the specs give for each query parameter, by operation id."""
    found: dict[str, dict[str, object]] = {}
    for item in document["paths"].values():
        for method, operation in item.items():
            if method not in HTTP_METHODS:
                continue
            values: dict[str, object] = {}
            for raw in operation.get("parameters", []):
                parameter = deref(document, raw)
                examples = parameter.get("examples") or {}
                if "example" in parameter:
                    values[parameter["name"]] = parameter["example"]
                elif examples:
                    values[parameter["name"]] = deref(document, next(iter(examples.values()))).get("value")
            found[operation["operationId"]] = values
    return found


def literal(value: object) -> str:
    """A sample value as a Python literal in the formatter's style."""
    if isinstance(value, bool) or value is None:
        return repr(value)
    if isinstance(value, (str, int, float)):
        return json.dumps(value, ensure_ascii=False)
    if isinstance(value, list):
        return "[" + ", ".join(literal(item) for item in value) + "]"
    if isinstance(value, dict):
        return "{" + ", ".join(f"{literal(key)}: {literal(item)}" for key, item in value.items()) + "}"
    raise DocsError(f"no Python literal for sample value {value!r}")


def sample_argument(operation: Operation, param: Param, examples: Mapping[str, object]) -> str:
    """The sample value of a required parameter."""
    if param.name in SAMPLE_VALUES:
        return literal(SAMPLE_VALUES[param.name])
    if examples.get(param.name) is not None:
        return literal(examples[param.name])
    choices = re.fullmatch(r"Literal\[(.+)\]", param.annotation)
    if choices:
        return choices.group(1).split(", ")[0].replace("'", '"')
    raise DocsError(
        f"{operation.operation_id}: required parameter {param.name!r} has no example in the specs; "
        f"add one to SAMPLE_VALUES in tools/docs_site.py"
    )


def access(tree: str, chain: Sequence[str], *, sample: bool) -> str:
    """The expression that reaches a node: with sample arguments, or with the parameter names."""
    expression = "client.enterprise" if tree == "enterprise" else "client"
    for segment in chain:
        if segment == STOCK_PAIR:
            arguments = ", ".join(literal(v) for v in SAMPLE_STOCK) if sample else "namespace, identifier"
            expression += f"({arguments})"
        elif segment.startswith("{"):
            name = segment.strip("{}")
            if sample and name not in SAMPLE_PATH_VALUES:
                raise DocsError(f"path parameter {name!r} has no sample; add one to SAMPLE_PATH_VALUES")
            expression += f"({literal(SAMPLE_PATH_VALUES[name]) if sample else name})"
        else:
            expression += f".{segment}"
    return expression


def sample_call(operation: Operation, examples: Mapping[str, object]) -> str:
    """The call that reaches an endpoint, with its required arguments filled in."""
    target = f"{access(operation.tree, operation.chain, sample=True)}.{operation.method_name}"
    arguments = [f"{p.name}={sample_argument(operation, p, examples)}" for p in operation.params if p.required]
    arguments += [f"{name}={literal(value)}" for name, value in SAMPLE_OPTIONAL.get(operation.operation_id, {}).items()]
    one_line = f"response = {target}({', '.join(arguments)})"
    if len(one_line) <= WIDTH:
        return one_line
    return "\n".join([f"response = {target}(", *(f"    {argument}," for argument in arguments), ")"])


def sample_program(operation: Operation, examples: Mapping[str, object]) -> str:
    """A complete program for one endpoint: the sample shown on its page in the API reference."""
    result = "response.df" if operation.rows and not operation.single_object else "response.data"
    return "\n".join(
        [
            "import ortex",
            "",
            "client = ortex.Ortex()  # reads ORTEX_API_KEY",
            "",
            sample_call(operation, examples),
            f"print({result})",
        ]
    )


def load_operations() -> tuple[list[Operation], dict[str, dict[str, object]]]:
    """Every operation the SDK surfaces, and the specs' example values."""
    document = merge_sources(SPECS_DIR)
    return read_operations(document, load_config()), spec_examples(document)


def samples(operations: Iterable[Operation], examples: Mapping[str, Mapping[str, object]]) -> dict[str, Any]:
    """The samples file: one program per operation id, with what the site needs to label it.

    ``version`` is the SDK release the programs were written for, so a site can hold them back
    until that release is installable.
    """
    return {
        "language": "python",
        "name": "Python SDK",
        "install": INSTALL,
        "version": ortex.__version__,
        "samples": {
            operation.operation_id: sample_program(operation, examples.get(operation.operation_id, {}))
            for operation in sorted(operations, key=lambda o: o.operation_id)
        },
    }


def endpoint_url(operation: Operation) -> str:
    """The endpoint's page in the API reference."""
    version = f"/{ENTERPRISE_VERSION}" if operation.tree == "enterprise" else ""
    return f"{SITE}{version}/reference/{operation.operation_id.lower()}"


def type_and_choices(param: Param) -> tuple[str, str]:
    """A parameter's type for display, and its allowed values when it is an enumeration."""
    choices = re.fullmatch(r"Literal\[(.+)\]", param.annotation)
    if not choices:
        return param.annotation, ""
    values = [value.strip("'") for value in choices.group(1).split(", ")]
    kind = "str" if choices.group(1).startswith("'") else "int"
    return kind, " One of " + ", ".join(f"`{value}`" for value in values) + "."


def shorten(text: str) -> str:
    """Long parameter text cut at the last sentence or list item that fits, never inside a code span."""
    if len(text) <= DESCRIPTION_LIMIT:
        return text
    endings = ((". ", ". The endpoint page has the rest."), (", ", ", and more. The endpoint page has the full list."))
    for separator, ending in endings:
        position = text.rfind(separator, 0, DESCRIPTION_LIMIT)
        while position > 0 and text.count("`", 0, position) % 2:
            position = text.rfind(separator, 0, position)
        if position > DESCRIPTION_LIMIT // 2:
            return text[:position] + ending
    return text


def method_block(operation: Operation, root: Sequence[str], examples: Mapping[str, object]) -> list[str]:
    """One method: what it returns, how to call it, where it is in the API, and its parameters."""
    relative = ".".join([s for s in operation.chain[len(root) :] if not s.startswith("{")] + [operation.method_name])
    facts = [f"`{operation.http_method} {operation.path}`", charge(operation).rstrip(".")]
    if operation.plans:
        facts.append("Plans: " + ", ".join(operation.plans))
    facts += [f"Requires the {addon} add-on" for addon in operation.addons]
    facts.append(f"[Endpoint reference]({endpoint_url(operation)})")
    lines = [f"### `{relative}`", "", escape(from_rst(operation.summary))]
    lines += ["", *code(sample_call(operation, examples)), "", escape(" · ".join(facts))]
    rows = []
    for param in operation.params:
        kind, choices = type_and_choices(param)
        name = f"`{param.name}`" + (" (required)" if param.required else "")
        description = shorten(from_rst(" ".join(param_description(param).splitlines()))) + choices
        rows.append((name, f"`{escape(kind, cell=True)}`", escape(description, cell=True)))
    if rows:
        lines += ["", *table(("Parameter", "Type", "Description"), rows)]
    return lines


def shape_slug(tree: str, shape: str, group: str = "") -> str:
    """The slug of a method page: a tree's, or one large group's."""
    parts = ["python-sdk", "enterprise" if tree == "enterprise" else "", shape, group.replace("_", "-"), "methods"]
    return "-".join(part for part in parts if part)


def shape_title(tree: str, shape: str, group: str = "") -> str:
    """The title of a method page."""
    title = SHAPE_TITLES[shape] + (f" {group}" if group else "")
    return f"Enterprise {title.lower()} methods" if tree == "enterprise" else f"{title} methods"


def method_pages(
    operations: Sequence[Operation], examples: Mapping[str, Mapping[str, object]]
) -> list[tuple[Page, str, int]]:
    """One page per resource tree, with each page's entry point and method count."""
    nodes = build_tree(operations)
    shapes = sorted(
        {(node.tree, node.shape) for node in nodes.values()},
        key=lambda key: (key[0] != "retail", SHAPE_ORDER.index(key[1])),
    )
    pages = []
    for tree, shape in shapes:
        stock = shape == "stock"
        root: tuple[str, ...] = ("stock", STOCK_PAIR) if stock else (shape,)
        groups = [n for n in nodes.values() if n.tree == tree and n.shape == shape and n.methods]
        groups.sort(key=lambda n: tuple(s for s in n.chain if not s.startswith("{")))
        large = [node for node in groups if len(node.methods) > SPLIT_ABOVE]
        batches = [("", root, [node for node in groups if node not in large])]
        batches += [(node.chain[-1], node.chain, [node]) for node in large]
        for group, entry_chain, members in batches:
            entry = access(tree, entry_chain, sample=False)
            count = sum(len(node.methods) for node in members)
            api = "enterprise API" if tree == "enterprise" else "API"
            lines = [
                f"The {count} methods under `{entry}`, one for each endpoint of the {api} there. A method takes the",
                "parameters its endpoint documents, under the same names, as keyword arguments, and returns an",
                "[`OrtexResponse`](doc:python-sdk-response-reference). The link on each entry opens the endpoint's",
                "page, which describes the dataset and lists the fields of every row.",
            ]
            if stock:
                lines += [
                    "",
                    "`namespace` and `identifier` name the instrument; see",
                    "[Naming a stock](doc:python-sdk-instruments).",
                ]
            if large and not group:
                others = ", ".join(
                    f"[`{access(tree, node.chain, sample=False)}`](doc:{shape_slug(tree, shape, node.chain[-1])})"
                    for node in large
                )
                lines += ["", f"On a page of its own: {others}."]
            lines += ["", "Generated from the API specification, like the methods themselves."]
            for node in members:
                lines += ["", f"## `{access(tree, node.chain, sample=False)}`"]
                for operation in sorted(node.methods, key=lambda o: o.method_name):
                    lines += ["", *method_block(operation, root, examples.get(operation.operation_id, {}))]
            page = Page(
                path=f"{CATEGORY}/{REFERENCE}/{shape_slug(tree, shape, group)}.md",
                title=shape_title(tree, shape, group),
                excerpt=f"Every method under {entry} in the ORTEX Python SDK, with its parameters and its endpoint.",
                body="\n".join(lines),
            )
            pages.append((page, entry, count))
    return pages


def reference_index(core: Sequence[Page], methods: Sequence[tuple[Page, str, int]]) -> Page:
    """The reference section's own page: what is in it."""
    total = sum(count for _, _, count in methods)
    lines = [
        "The reference is generated from the package and from the API specification, so it describes",
        "exactly what the current release does.",
        "",
        "## Classes",
        "",
        *table(
            ("Page", "Covers"), [(f"[{page.title}](doc:{page.slug})", escape(page.excerpt, cell=True)) for page in core]
        ),
        "",
        "## Endpoint methods",
        "",
        f"The SDK has one method for each of the {total} endpoints of the v1.1 API. Each page below lists the",
        "methods of one resource tree, with the parameters of each and a link to its endpoint page.",
        "",
        *table(
            ("Page", "Entry point", "Methods"),
            [(f"[{page.title}](doc:{page.slug})", f"`{entry}`", str(count)) for page, entry, count in methods],
        ),
    ]
    return Page(
        path=f"{CATEGORY}/{REFERENCE}/index.md",
        title="API reference",
        excerpt="Reference for the ORTEX Python SDK: the client, the response, the exceptions and every method.",
        body="\n".join(lines),
    )


# --- the whole site -------------------------------------------------------------------------------


def order_file(slugs: Iterable[str]) -> str:
    """A sidebar order file."""
    return "".join(f"- {slug}\n" for slug in slugs)


def render() -> dict[str, str]:
    """Every file this tool owns in the documentation repository, keyed by its path there."""
    operations, examples = load_operations()
    guides = guide_pages()
    core = [client_reference(), response_reference(), exceptions_reference()]
    methods = method_pages(operations, examples)
    index = reference_index(core, methods)
    pages = [*guides, index, *core, *(page for page, _, _ in methods), landing_page(guides[0])]
    validate(pages)
    files = {page.path: page.text() for page in pages}
    files[f"{CATEGORY}/_order.yaml"] = order_file([*(page.slug for page in guides), REFERENCE])
    files[f"{CATEGORY}/{REFERENCE}/_order.yaml"] = order_file(
        [*(page.slug for page in core), *(page.slug for page, _, _ in methods)]
    )
    return files


EXTERNAL_SLUGS = frozenset({"the-v11-response-envelope", "v11-response-error-codes", "identifying-an-instrument"})
"""Pages of the API documentation that these pages link to by slug."""


def validate(pages: Sequence[Page]) -> None:
    """Fail when a page would not display as written: stray MDX, a dead link or a repeated heading."""
    anchors = {page.slug: headings(page.body) for page in pages}
    problems: list[str] = []
    for page in pages:
        prose_only = CODE_SPAN.sub("", FENCE.sub("", page.body))
        for match in re.finditer(r"(?<!\\)[{}<]", prose_only):
            line = prose_only.count("\n", 0, match.start()) + 1
            problems.append(f"{page.path}: unescaped {match.group(0)!r} outside code, near line {line}")
        found = re.findall(r"^#{2,6}\s+(.+?)\s*$", FENCE.sub("", page.body), flags=re.M)
        repeated = sorted({heading for heading in found if found.count(heading) > 1})
        problems.extend(f"{page.path}: heading {heading!r} appears twice" for heading in repeated)
        for target in re.findall(r"\]\((?:doc|ref):([^)]+)\)", page.body):
            slug, _, anchor = target.partition("#")
            if slug in EXTERNAL_SLUGS:
                continue
            if slug not in anchors:
                problems.append(f"{page.path}: link to unknown page {slug!r}")
            elif anchor and anchor not in anchors[slug]:
                problems.append(f"{page.path}: link to {slug}#{anchor}, which is not a heading there")
        for anchor in re.findall(r"\]\(#([^)]+)\)", page.body):
            if anchor not in anchors[page.slug]:
                problems.append(f"{page.path}: link to #{anchor}, which is not a heading on the page")
    if problems:
        raise DocsError("\n".join(problems))


def owned(directory: Path) -> dict[str, str]:
    """The files already in a checkout that this tool owns."""
    found = {}
    category = directory / CATEGORY
    paths = (
        [*sorted(category.rglob("*")), directory / LANDING_PAGE] if category.is_dir() else [directory / LANDING_PAGE]
    )
    for path in paths:
        if path.is_file():
            found[path.relative_to(directory).as_posix()] = path.read_text(encoding="utf-8")
    return found


def drift(generated: Mapping[str, str], committed: Mapping[str, str]) -> list[str]:
    """What differs between the rendered files and a checkout."""
    problems = [f"missing: {name}" for name in sorted(set(generated) - set(committed))]
    problems += [f"not generated: {name}" for name in sorted(set(committed) - set(generated))]
    problems += [
        f"differs: {name}" for name in sorted(set(generated) & set(committed)) if generated[name] != committed[name]
    ]
    return problems


def write(generated: Mapping[str, str], directory: Path) -> None:
    """Write the rendered files into a checkout, removing pages that are no longer generated."""
    for name in set(owned(directory)) - set(generated):
        (directory / name).unlink()
    for name, content in generated.items():
        target = directory / name
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(content, encoding="utf-8")


def main(argv: list[str] | None = None) -> int:
    """Command-line entry point."""
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--out", type=Path, help="checkout of the documentation repository to write into")
    parser.add_argument("--check", action="store_true", help="with --out or --samples, fail if the files differ")
    parser.add_argument("--samples", type=Path, help=f"where to write {SAMPLES_FILE}")
    args = parser.parse_args(argv)
    if args.check and not (args.out or args.samples):
        parser.error("--check needs --out or --samples")
    try:
        generated = render()
        operations, examples = load_operations()
        samples_text = json.dumps(samples(operations, examples), indent=2, ensure_ascii=False) + "\n"
    except (DocsError, GenerationError) as error:
        print(f"docs_site: {error}", file=sys.stderr)
        return 2
    problems: list[str] = []
    if args.out and args.check:
        problems += drift(generated, owned(args.out))
    elif args.out:
        if not (args.out / "docs").is_dir():
            print(f"docs_site: {args.out} is not a checkout of the documentation repository", file=sys.stderr)
            return 2
        write(generated, args.out)
        print(f"wrote {len(generated)} files under {args.out}")
    if args.samples and args.check:
        current = args.samples.read_text(encoding="utf-8") if args.samples.is_file() else ""
        problems += [f"differs: {args.samples}"] if current != samples_text else []
    elif args.samples:
        args.samples.write_text(samples_text, encoding="utf-8")
        print(f"wrote {len(operations)} samples to {args.samples}")
    for problem in problems:
        print(problem, file=sys.stderr)
    if problems:
        print("out of date; run `uv run python -m tools.docs_site` with --out or --samples", file=sys.stderr)
        return 1
    if not args.out and not args.samples:
        print(f"rendered {len(generated)} files and {len(operations)} samples; nothing written")
    return 0


if __name__ == "__main__":
    sys.exit(main())
