"""The stock handle: the ``{namespace}/{identifier}`` pair every stock endpoint takes, modeled once.

``client.stock(namespace, identifier)`` and the scheme constructors ``client.stock.isin(...)``,
``.figi(...)``, ``.tid(...)``, ``.sid(...)`` and ``.cid(...)`` return a ``StockHandle``: the two
path segments, validated lightly and held immutably. Resolution is the API's job; what the pair
resolved to comes back in ``response.instrument`` and ``response.resolved``.

The generated trees subclass both classes here: the handle gains one property per resource
group, and the selector names that subclass as its ``handle_type``.
"""

from __future__ import annotations

from typing import TYPE_CHECKING, Generic, TypeVar
from urllib.parse import quote

from ortex._core.params import path_segment

if TYPE_CHECKING:
    from ortex._core.client import Ortex

SCHEMES: frozenset[str] = frozenset({"tid", "sid", "cid", "isin", "figi"})
"""The namespaces that name an identifier scheme rather than a venue. Case-insensitive."""

Identifier = str | int


class StockHandle:
    """One instrument, named the way the stock endpoints take it.

    A handle is cheap and immutable and carries no network state, so build one and reuse it
    across calls. Two handles are equal when they name the same segments on the same tree through
    the same client. The resource groups the generator attaches hang off a subclass.

    Attributes:
        namespace: Where to look: an exchange symbol, a MIC, an ISO 3166-1 alpha-2 country code,
            or one of the scheme keywords ``tid``, ``sid``, ``cid``, ``isin`` and ``figi``. A
            scheme keyword is stored in lower case; a venue is stored as given, since the API
            treats venues and tickers case-insensitively.
        identifier: The ticker on that venue, or the value in that scheme.
        enterprise: Whether the handle addresses the enterprise stock tree.
    """

    __slots__ = ("_client", "enterprise", "identifier", "namespace")

    namespace: str
    identifier: str
    enterprise: bool
    _client: Ortex

    def __init__(self, client: Ortex, namespace: str, identifier: Identifier, *, enterprise: bool = False) -> None:
        object.__setattr__(self, "namespace", _namespace(namespace))
        object.__setattr__(self, "identifier", path_segment("identifier", identifier))
        object.__setattr__(self, "enterprise", enterprise)
        object.__setattr__(self, "_client", client)

    def __setattr__(self, name: str, value: object) -> None:
        raise AttributeError(f"{type(self).__name__} is immutable; build a new handle instead")

    def __delattr__(self, name: str) -> None:
        raise AttributeError(f"{type(self).__name__} is immutable; build a new handle instead")

    def __copy__(self) -> StockHandle:
        return self

    def __deepcopy__(self, memo: dict[int, object]) -> StockHandle:
        return self

    def __repr__(self) -> str:
        tree = ", enterprise=True" if self.enterprise else ""
        return f"{type(self).__name__}({self.namespace!r}, {self.identifier!r}{tree})"

    def __eq__(self, other: object) -> bool:
        if type(other) is not type(self):
            return NotImplemented
        return self._key == other._key

    def __hash__(self) -> int:
        return hash(self._key)

    @property
    def _key(self) -> tuple[str, str, bool, int]:
        return (self.namespace, self.identifier, self.enterprise, id(self._client))

    @property
    def path(self) -> str:
        """The path prefix of every endpoint on this instrument, relative to the API root.

        ``stock/NASDAQ/AAPL/`` or ``enterprise/stock/isin/US00165C1045/``. Each segment is
        percent-encoded, and ``.`` and ``..`` are refused at construction, so a value the API
        would reject is still sent intact and answered with ``400 invalidIdentifier`` rather
        than bent into a different path.
        """
        tree = "enterprise/stock/" if self.enterprise else "stock/"
        return f"{tree}{quote(self.namespace, safe='')}/{quote(self.identifier, safe='')}/"

    @property
    def scheme(self) -> str | None:
        """The identifier scheme when the namespace is one, else ``None`` for a venue."""
        return self.namespace if self.namespace in SCHEMES else None


H = TypeVar("H", bound=StockHandle)


class StockSelector(Generic[H]):
    """What ``client.stock`` and ``client.enterprise.stock`` are: the ways to name an instrument.

    Call it with a venue and a ticker, or use a scheme constructor so the keyword cannot be
    mistyped. Every form returns the selector's ``handle_type``, which the generated tree sets to
    the handle class carrying that tree's resource groups.
    """

    handle_type: type[H]

    def __init__(self, client: Ortex, *, enterprise: bool = False) -> None:
        self._client = client
        self._enterprise = enterprise

    def __repr__(self) -> str:
        tree = "enterprise.stock" if self._enterprise else "stock"
        return f"<{type(self).__name__} client.{tree}>"

    @property
    def enterprise(self) -> bool:
        """Whether handles from this selector address the enterprise stock tree."""
        return self._enterprise

    def __call__(self, namespace: str, identifier: Identifier) -> H:
        """Name an instrument by its two path segments.

        Args:
            namespace: An exchange symbol (``NASDAQ``), a MIC (``XNAS``), an ISO 3166-1 alpha-2
                country code (``US``), or a scheme keyword (``isin``), which the API treats
                alike. The scheme constructors below spell the keyword for you.
            identifier: The ticker on that venue, or the value in that scheme.

        Raises:
            TypeError: The namespace is not a string, or the identifier is neither a string
                nor an integer.
            ValueError: A segment is empty, contains ``/``, or is ``.`` or ``..``.
        """
        return self.handle_type(self._client, namespace, identifier, enterprise=self._enterprise)

    def isin(self, value: str) -> H:
        """Name the security holding this ISIN on the anchor date; answers for its primary listing."""
        return self("isin", value)

    def figi(self, value: str) -> H:
        """Name a listing by exchange-level FIGI, or a security's primary listing by share-class FIGI."""
        return self("figi", value)

    def tid(self, value: Identifier) -> H:
        """Name exactly one listing by ORTEX trading-item id (``ortexTid``), active or not."""
        return self("tid", value)

    def sid(self, value: Identifier) -> H:
        """Name a security's primary listing by ORTEX security id (``ortexSid``)."""
        return self("sid", value)

    def cid(self, value: Identifier) -> H:
        """Name a company's primary security's primary listing by ORTEX company id (``ortexCid``)."""
        return self("cid", value)


def _namespace(value: object) -> str:
    if not isinstance(value, str):
        raise TypeError(f"namespace must be a string, not {type(value).__name__}")
    namespace = path_segment("namespace", value)
    lowered = namespace.lower()
    return lowered if lowered in SCHEMES else namespace
