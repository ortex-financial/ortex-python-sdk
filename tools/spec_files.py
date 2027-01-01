"""Layout of the vendored v11 spec snapshot under ``specs/``: sources, file names, normalization and hashing."""

from __future__ import annotations

import hashlib
import json
from pathlib import Path
from typing import Any

JsonDict = dict[str, Any]

BASE_URL = "https://api.ortex.com/api/v11/"

SOURCES: dict[str, str] = {
    "stock": "stock/schema",
    "bulk": "bulk/schema",
    "reference": "reference/schema",
    "enterprise_stock": "enterprise/stock_apis_schema",
    "enterprise_regional": "enterprise/regional_apis_schema",
    "enterprise_market": "enterprise/market_apis_schema",
}

SNAPSHOT_FILE = "SNAPSHOT.json"
SPECS_DIR = Path(__file__).resolve().parent.parent / "specs"

HTTP_METHODS = frozenset({"get", "put", "post", "delete", "options", "head", "patch", "trace"})


def source_url(name: str) -> str:
    """Return the download URL for a named source."""
    return f"{BASE_URL}{SOURCES[name]}?format=json"


def source_file(name: str) -> str:
    """Return the file name a named source is vendored as."""
    return f"{name}.json"


def normalize(document: JsonDict) -> bytes:
    """Serialize a JSON document in the one canonical form used for every vendored file."""
    return (json.dumps(document, indent=2, sort_keys=True, ensure_ascii=False) + "\n").encode()


def sha256_of(data: bytes) -> str:
    """Return the hex SHA-256 of ``data``."""
    return hashlib.sha256(data).hexdigest()


def load_json(path: Path) -> JsonDict:
    """Load a JSON object from ``path``."""
    document = json.loads(path.read_bytes())
    if not isinstance(document, dict):
        raise ValueError(f"{path} does not hold a JSON object")
    return document


def count_operations(document: JsonDict) -> int:
    """Count the HTTP operations in an OpenAPI document."""
    return sum(1 for item in document.get("paths", {}).values() for method in item if method in HTTP_METHODS)
