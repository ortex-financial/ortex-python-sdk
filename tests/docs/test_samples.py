"""The Python sample of every endpoint runs, against the spec's own example responses.

These are the programs shown on each endpoint page of the API documentation, so one that names a
method or a parameter that does not exist would be wrong in front of every reader of that page.
"""

from __future__ import annotations

import contextlib
import io
import json
import re
import warnings

import pytest
import respx

import ortex
from tests.core.conftest import BASE_URL
from tests.docs.test_snippets import answer, offline  # noqa: F401
from tests.generated.conftest import SpecOperation
from tools import docs_site
from tools.merge_specs import merge_sources
from tools.spec_files import SPECS_DIR

OPERATIONS, EXAMPLES = docs_site.load_operations()
SAMPLES = docs_site.samples(OPERATIONS, EXAMPLES)


def test_every_operation_has_a_sample() -> None:
    assert sorted(SAMPLES["samples"]) == sorted(operation.operation_id for operation in OPERATIONS)
    assert SAMPLES["language"] == "python"
    assert SAMPLES["install"] == "pip install ortex"
    assert SAMPLES["version"] == ortex.__version__


@pytest.mark.parametrize("operation_id", sorted(SAMPLES["samples"]))
def test_sample_runs(operation_id: str) -> None:
    program = SAMPLES["samples"][operation_id]
    with respx.mock(base_url=BASE_URL, assert_all_called=False) as router, warnings.catch_warnings():
        warnings.simplefilter("error")
        router.route().mock(side_effect=answer)
        with contextlib.redirect_stdout(io.StringIO()) as printed:
            exec(compile(program, f"{operation_id} sample", "exec"), {"__name__": "__sample__"})
        assert router.calls.call_count >= 1
    assert printed.getvalue().strip()
    assert all(len(line) <= docs_site.WIDTH for line in program.splitlines())


def test_a_sample_sends_the_request_its_endpoint_documents() -> None:
    by_id = {operation.operation_id: operation for operation in OPERATIONS}
    merged = merge_sources(SPECS_DIR)
    for operation_id, program in SAMPLES["samples"].items():
        operation = by_id[operation_id]
        with respx.mock(base_url=BASE_URL, assert_all_called=False) as router:
            router.route().mock(side_effect=answer)
            with contextlib.redirect_stdout(io.StringIO()):
                exec(compile(program, f"{operation_id} sample", "exec"), {"__name__": "__sample__"})
            sent = [call.request for call in router.calls if not call.request.url.path.endswith("/whoami/")]
        assert len(sent) == 1, operation_id
        pattern = re.sub(r"\{[^}]+\}", "[^/]+", operation.path)
        assert sent[0].method == operation.http_method, operation_id
        assert re.fullmatch(pattern, sent[0].url.path), (operation_id, sent[0].url.path)
        method = operation.http_method.lower()
        spec = SpecOperation(merged, operation.path, method, merged["paths"][operation.path][method])
        query = set(sent[0].url.params.keys())
        body = set(json.loads(sent[0].content)) if sent[0].content else set()
        assert query <= set(spec.query), (operation_id, sorted(query - set(spec.query)))
        assert body <= set(spec.body[0]), (operation_id, sorted(body - set(spec.body[0])))
        assert spec.required <= query | body, (operation_id, sorted(spec.required - query - body))
