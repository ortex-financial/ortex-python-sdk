"""The operation index: every endpoint the SDK serves, as data.

``OPERATIONS`` maps an operation id to an ``Operation``: its URL, parameters, plans, add-ons and
whether it is charged. ``EXCLUDED_OPERATIONS`` names the operations of the API that have no
generated method, each with the reason. ``Ortex.method`` turns an id back into the method. All of
it is written by the generator in the same run as the methods, so the two cannot disagree.

A program built on the SDK, such as a tool server or a documentation site, reads the endpoints
from here and needs nothing private.
"""

from __future__ import annotations

import threading
from collections.abc import Callable, Iterator, Mapping
from dataclasses import dataclass
from typing import TYPE_CHECKING, Any, Generic, Literal, TypeVar

if TYPE_CHECKING:
    from ortex._core.client import Ortex
    from ortex._core.response import OrtexResponse

Accessors = tuple[str | tuple[str, ...], ...]


@dataclass(frozen=True, slots=True)
class Parameter:
    """One parameter of an operation.

    Attributes:
        name: The name, as the API and the method spell it.
        location: Where it goes: ``path`` for a segment of the URL, ``query`` or ``body``. A path
            parameter is passed to ``Ortex.method``; the others are keyword arguments of the
            method.
        required: Whether a call must pass it. A path parameter always is.
        type: The annotation the method gives it, as text: ``int``, ``DateLike``,
            ``Literal['1m', '1w']``. A path parameter is ``str``. It is for display; ``kind`` and
            ``many`` are the fields to branch on.
        kind: The kind of value: ``string``, ``integer``, ``number``, ``boolean``, ``date``,
            ``datetime`` or ``object``. A ``date`` is what ``DateLike`` accepts and a
            ``datetime`` what ``DateTimeLike`` accepts; an ``object`` is a ``dict``. An
            enumeration has the kind of its values.
        many: Whether the parameter takes a sequence of values of that kind, not one.
        choices: The values the API accepts, or ``None`` when it does not enumerate them. When
            ``many`` is true, the values each element may take.
        default: What the API uses when the parameter is left out, or ``None`` when its
            specification names no default. The SDK never sends it.
        description: What the parameter does, as the method's docstring says it, for a person to
            read; a path parameter, which the method does not take, carries the text of the API's
            specification, with a link to the API documentation reduced to its text. A line break
            separates its lines and a list item starts with ``- ``. Code is marked with double
            backticks, except where the text carries a Markdown code span that the API's
            specification writes with single backticks.
    """

    name: str
    location: Literal["path", "query", "body"]
    required: bool
    type: str
    kind: Literal["string", "integer", "number", "boolean", "date", "datetime", "object"]
    many: bool
    choices: tuple[str | int | float | bool, ...] | None
    default: str | int | float | bool | None
    description: str


@dataclass(frozen=True, slots=True)
class Operation:
    """One endpoint of the API that the SDK serves with a method.

    Attributes:
        id: The operation id in the API's specification, which is the key in ``OPERATIONS``.
        http_method: ``GET``, ``POST``, ``PATCH`` or ``DELETE``.
        path: The URL path as a template: ``/api/v11/stock/{namespace}/{identifier}/short/ctb/``.
        tree: ``retail`` or ``enterprise``.
        summary: The endpoint's one-line summary.
        description: The endpoint's description, as the method's docstring says it, for a person
            to read, or an empty string when the specification gives none. An empty line
            separates its paragraphs and a list item starts with ``- ``.
        parameters: Every parameter: the path parameters in the order of the path, then the
            query parameters, then the body's, each in the order of the method's signature.
        plans: The plans the specification lists for the endpoint, in its own lowercase names.
            Empty when it lists none. It is for display. The names are not the values of
            ``KeyInfo.tier``, and the API may serve a key on a plan the list leaves out, so a
            program should not refuse a call because of it.
        addons: The add-ons the endpoint requires. Empty when it requires none.
        charged: Whether a call costs credits.
        charged_per_page: Whether every page fetched is charged, not only the first.
    """

    id: str
    http_method: str
    path: str
    tree: Literal["retail", "enterprise"]
    summary: str
    description: str
    parameters: tuple[Parameter, ...]
    plans: tuple[str, ...]
    addons: tuple[str, ...]
    charged: bool
    charged_per_page: bool

    @property
    def paginated(self) -> bool:
        """Whether the endpoint answers in pages, which is when it takes ``page``."""
        return any(parameter.name == "page" and parameter.location == "query" for parameter in self.parameters)


_Loaded = tuple[dict[str, Operation], dict[str, tuple[Accessors, str]], dict[str, str]]
_loaded: list[_Loaded] = []
_loading = threading.Lock()


def _load() -> _Loaded:
    """The generated index as objects: the operations, the way to each method, and the exclusions.

    Read on first use and kept, so importing ``ortex`` does not pay for it. It is built once:
    threads that arrive together wait for the first, and every caller gets the same objects.
    """
    if not _loaded:
        with _loading:
            if not _loaded:
                _loaded.append(_build())
    return _loaded[0]


def _build() -> _Loaded:
    from ortex._generated import index

    operations: dict[str, Operation] = {}
    routes: dict[str, tuple[Accessors, str]] = {}
    for (
        operation_id,
        http_method,
        path,
        tree,
        summary,
        description,
        parameters,
        plans,
        addons,
        charged,
        charged_per_page,
        accessors,
        method_name,
    ) in index.OPERATIONS:
        operations[operation_id] = Operation(
            id=operation_id,
            http_method=http_method,
            path=path,
            tree=tree,
            summary=summary,
            description=description,
            parameters=tuple(
                Parameter(*parameter[:-1], description=index.DESCRIPTIONS[parameter[-1]]) for parameter in parameters
            ),
            plans=plans,
            addons=addons,
            charged=charged,
            charged_per_page=charged_per_page,
        )
        routes[operation_id] = (accessors, method_name)
    return operations, routes, dict(index.EXCLUDED)


V = TypeVar("V")


class _Index(Mapping[str, V], Generic[V]):
    """A read-only mapping over one part of the generated index, read when it is first used."""

    __slots__ = ("_part",)

    def __init__(self, part: Literal[0, 2]) -> None:
        self._part = part

    @property
    def _items(self) -> dict[str, V]:
        items: dict[str, V] = _load()[self._part]  # type: ignore[assignment]
        return items

    def __getitem__(self, key: str) -> V:
        return self._items[key]

    def __iter__(self) -> Iterator[str]:
        return iter(self._items)

    def __len__(self) -> int:
        return len(self._items)

    def __contains__(self, key: object) -> bool:
        return key in self._items

    def __repr__(self) -> str:
        items = self._items
        return repr(items) if len(items) <= 20 else f"<{len(items)} entries, by operation id>"


OPERATIONS: Mapping[str, Operation] = _Index(0)
"""Every operation the SDK serves with a method, by operation id, in the order of the ids. Read-only."""

EXCLUDED_OPERATIONS: Mapping[str, str] = _Index(2)
"""The operation ids of the API that are not in ``OPERATIONS``, each with the reason. Read-only.

An operation that a hand-written part of the client serves, and the second id of an endpoint that
two of the API's specifications publish under different ids.
"""


def bound_method(client: Ortex, operation_id: str, path_parameters: Mapping[str, Any]) -> Callable[..., OrtexResponse]:
    """The method that serves an operation, reached the way a caller would write it.

    Every attribute is read and every path parameter is passed through the public tree, so a path
    segment is validated exactly as it is in ``client.stock(namespace, identifier)``.

    Raises:
        ValueError: No operation has that id, or the operation has no generated method.
        TypeError: A path parameter is missing, or one was passed that the operation's path
            does not have.
    """
    route = _load()[1].get(operation_id) if isinstance(operation_id, str) else None
    if route is None:
        reason = EXCLUDED_OPERATIONS.get(operation_id) if isinstance(operation_id, str) else None
        if reason is not None:
            raise ValueError(f"operation {operation_id!r} has no method. {reason}")
        raise ValueError(f"no operation has the id {operation_id!r}; ortex.OPERATIONS lists them")
    accessors, method_name = route
    expected = [name for step in accessors if not isinstance(step, str) for name in step]
    missing = [name for name in expected if name not in path_parameters]
    unexpected = sorted(set(path_parameters) - set(expected))
    if missing or unexpected:
        problems = []
        if missing:
            problems.append(f"missing {', '.join(missing)}")
        if unexpected:
            problems.append(f"unexpected {', '.join(unexpected)}")
        has = f"its path parameters are {', '.join(expected)}" if expected else "its path has no parameters"
        raise TypeError(f"operation {operation_id!r}: {' and '.join(problems)}; {has}")
    node: Any = client
    for step in accessors:
        node = getattr(node, step) if isinstance(step, str) else node(*(path_parameters[name] for name in step))
    method: Callable[..., OrtexResponse] = getattr(node, method_name)
    return method
