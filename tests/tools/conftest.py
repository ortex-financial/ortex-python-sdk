from __future__ import annotations

from typing import Any

import pytest

from tools.spec_files import JsonDict


def operation(operation_id: str, **extra: Any) -> JsonDict:
    return {"operationId": operation_id, "responses": {"200": {"description": "ok"}}, **extra}


def spec(
    paths: JsonDict | None = None,
    components: JsonDict | None = None,
    *,
    openapi: str = "3.0.3",
    version: str = "1.0",
    servers: list[JsonDict] | None = None,
    tags: list[JsonDict] | None = None,
) -> JsonDict:
    document: JsonDict = {"openapi": openapi, "info": {"title": "t", "version": version}, "paths": paths or {}}
    if components is not None:
        document["components"] = components
    if servers is not None:
        document["servers"] = servers
    if tags is not None:
        document["tags"] = tags
    return document


@pytest.fixture
def six_specs() -> dict[str, JsonDict]:
    from tools.spec_files import SOURCES

    return {
        name: spec(
            {f"/api/v11/{name}/thing/": {"get": operation(f"{name}_thing_retrieve")}},
            {"schemas": {"Shared": {"type": "object"}}},
        )
        for name in SOURCES
    }
