from __future__ import annotations

import copy
import dataclasses
import pickle
from typing import Any

import httpx
import pytest
import respx

import ortex
from ortex import EXCLUDED_OPERATIONS, OPERATIONS, Operation, Ortex
from tests.core.conftest import envelope


def same(method: Any, written: Any) -> bool:
    """Whether two bound methods are one function on the same node of the tree."""
    return (
        method.__func__ is written.__func__
        and type(method.__self__) is type(written.__self__)
        and repr(method.__self__) == repr(written.__self__)
    )


class TestIndex:
    def test_an_operation_describes_its_endpoint(self) -> None:
        operation = OPERATIONS["stock_ctb_retrieve"]

        assert operation.id == "stock_ctb_retrieve"
        assert operation.http_method == "GET"
        assert operation.path == "/api/v11/stock/{namespace}/{identifier}/short/ctb/"
        assert operation.tree == "retail"
        assert operation.summary == "Cost To Borrow."
        assert operation.plans
        assert operation.charged is True
        assert operation.paginated is True

    def test_parameters_are_path_first_then_the_signature(self) -> None:
        parameters = OPERATIONS["stock_ctb_retrieve"].parameters

        assert [p.name for p in parameters] == ["namespace", "identifier", "from_date", "to_date", "page", "page_size"]
        namespace, from_date = parameters[0], parameters[2]

        assert (namespace.location, namespace.required, namespace.type, namespace.kind) == (
            "path",
            True,
            "str",
            "string",
        )
        assert (from_date.location, from_date.required, from_date.type, from_date.kind) == (
            "query",
            True,
            "DateLike",
            "date",
        )
        assert from_date.many is False
        assert from_date.choices is None
        assert from_date.default is None
        assert from_date.description.startswith("Inclusive start of the returned date window.")

    def test_a_parameter_says_what_kind_of_value_it_takes(self) -> None:
        kinds = {"string", "integer", "number", "boolean", "date", "datetime", "object"}
        parameters = [parameter for operation in OPERATIONS.values() for parameter in operation.parameters]
        add = {p.name: p for p in OPERATIONS["universes_constituents_add"].parameters}
        page = next(p for p in OPERATIONS["stock_ctb_retrieve"].parameters if p.name == "page")

        assert {parameter.kind for parameter in parameters} == kinds
        assert (add["constituents"].kind, add["constituents"].many) == ("object", True)
        assert (page.kind, page.many) == ("integer", False)
        assert all(parameter.description for parameter in parameters)

    def test_an_operation_carries_the_description_of_the_docstring(self, client: Ortex) -> None:
        operation = OPERATIONS["stock_ctb_retrieve"]
        docstring = " ".join((client.stock("NYSE", "AMC").short.ctb.__doc__ or "").split())

        assert operation.description
        assert " ".join(operation.description.split()) in docstring

    def test_an_enumeration_carries_its_choices_and_the_default_of_the_api(self) -> None:
        enumerated = [
            parameter
            for operation in OPERATIONS.values()
            for parameter in operation.parameters
            if parameter.choices is not None
        ]

        assert enumerated
        for parameter in enumerated:
            assert parameter.type == f"Literal[{', '.join(repr(choice) for choice in parameter.choices or ())}]"
            assert parameter.default is None or parameter.default in (parameter.choices or ())
        assert any(parameter.default is not None for parameter in enumerated)

    def test_a_body_parameter_says_so(self) -> None:
        create = OPERATIONS["universes_create"]

        assert create.http_method == "POST"
        assert {p.location for p in create.parameters} == {"body"}
        assert create.paginated is False

    def test_both_trees_are_listed_and_the_ids_are_sorted(self) -> None:
        assert {operation.tree for operation in OPERATIONS.values()} == {"retail", "enterprise"}
        assert list(OPERATIONS) == sorted(OPERATIONS)
        assert all(key == operation.id for key, operation in OPERATIONS.items())

    def test_the_exclusions_give_reasons(self) -> None:
        assert "whoami_retrieve" in EXCLUDED_OPERATIONS
        assert "key_info" in EXCLUDED_OPERATIONS["whoami_retrieve"]
        assert EXCLUDED_OPERATIONS["enterprise_whoami_retrieve"].startswith("The same endpoint as whoami_retrieve.")
        assert not set(EXCLUDED_OPERATIONS) & set(OPERATIONS)

    def test_the_mappings_behave_as_mappings(self) -> None:
        assert len(OPERATIONS) > 100
        assert "stock_ctb_retrieve" in OPERATIONS
        assert "nope" not in OPERATIONS
        assert object() not in OPERATIONS
        assert OPERATIONS.get("nope") is None
        assert dict(EXCLUDED_OPERATIONS) == EXCLUDED_OPERATIONS
        assert repr(EXCLUDED_OPERATIONS) == repr(dict(EXCLUDED_OPERATIONS))
        with pytest.raises(KeyError):
            OPERATIONS["nope"]


class TestImmutability:
    @pytest.mark.parametrize("mapping", [OPERATIONS, EXCLUDED_OPERATIONS], ids=["operations", "excluded"])
    def test_the_mappings_cannot_be_changed(self, mapping: Any) -> None:
        with pytest.raises(TypeError):
            mapping["made_up"] = "x"
        with pytest.raises(TypeError):
            del mapping[next(iter(mapping))]
        for mutator in ("pop", "clear", "update", "setdefault", "popitem"):
            assert not hasattr(mapping, mutator)
        with pytest.raises(AttributeError):
            mapping.extra = 1

    def test_a_copy_taken_from_a_mapping_does_not_reach_it(self) -> None:
        taken = dict(EXCLUDED_OPERATIONS)
        taken["made_up"] = "x"

        assert "made_up" not in EXCLUDED_OPERATIONS

    def test_the_records_are_frozen_and_slotted(self) -> None:
        operation = OPERATIONS["stock_ctb_retrieve"]
        parameter = operation.parameters[0]

        with pytest.raises(dataclasses.FrozenInstanceError):
            operation.path = "/elsewhere/"  # type: ignore[misc]
        with pytest.raises(dataclasses.FrozenInstanceError):
            parameter.required = False  # type: ignore[misc]
        with pytest.raises((AttributeError, TypeError)):
            operation.extra = 1  # type: ignore[attr-defined]
        assert not hasattr(operation, "__dict__")
        assert not hasattr(parameter, "__dict__")
        assert isinstance(operation.parameters, tuple)
        assert isinstance(operation.plans, tuple)
        assert isinstance(operation.addons, tuple)

    def test_records_are_values(self) -> None:
        operation = OPERATIONS["stock_ctb_retrieve"]

        assert hash(operation) == hash(copy.deepcopy(operation))
        assert pickle.loads(pickle.dumps(operation)) == operation
        assert dataclasses.replace(operation, summary="x") != operation


class TestMethod:
    def test_a_retail_stock_operation(self, client: Ortex) -> None:
        method = client.method("stock_ctb_retrieve", namespace="NYSE", identifier="AMC")

        assert same(method, client.stock("NYSE", "AMC").short.ctb)
        assert not same(method, client.stock("NYSE", "GME").short.ctb)
        assert not same(method, client.enterprise.stock("NYSE", "AMC").short.ctb)

    def test_an_enterprise_stock_operation(self, client: Ortex) -> None:
        method = client.method("enterprise_stock_ctb_retrieve", namespace="isin", identifier="US00165C1045")

        assert same(method, client.enterprise.stock.isin("US00165C1045").short.ctb)

    def test_an_integer_identifier_is_taken_as_the_tree_takes_it(self, client: Ortex) -> None:
        method = client.method("stock_ctb_retrieve", namespace="tid", identifier=6684014)

        assert same(method, client.stock.tid(6684014).short.ctb)

    def test_a_universe_operation(self, client: Ortex) -> None:
        method: Any = client.method("universes_constituents_list", universe_name="growth")

        assert same(method, client.universes("growth").constituents.list)
        assert repr(method.__self__) == "<UniverseConstituents universes/growth/constituents/>"

    def test_an_operation_without_path_parameters(self, client: Ortex) -> None:
        assert same(client.method("bulk_ctb_retrieve"), client.bulk.short.ctb)
        assert same(client.method("enterprise_logos_token_create"), client.enterprise.logos.token.create)

    def test_the_method_belongs_to_the_client_asked(self, client: Ortex) -> None:
        with Ortex(api_key="other.secret") as other:
            method: Any = other.method("bulk_ctb_retrieve")

            assert method.__self__._client is other

    def test_it_performs_no_io(self, client: Ortex, api: respx.MockRouter) -> None:
        client.method("stock_ctb_retrieve", namespace="NYSE", identifier="AMC")

        assert not api.calls

    def test_calling_the_method_sends_the_request(
        self, client: Ortex, api: respx.MockRouter, whoami: respx.Route
    ) -> None:
        route = api.get("stock/NYSE/AMC/short/ctb/").mock(
            return_value=httpx.Response(200, json=envelope([{"date": "2026-01-02"}]))
        )

        response = client.method("stock_ctb_retrieve", namespace="NYSE", identifier="AMC")(
            from_date="2026-01-01", page_size=50
        )

        assert route.call_count == 1
        request = route.calls.last.request
        assert request.method == "GET"
        assert dict(request.url.params) == {"from_date": "2026-01-01", "page_size": "50"}
        assert response.data == [{"date": "2026-01-02"}]

    def test_an_unknown_id_names_it(self, client: Ortex) -> None:
        with pytest.raises(ValueError, match=r"no operation has the id 'stock_ctb'; ortex\.OPERATIONS lists them"):
            client.method("stock_ctb")

    def test_an_excluded_id_gives_the_reason(self, client: Ortex) -> None:
        with pytest.raises(ValueError, match="'whoami_retrieve' has no method") as raised:
            client.method("whoami_retrieve")

        assert EXCLUDED_OPERATIONS["whoami_retrieve"] in str(raised.value)

    @pytest.mark.parametrize("operation_id", [None, 7, ("stock_ctb_retrieve",)])
    def test_an_id_that_is_not_a_string_is_unknown(self, client: Ortex, operation_id: Any) -> None:
        with pytest.raises(ValueError, match="no operation has the id"):
            client.method(operation_id)

    def test_the_id_is_positional_only(self, client: Ortex) -> None:
        with pytest.raises(TypeError):
            client.method(operation_id="bulk_ctb_retrieve")  # type: ignore[call-arg]

    def test_a_missing_path_parameter_is_named(self, client: Ortex) -> None:
        message = "'stock_ctb_retrieve': missing identifier; its path parameters are namespace, identifier"
        with pytest.raises(TypeError, match=message):
            client.method("stock_ctb_retrieve", namespace="NYSE")

    def test_every_missing_path_parameter_is_named(self, client: Ortex) -> None:
        with pytest.raises(TypeError, match="missing namespace, identifier;"):
            client.method("stock_ctb_retrieve")

    def test_an_unexpected_path_parameter_is_named(self, client: Ortex) -> None:
        with pytest.raises(TypeError, match="'bulk_ctb_retrieve': unexpected index; its path has no parameters"):
            client.method("bulk_ctb_retrieve", index="US500")

    def test_missing_and_unexpected_are_reported_together(self, client: Ortex) -> None:
        with pytest.raises(TypeError, match="missing universe_name and unexpected name, universe;"):
            client.method("universes_retrieve", universe="growth", name="growth")

    def test_a_path_segment_is_validated_as_the_tree_validates_it(self, client: Ortex) -> None:
        with pytest.raises(ValueError, match="identifier must not contain '/'"):
            client.method("stock_ctb_retrieve", namespace="NYSE", identifier="a/b")
        with pytest.raises(ValueError, match="universe_name must not be empty"):
            client.method("universes_retrieve", universe_name=" ")
        with pytest.raises(TypeError, match="namespace must be a string"):
            client.method("stock_ctb_retrieve", namespace=1, identifier="AMC")


def test_exports() -> None:
    for name in ("EXCLUDED_OPERATIONS", "OPERATIONS", "Operation", "Parameter"):
        assert name in ortex.__all__
    assert isinstance(OPERATIONS["bulk_ctb_retrieve"], Operation)


def test_threads_that_arrive_together_get_the_same_objects() -> None:
    import subprocess
    import sys

    code = """
import threading
import ortex

barrier = threading.Barrier(16)
seen = []

def read():
    barrier.wait()
    seen.append(ortex.OPERATIONS["stock_ctb_retrieve"])

threads = [threading.Thread(target=read) for _ in range(16)]
for thread in threads:
    thread.start()
for thread in threads:
    thread.join()
print(len(seen), len({id(operation) for operation in seen}), seen[0] is ortex.OPERATIONS["stock_ctb_retrieve"])
"""
    result = subprocess.run([sys.executable, "-c", code], capture_output=True, text=True, check=True)

    assert result.stdout.split() == ["16", "1", "True"]


def test_importing_the_package_does_not_read_the_index() -> None:
    import subprocess
    import sys

    code = "import sys, ortex; print('ortex._generated.index' in sys.modules)"
    result = subprocess.run([sys.executable, "-c", code], capture_output=True, text=True, check=True)

    assert result.stdout.strip() == "False"
