from __future__ import annotations

import ast
import io
import json
import subprocess
import tokenize
from pathlib import Path
from typing import Any

import pytest

from tests.tools.conftest import operation, spec
from tools import generate as g
from tools.merge_specs import ALTERNATE_IDS_KEY, merge_sources
from tools.spec_files import SOURCES, JsonDict, source_file

STOCK = "/api/v11/stock/{namespace}/{identifier}/short/short_interest/"
ROWS = {
    "type": "array",
    "items": {"type": "object", "properties": {"date": {"type": "string"}, "siShares": {"type": "integer"}}},
}


def endpoint(
    operation_id: str,
    *,
    parameters: list[JsonDict] | None = None,
    charged: bool = True,
    per_page: bool = True,
    **extra: Any,
) -> JsonDict:
    responses = extra.pop(
        "responses", {"200": {"content": {"application/json": {"schema": {"properties": {"data": ROWS}}}}}}
    )
    return operation(
        operation_id,
        summary="Short Interest",
        description="<p><span>API Quant</span></p><p>Rows of <code>si</code> — daily.</p><h3>Coverage</h3><p>Lots.</p>",
        parameters=parameters or [],
        responses=responses,
        **{
            "x-ortex-credits": {"charged": charged, "chargedPer": "page" if per_page else "call"},
            "x-ortex-plans": ["quant"],
        },
        **extra,
    )


def query(name: str, schema: JsonDict, *, required: bool = False, description: str = "") -> JsonDict:
    return {"name": name, "in": "query", "required": required, "schema": schema, "description": description}


def six(stock_paths: JsonDict) -> dict[str, JsonDict]:
    documents = {name: spec({}) for name in SOURCES}
    documents["stock"] = spec(stock_paths)
    return documents


class TestDerive:
    @pytest.mark.parametrize(
        ("path", "operation_id", "count", "expected"),
        [
            (
                STOCK,
                "stock_short_interest_retrieve",
                1,
                ("retail", ("stock", g.STOCK_PAIR, "short"), "short_interest", "short_interest/"),
            ),
            (
                "/api/v11/enterprise/bulk/short/ctb/",
                "enterprise_bulk_ctb_retrieve",
                1,
                ("enterprise", ("bulk", "short"), "ctb", "ctb/"),
            ),
            (
                "/api/v11/reference/exchanges/list/",
                "reference_exchanges_retrieve",
                1,
                ("retail", ("reference", "exchanges"), "list", "list/"),
            ),
            ("/api/v11/universes/", "universes_create", 2, ("retail", ("universes",), "create", "")),
            (
                "/api/v11/universes/{universe_name}/",
                "universes_rename",
                3,
                ("retail", ("universes", "{universe_name}"), "rename", ""),
            ),
            (
                "/api/v11/universes/{universe_name}/constituents/remove/",
                "universes_constituents_remove",
                1,
                ("retail", ("universes", "{universe_name}", "constituents"), "remove", "remove/"),
            ),
            (
                "/api/v11/enterprise/logos/token/",
                "enterprise_logos_token_create",
                1,
                ("enterprise", ("logos", "token"), "create", ""),
            ),
        ],
    )
    def test_places_the_endpoint(self, path: str, operation_id: str, count: int, expected: tuple[Any, ...]) -> None:
        assert g.derive(path, operation_id, count) == expected

    def test_refuses_a_foreign_prefix(self) -> None:
        with pytest.raises(g.GenerationError, match="not under /api/v11/"):
            g.derive("/api/v10/stock/", "x_retrieve", 1)

    def test_refuses_a_split_stock_pair(self) -> None:
        with pytest.raises(g.GenerationError, match="out of order"):
            g.derive("/api/v11/stock/{identifier}/x/", "x_retrieve", 1)

    def test_refuses_a_single_segment_with_nowhere_to_live(self) -> None:
        with pytest.raises(g.GenerationError, match="no class to live on"):
            g.derive("/api/v11/whoami/", "whoami_retrieve", 1)
        assert g.derive("/api/v11/universes/", "universes_list", 2) == ("retail", ("universes",), "list", "")

    def test_refuses_a_segment_that_is_not_an_identifier(self) -> None:
        with pytest.raises(g.GenerationError, match="not a Python identifier"):
            g.derive("/api/v11/bulk/short-data/x/", "x_retrieve", 1)

    @pytest.mark.parametrize("path", ["/api/v11/", "/api/v11/enterprise/"])
    def test_refuses_a_path_that_names_no_shape(self, path: str) -> None:
        with pytest.raises(g.GenerationError, match="has no shape segment"):
            g.derive(path, "x_retrieve", 1)

    @pytest.mark.parametrize("verb", ["import", "class", "2fa"])
    def test_refuses_a_verb_that_cannot_be_a_method_name(self, verb: str) -> None:
        with pytest.raises(g.GenerationError, match=f"verb '{verb}' of 'bulk_short_{verb}' is not a Python identifier"):
            g.derive("/api/v11/bulk/short/", f"bulk_short_{verb}", 2)

    def test_refuses_a_reference_that_never_ends(self) -> None:
        document = {"components": {"schemas": {"Loop": {"$ref": "#/components/schemas/Loop"}}}}
        with pytest.raises(g.GenerationError, match=r"\$ref chain too deep"):
            g.deref(document, {"$ref": "#/components/schemas/Loop"})


class TestNaming:
    def test_class_names_restart_at_a_path_parameter(self) -> None:
        assert g.Node("retail", ("bulk", "short")).class_name == "BulkShort"
        assert g.Node("retail", ("stock", g.STOCK_PAIR, "market_intelligence")).class_name == "StockMarketIntelligence"
        assert g.Node("retail", ("universes", "{universe_name}", "constituents")).class_name == "UniverseConstituents"
        assert g.Node("retail", ("stock",)).class_name == "StockSelector"

    def test_kinds(self) -> None:
        assert g.Node("retail", ("bulk",)).kind == "root"
        assert g.Node("retail", ("bulk", "short")).kind == "group"
        assert g.Node("retail", ("universes", "{universe_name}")).kind == "item"
        assert g.Node("enterprise", ("stock", g.STOCK_PAIR)).kind == "stock"

    def test_camel(self) -> None:
        assert g.camel("short_interest") == "ShortInterest"
        assert g.camel("altdata") == "Altdata"


class TestText:
    def test_plain_normalizes_punctuation_and_entities(self) -> None:
        assert g.plain("a &amp; b — c’s “d”…  e") == 'a & b - c\'s "d"... e'  # noqa: RUF001

    def test_plain_keeps_the_text_of_a_documentation_link_and_any_other_link_whole(self) -> None:
        assert g.plain("See [Naming a thing](doc:naming-a-thing).") == "See Naming a thing."
        assert g.plain("See [the site](https://docs.ortex.com).") == "See [the site](https://docs.ortex.com)."

    def test_sentence_strips_tags_and_ends_with_a_period(self) -> None:
        assert g.sentence("Short <em>Interest</em>") == "Short Interest."
        assert g.sentence("Done?") == "Done?"

    def test_intro_keeps_paragraphs_before_the_first_heading_and_drops_boilerplate(self) -> None:
        text = (
            "<p><span style='x'>API Quant</span></p>"
            "<p>First <code>para</code>.</p>"
            "<ul><li><strong>One:</strong> a</li><li>Two</li></ul>"
            "<p><strong>Try it out!</strong> TEST key.</p>"
            "<p><strong>Enterprise API:</strong> This data is also available: <a href='x'><code>GET /y/</code></a>.</p>"
            "<h3>Coverage</h3><p>Dropped.</p>"
        )
        assert g.intro(text) == "First ``para``.\n\n- One: a\n- Two"

    def test_wrap_indents_list_items(self) -> None:
        lines = g.wrap("- " + "word " * 40, 8)
        assert lines[0].startswith("        - word")
        assert lines[1].startswith("          word")


class TestTypes:
    @pytest.mark.parametrize(
        ("schema", "expected"),
        [
            ({"type": "string"}, ("str", None)),
            ({"type": "string", "format": "date"}, ("DateLike", "date_param")),
            ({"type": "string", "format": "date-time"}, ("DateTimeLike", "datetime_param")),
            ({"type": "integer"}, ("int", None)),
            ({"type": "number"}, ("float", None)),
            ({"type": "boolean"}, ("bool", None)),
            ({"type": "string", "enum": ["1m", "3m"]}, ("Literal['1m', '3m']", None)),
            ({"type": "array", "items": {"$ref": "#/components/schemas/X"}}, ("Sequence[dict[str, Any]]", "list")),
            ({"type": "array", "items": {"type": "integer"}}, ("Sequence[int]", "list")),
            ({"type": "object"}, ("dict[str, Any]", None)),
        ],
    )
    def test_python_type(self, schema: JsonDict, expected: tuple[str, str | None]) -> None:
        assert g.python_type(schema, "p") == expected

    def test_unsupported_schema_fails_loudly(self) -> None:
        with pytest.raises(g.GenerationError, match="unsupported schema"):
            g.python_type({"type": "binary"}, "p")

    def test_literal_defaults_are_spelled_as_the_api_does(self) -> None:
        assert g.literal(True) == "true"
        assert g.literal("3m") == "3m"
        assert g.literal(0) == "0"


class TestParams:
    def test_required_first_then_optional_then_paging_without_transport(self) -> None:
        op = endpoint(
            "stock_short_interest_retrieve",
            parameters=[
                query("page_size", {"type": "integer"}),
                query("to_date", {"type": "string", "format": "date"}),
                query("format", {"type": "string", "enum": ["csv", "json"]}),
                query("from_date", {"type": "string", "format": "date"}, required=True),
                query("page", {"type": "integer"}),
                query("split_adjusted", {"type": "boolean", "default": True}),
            ],
        )
        params = g.read_params({}, op)
        assert [p.name for p in params] == ["from_date", "to_date", "split_adjusted", "page", "page_size"]
        assert params[3].signature == "page: int | None = None"
        assert g.param_description(params[3]) == g.PAGE_DOC
        assert g.param_description(params[4]) == g.PAGE_SIZE_DOC
        assert params[0].signature == "from_date: DateLike"
        assert params[1].signature == "to_date: DateLike | None = None"
        assert params[1].value == "date_param(to_date)"
        assert params[2].default is True

    def test_page_size_alone_is_still_last(self) -> None:
        op = endpoint(
            "stock_short_interest_retrieve",
            parameters=[
                query("page_size", {"type": "integer"}),
                query("to_date", {"type": "string", "format": "date"}),
            ],
        )
        assert [p.name for p in g.read_params({}, op)] == ["to_date", "page_size"]

    def test_body_properties_follow_the_query_parameters(self) -> None:
        body = {
            "required": True,
            "content": {
                "application/json": {
                    "schema": {
                        "required": ["constituents"],
                        "properties": {
                            "as_of": {"type": "string", "format": "date"},
                            "constituents": {"type": "array", "items": {"type": "object"}},
                        },
                    }
                }
            },
        }
        params = g.read_params({}, endpoint("universes_constituents_add", requestBody=body))
        assert [(p.name, p.required, p.location) for p in params] == [
            ("constituents", True, "body"),
            ("as_of", False, "body"),
        ]
        assert params[0].value == "list(constituents)"

    def test_a_body_without_json_is_an_error(self) -> None:
        body = {"content": {"text/plain": {"schema": {"type": "string"}}}}
        with pytest.raises(g.GenerationError, match="without application/json"):
            g.read_params({}, endpoint("x_create", requestBody=body))

    def test_a_parameter_that_is_a_keyword_is_an_error(self) -> None:
        with pytest.raises(g.GenerationError, match="not a Python identifier"):
            g.read_params({}, endpoint("x_retrieve", parameters=[query("class", {"type": "string"})]))

    @pytest.mark.parametrize("name", ["as-of", "class", "x=1, y", ""])
    def test_a_body_property_that_cannot_be_an_argument_is_an_error(self, name: str) -> None:
        body = {"content": {"application/json": {"schema": {"properties": {name: {"type": "string"}}}}}}
        with pytest.raises(g.GenerationError, match="of x_create is not a Python identifier"):
            g.read_params({}, endpoint("x_create", requestBody=body))

    def test_a_name_in_both_the_query_and_the_body_is_an_error(self) -> None:
        body = {"content": {"application/json": {"schema": {"properties": {"as_of": {"type": "string"}}}}}}
        with pytest.raises(g.GenerationError, match="x_create declares a parameter twice"):
            g.read_params({}, endpoint("x_create", parameters=[query("as_of", {"type": "string"})], requestBody=body))

    def test_rows_come_from_the_success_schema(self) -> None:
        assert g.read_rows({}, endpoint("x_retrieve")) == (("date", "siShares"), False)
        single = {
            "201": {
                "content": {
                    "application/json": {
                        "schema": {"properties": {"data": {"type": "object", "properties": {"name": {}}}}}
                    }
                }
            }
        }
        assert g.read_rows({}, operation("x_create", responses=single)) == (("name",), True)
        assert g.read_rows({}, operation("x_retrieve", responses={"200": {"description": "ok"}})) == ((), False)


class TestCharging:
    def test_wording_fits_the_response_shape(self) -> None:
        single = {
            "201": {
                "content": {
                    "application/json": {
                        "schema": {"properties": {"data": {"type": "object", "properties": {"name": {}}}}}
                    }
                }
            }
        }
        rows = g.read_operations(spec({"/api/v11/bulk/short/ctb/": {"get": endpoint("bulk_ctb_retrieve")}}), {})[0]
        create = g.read_operations(
            spec({"/api/v11/universes/": {"post": endpoint("universes_create", responses=single)}}), {}
        )[0]
        free = g.read_operations(
            spec({"/api/v11/bulk/short/ftd/": {"get": endpoint("bulk_ftd_retrieve", charged=False)}}), {}
        )[0]
        flat = g.read_operations(
            spec({"/api/v11/bulk/short/dtc/": {"get": endpoint("bulk_dtc_retrieve", per_page=False)}}), {}
        )[0]

        assert "Charged per page." in "\n".join(g.method_docstring(rows))
        assert "Charged. Plans" in "\n".join(g.method_docstring(create))
        assert "Charged. Plans" in "\n".join(g.method_docstring(flat))
        assert "Not charged." in "\n".join(g.method_docstring(free))


class TestIndex:
    def read(self, paths: JsonDict, excluded: dict[str, str] | None = None) -> dict[str, Any]:
        excluded = excluded or {}
        namespace: dict[str, Any] = {}
        source = g.index_source(g.read_operations(spec(paths), excluded), excluded)
        exec(compile(source, "index.py", "exec"), namespace)
        return namespace

    def test_accessors_name_the_attributes_and_the_calls(self) -> None:
        index = self.read(
            {
                "/api/v11/enterprise/stock/{namespace}/{identifier}/short/ctb/": {
                    "get": endpoint("enterprise_stock_ctb_retrieve")
                },
                "/api/v11/universes/{universe_name}/constituents/": {
                    "get": endpoint("universes_constituents_list"),
                    "post": endpoint("universes_constituents_add"),
                },
                "/api/v11/bulk/short/ctb/": {"get": endpoint("bulk_ctb_retrieve")},
            }
        )
        routes = {record[0]: record[11:] for record in index["OPERATIONS"]}

        assert routes == {
            "bulk_ctb_retrieve": (("bulk", "short"), "ctb"),
            "enterprise_stock_ctb_retrieve": (("enterprise", "stock", ("namespace", "identifier"), "short"), "ctb"),
            "universes_constituents_add": (("universes", ("universe_name",), "constituents"), "add"),
            "universes_constituents_list": (("universes", ("universe_name",), "constituents"), "list"),
        }

    def test_path_parameters_then_query_then_body(self) -> None:
        body = {
            "required": True,
            "content": {
                "application/json": {
                    "schema": {
                        "required": ["constituents"],
                        "properties": {"constituents": {"type": "array", "items": {"type": "object"}}},
                    }
                }
            },
        }
        declared = {"name": "universe_name", "in": "path", "required": True, "schema": {"type": "string"}}
        index = self.read(
            {
                "/api/v11/universes/{universe_name}/constituents/": {
                    "get": endpoint("universes_constituents_list"),
                    "post": endpoint(
                        "universes_constituents_add",
                        parameters=[declared, query("dry_run", {"type": "boolean"}, description="Skip the write.")],
                        requestBody=body,
                    ),
                }
            }
        )

        described = [(*record[:-1], index["DESCRIPTIONS"][record[-1]]) for record in index["OPERATIONS"][0][6]]

        assert described == [
            ("universe_name", "path", True, "str", "string", False, None, None, "As documented for the endpoint."),
            ("dry_run", "query", False, "bool", "boolean", False, None, None, "Skip the write."),
            (
                "constituents",
                "body",
                True,
                "Sequence[dict[str, Any]]",
                "object",
                True,
                None,
                None,
                "As documented for the endpoint.",
            ),
        ]
        assert index["DESCRIPTIONS"] == ("As documented for the endpoint.", "Skip the write.")

    def test_the_description_is_the_text_of_the_docstring(self) -> None:
        parameters = [
            query("period", {"type": "string", "enum": ["1m", "3m"], "default": "3m"}, description="The window."),
            query("page", {"type": "integer"}),
            query("page_size", {"type": "integer"}),
        ]
        index = self.read({"/api/v11/bulk/short/ctb/": {"get": endpoint("bulk_ctb_retrieve", parameters=parameters)}})
        record = index["OPERATIONS"][0]

        assert record[5] == "Rows of ``si`` - daily."
        assert [index["DESCRIPTIONS"][parameter[-1]] for parameter in record[6]] == [
            "The window. The API's default is ``3m``.",
            g.PAGE_DOC,
            g.PAGE_SIZE_DOC,
        ]

    @pytest.mark.parametrize(
        ("schema", "expected"),
        [
            ({"type": "string"}, ("string", False)),
            ({"type": "string", "format": "date"}, ("date", False)),
            ({"type": "string", "format": "date-time"}, ("datetime", False)),
            ({"type": "string", "format": "uuid"}, ("string", False)),
            ({"type": "integer"}, ("integer", False)),
            ({"type": "number"}, ("number", False)),
            ({"type": "boolean"}, ("boolean", False)),
            ({"type": "object"}, ("object", False)),
            ({"enum": ["a", "b"]}, ("string", False)),
            ({"type": "integer", "enum": [1, 2]}, ("integer", False)),
            ({"enum": [True, False]}, ("boolean", False)),
            ({"enum": [1.5]}, ("number", False)),
            ({"type": "array", "items": {"type": "string", "enum": ["a"]}}, ("string", True)),
            ({"type": "array", "items": {"type": "integer"}}, ("integer", True)),
            ({"type": "array", "items": {"type": "object"}}, ("object", True)),
            ({"type": "array", "items": {"$ref": "#/components/schemas/X"}}, ("object", True)),
        ],
    )
    def test_the_kind_is_read_from_the_schema(self, schema: JsonDict, expected: tuple[str, bool]) -> None:
        assert g.kind_of(schema, "n") == expected
        assert expected[0] in g.KINDS

    @pytest.mark.parametrize(
        "schema",
        [
            {"enum": ["a", 1]},
            {"enum": [None]},
            {"type": "array", "items": {"type": "array", "items": {"type": "string"}}},
            {"type": "null"},
        ],
    )
    def test_a_schema_without_one_kind_is_an_error(self, schema: JsonDict) -> None:
        with pytest.raises(g.GenerationError, match="parameter 'n'"):
            g.kind_of(schema, "n")

    def test_a_value_is_written_exactly_as_the_annotation_writes_it(self) -> None:
        value = "a\\b <b>x</b> &amp;  y\tz"
        parameters = [query("mode", {"type": "string", "enum": [value, "plain"], "default": value})]
        index = self.read({"/api/v11/bulk/short/ctb/": {"get": endpoint("bulk_ctb_retrieve", parameters=parameters)}})
        record = index["OPERATIONS"][0][6][0]

        assert record[6] == (value, "plain")
        assert record[7] == value
        assert record[3] == f"Literal[{value!r}, 'plain']"
        assert g.python_type({"enum": [value, "plain"]}, "mode")[0] == record[3]

    def test_charging_matches_the_docstring(self) -> None:
        index = self.read(
            {
                "/api/v11/bulk/short/ctb/": {"get": endpoint("bulk_ctb_retrieve")},
                "/api/v11/bulk/short/dtc/": {"get": endpoint("bulk_dtc_retrieve", per_page=False)},
                "/api/v11/bulk/short/ftd/": {"get": endpoint("bulk_ftd_retrieve", charged=False)},
            }
        )

        assert {record[0]: record[9:11] for record in index["OPERATIONS"]} == {
            "bulk_ctb_retrieve": (True, True),
            "bulk_dtc_retrieve": (True, False),
            "bulk_ftd_retrieve": (False, False),
        }

    def test_plans_and_addons_are_the_spec_fields_and_empty_when_absent(self) -> None:
        addons: dict[str, Any] = {"x-ortex-addons": ["options"]}
        index = self.read(
            {
                "/api/v11/bulk/short/ctb/": {"get": endpoint("bulk_ctb_retrieve", **addons)},
                "/api/v11/bulk/short/dtc/": {"get": operation("bulk_dtc_retrieve")},
            }
        )

        assert {record[0]: record[7:9] for record in index["OPERATIONS"]} == {
            "bulk_ctb_retrieve": (("quant",), ("options",)),
            "bulk_dtc_retrieve": ((), ()),
        }

    def test_the_exclusions_are_written_with_their_reasons(self) -> None:
        paths = {
            "/api/v11/whoami/": {"get": endpoint("whoami_retrieve")},
            "/api/v11/bulk/short/ctb/": {"get": endpoint("bulk_ctb_retrieve")},
        }
        reason = (
            "Hand-written, and this reason is long enough that it has to be written across more than one line. " * 2
        )

        index = self.read(paths, {"whoami_retrieve": reason})

        assert index["EXCLUDED"] == {"whoami_retrieve": reason.strip()}
        assert [record[0] for record in index["OPERATIONS"]] == ["bulk_ctb_retrieve"]

    def test_the_second_id_of_a_shared_endpoint_is_an_exclusion_that_points_at_the_first(self) -> None:
        shared: dict[str, Any] = {ALTERNATE_IDS_KEY: {"enterprise_market": "enterprise_whoami_retrieve"}}
        also: dict[str, Any] = {ALTERNATE_IDS_KEY: {"enterprise_bulk": "enterprise_shared_ctb_retrieve"}}
        document = spec(
            {
                "/api/v11/whoami/": {"get": endpoint("whoami_retrieve", **shared)},
                "/api/v11/bulk/short/ctb/": {"get": endpoint("bulk_ctb_retrieve", **also)},
            }
        )
        excluded = {"whoami_retrieve": "Hand-written."}
        operations = g.read_operations(document, excluded)

        assert g.exclusions(document, operations, excluded) == {
            "whoami_retrieve": "Hand-written.",
            "enterprise_whoami_retrieve": "The same endpoint as whoami_retrieve. Hand-written.",
            "enterprise_shared_ctb_retrieve": "The same endpoint as bulk_ctb_retrieve, which has the method.",
        }

    def test_a_second_id_that_another_endpoint_carries_is_an_error(self) -> None:
        shared: dict[str, Any] = {ALTERNATE_IDS_KEY: {"enterprise_market": "bulk_ctb_retrieve"}}
        document = spec(
            {
                "/api/v11/whoami/": {"get": endpoint("whoami_retrieve", **shared)},
                "/api/v11/bulk/short/ctb/": {"get": endpoint("bulk_ctb_retrieve")},
            }
        )
        excluded = {"whoami_retrieve": "Hand-written."}

        with pytest.raises(g.GenerationError, match="two different endpoints"):
            g.exclusions(document, g.read_operations(document, excluded), excluded)

    def test_a_second_id_is_held_to_the_same_alphabet(self) -> None:
        shared: dict[str, Any] = {ALTERNATE_IDS_KEY: {"enterprise_market": "who am i"}}
        document = spec({"/api/v11/bulk/short/ctb/": {"get": endpoint("bulk_ctb_retrieve", **shared)}})

        with pytest.raises(g.GenerationError, match="letters, digits and underscores"):
            g.read_operations(document, {})

    def test_an_array_of_an_enumeration_lists_the_choices_of_an_element(self) -> None:
        schema = {"type": "array", "items": {"type": "string", "enum": ["a", "b"]}}

        assert g.choices_of(schema) == ("a", "b")
        assert g.choices_of({"type": "string", "enum": ["x"]}) == ("x",)
        assert g.choices_of({"type": "array", "items": {"type": "string"}}) is None
        assert g.choices_of({"type": "string"}) is None

    def test_a_declared_path_parameter_adds_its_choices_and_default(self) -> None:
        declared = {"name": "universe_name", "in": "path", "schema": {"type": "string", "enum": ["a", "b"]}}
        index = self.read(
            {"/api/v11/universes/{universe_name}/": {"get": endpoint("universes_retrieve", parameters=[declared])}}
        )

        assert index["OPERATIONS"][0][6] == (
            ("universe_name", "path", True, "str", "string", False, ("a", "b"), None, 0),
        )

    def test_a_path_parameter_the_path_lacks_is_an_error(self) -> None:
        stray = {"name": "other", "in": "path", "required": True, "schema": {"type": "string"}}
        document = spec({"/api/v11/bulk/short/ctb/": {"get": endpoint("bulk_ctb_retrieve", parameters=[stray])}})

        with pytest.raises(g.GenerationError, match="declares path parameters"):
            g.read_operations(document, {})

    @pytest.mark.parametrize("default", [["a"], {"a": 1}])
    def test_a_default_that_is_not_a_scalar_is_an_error(self, default: Any) -> None:
        parameters = [query("fields", {"type": "array", "items": {"type": "string"}, "default": default})]
        operations = g.read_operations(
            spec({"/api/v11/bulk/short/ctb/": {"get": endpoint("bulk_ctb_retrieve", parameters=parameters)}}), {}
        )

        with pytest.raises(g.GenerationError, match="parameter 'fields' of bulk_ctb_retrieve"):
            g.index_source(operations, {})

    @pytest.mark.parametrize(
        "value",
        [
            "",
            "short",
            "a b  c " * 60,
            " edges ",
            "x" * 300,
            'it\'s "quoted" \\ here ' * 9,
            "tab\there and\ttabs " * 20,
            "one line\n- an item\n\na paragraph " * 12,
            "\n",
            "ends with a break\n",
        ],
    )
    def test_long_text_is_written_in_pieces_that_read_back_whole(self, value: str) -> None:
        written = g.text(value)
        pieces = [
            token.string
            for token in tokenize.generate_tokens(io.StringIO(written).readline)
            if token.type == tokenize.STRING
        ]

        assert ast.literal_eval(f"({written})") == value
        assert " " not in value.strip() or all(len(piece) <= g.WIDTH for piece in pieces)


class TestTree:
    def test_a_name_clash_is_an_error(self) -> None:
        ops = g.read_operations(
            spec(
                {
                    "/api/v11/bulk/short/": {"get": endpoint("bulk_short_retrieve")},
                    "/api/v11/bulk/short/ctb/": {"get": endpoint("bulk_ctb_retrieve")},
                }
            ),
            {},
        )
        with pytest.raises(g.GenerationError, match="name clash"):
            g.build_tree(ops)

    def test_two_path_parameters_under_one_parent_are_an_error(self) -> None:
        ops = g.read_operations(
            spec(
                {
                    "/api/v11/universes/{universe_name}/": {"get": endpoint("universes_retrieve")},
                    "/api/v11/universes/{universe_id}/members/": {"get": endpoint("universes_members_retrieve")},
                }
            ),
            {},
        )
        with pytest.raises(g.GenerationError, match="Universes has two path parameters"):
            g.build_tree(ops)

    def test_an_operation_on_the_stock_pair_itself_is_an_error(self) -> None:
        ops = g.read_operations(
            spec({"/api/v11/stock/{namespace}/{identifier}/": {"get": endpoint("stock_retrieve")}}), {}
        )
        with pytest.raises(g.GenerationError, match="has methods directly on the stock pair"):
            g.build_tree(ops)

    def test_a_stale_exclusion_is_an_error(self) -> None:
        with pytest.raises(g.GenerationError, match="not in the specs"):
            g.read_operations(
                spec({STOCK: {"get": endpoint("stock_short_interest_retrieve")}}), {"gone_retrieve": "why"}
            )

    def test_an_exclusion_without_a_reason_is_an_error(self, tmp_path: Path) -> None:
        config = tmp_path / "generate.toml"
        config.write_text('[exclude]\nwhoami_retrieve = ""\n')
        with pytest.raises(g.GenerationError, match="needs a reason"):
            g.load_config(config)
        config.write_text('[exclude]\nwhoami_retrieve = "hand-written"\n')
        assert g.load_config(config) == {"whoami_retrieve": "hand-written"}


class TestRender:
    def test_a_fabricated_operation_becomes_a_method_with_no_other_change(self) -> None:
        document = spec(
            {
                STOCK: {
                    "get": endpoint(
                        "stock_short_interest_retrieve",
                        parameters=[query("from_date", {"type": "string", "format": "date"}, required=True)],
                    )
                },
                "/api/v11/stock/{namespace}/{identifier}/short/fabricated/": {
                    "get": endpoint(
                        "stock_fabricated_retrieve",
                        parameters=[
                            query(
                                "from_date", {"type": "string", "format": "date"}, required=True, description="Start."
                            ),
                            query("period", {"type": "string", "enum": ["1w", "1m"], "default": "1m"}),
                            query("page_size", {"type": "integer"}),
                        ],
                        charged=False,
                    )
                },
            }
        )
        files = g.render(document, {})

        assert set(files) == {"__init__.py", "index.py", "manifest.py", "retail/__init__.py", "retail/stock.py"}
        source = files["retail/stock.py"]
        compile(source, "stock.py", "exec")
        signature = (
            "    def fabricated(\n        self,\n        *,\n        from_date: DateLike,\n"
            '        period: Literal["1w", "1m"] | None = None,\n        page_size: int | None = None,\n'
            "    ) -> OrtexResponse:"
        )
        assert signature in source
        docstring = (
            '"""Short Interest.\n\n        Rows of ``si`` - daily.\n\n'
            "        ``GET /api/v11/stock/{namespace}/{identifier}/short/fabricated/``. Not charged. Plans: quant."
        )
        assert docstring in source
        assert "            period: As documented for the endpoint. The API's default is ``1m``." in source
        assert "An ``OrtexResponse`` whose rows carry ``date``, ``siShares``." in source
        entry = '"stock_fabricated_retrieve": (\n        "ortex._generated.retail.stock",\n'
        entry += '        "StockShort",\n        "fabricated",\n    ),'
        assert entry in files["manifest.py"]
        assert "metered=False" in source
        index: dict[str, Any] = {}
        exec(compile(files["index.py"], "index.py", "exec"), index)
        assert index["EXCLUDED"] == {}
        assert [record[0] for record in index["OPERATIONS"]] == [
            "stock_fabricated_retrieve",
            "stock_short_interest_retrieve",
        ]
        record = index["OPERATIONS"][0]
        undocumented = "As documented for the endpoint."
        assert [(*parameter[:-1], index["DESCRIPTIONS"][parameter[-1]]) for parameter in record[6]] == [
            ("namespace", "path", True, "str", "string", False, None, None, undocumented),
            ("identifier", "path", True, "str", "string", False, None, None, undocumented),
            ("from_date", "query", True, "DateLike", "date", False, None, None, "Start."),
            (
                "period",
                "query",
                False,
                "Literal['1w', '1m']",
                "string",
                False,
                ("1w", "1m"),
                "1m",
                f"{undocumented} The API's default is ``1m``.",
            ),
            ("page_size", "query", False, "int", "integer", False, None, None, g.PAGE_SIZE_DOC),
        ]
        assert (*record[:6], *record[7:]) == (
            "stock_fabricated_retrieve",
            "GET",
            "/api/v11/stock/{namespace}/{identifier}/short/fabricated/",
            "retail",
            "Short Interest.",
            "Rows of ``si`` - daily.",
            ("quant",),
            (),
            False,
            False,
            ("stock", ("namespace", "identifier"), "short"),
            "fabricated",
        )
        assert "class StockSelector(_StockSelector[Stock]):" in source
        assert "handle_type = Stock" in source

    def test_write_check_and_drift(self, tmp_path: Path) -> None:
        specs = tmp_path / "specs"
        specs.mkdir()
        for name, document in six({STOCK: {"get": endpoint("stock_short_interest_retrieve")}}).items():
            (specs / source_file(name)).write_text(json.dumps(document))
        config = tmp_path / "generate.toml"
        config.write_text("[exclude]\n")
        out = tmp_path / "out"
        base = ["--specs", str(specs), "--config", str(config), "--out", str(out)]

        assert g.main([*base, "--check"]) == 1
        assert g.main(base) == 0
        assert g.main([*base, "--check"]) == 0
        (out / "stray.py").write_text("x = 1\n")
        (out / "retail" / "stock.py").write_text("# edited by hand\n")
        assert g.drift(g.render(merge_sources(specs), {}), g.existing_files(out)) == [
            "differs: retail/stock.py",
            "stray: stray.py",
        ]
        assert g.main([*base, "--check"]) == 1
        assert g.main(base) == 0
        assert not (out / "stray.py").exists()

    def test_a_generation_error_is_reported_not_raised(
        self, tmp_path: Path, capsys: pytest.CaptureFixture[str]
    ) -> None:
        specs = tmp_path / "specs"
        specs.mkdir()
        for name, document in six({STOCK: {"get": endpoint("stock_short_interest_retrieve")}}).items():
            (specs / source_file(name)).write_text(json.dumps(document))
        config = tmp_path / "generate.toml"
        config.write_text('[exclude]\nmissing_retrieve = "a reason"\n')

        assert g.main(["--specs", str(specs), "--config", str(config), "--out", str(tmp_path / "out")]) == 2
        assert "excluded operations not in the specs" in capsys.readouterr().err


class TestFormatting:
    def test_source_ruff_cannot_parse_is_an_error_naming_the_file(self) -> None:
        with pytest.raises(g.GenerationError, match=r"ruff format failed on retail/stock\.py"):
            g.formatted("def broken(:\n", "retail/stock.py")

    def test_a_missing_formatter_is_an_error_not_a_traceback(self, monkeypatch: pytest.MonkeyPatch) -> None:
        def missing(*args: Any, **kwargs: Any) -> None:
            raise FileNotFoundError("no interpreter")

        monkeypatch.setattr(subprocess, "run", missing)

        with pytest.raises(g.GenerationError, match="ruff is needed to format generated code: no interpreter"):
            g.formatted("x = 1\n", "manifest.py")


class TestSpecTextIsData:
    HOSTILE = 'x""";import os;"""<script>alert(1)</script>\\'

    def test_plain_cannot_close_a_docstring_or_carry_markup(self) -> None:
        text = g.plain(self.HOSTILE)

        assert '"""' not in text
        assert "\\" not in text
        assert "<script>" not in text

    def test_markup_written_as_entities_is_removed_too(self) -> None:
        assert g.plain("a &lt;script&gt;alert(1)&lt;/script&gt; b &lt;country&gt;") == "a alert(1) b <country>"

    def test_placeholders_and_arrows_survive(self) -> None:
        assert g.plain("source_code 2iq_<country>; 13G\u219213D") == "source_code 2iq_<country>; 13G\u219213D"

    def test_every_field_that_reaches_source_is_cleaned(self) -> None:
        operation = endpoint("stock_short_interest_retrieve")
        operation["x-ortex-plans"] = [self.HOSTILE]
        operation["x-ortex-addons"] = [self.HOSTILE]

        (read,) = g.read_operations(spec({STOCK: {"get": operation}}), {})

        assert all('"""' not in value for value in (*read.plans, *read.addons))
        assert '"""' not in g.literal(self.HOSTILE)

    def test_hostile_text_in_every_field_changes_nothing_but_string_contents(self) -> None:
        def render(text: str) -> dict[str, str]:
            operation = endpoint(
                "stock_short_interest_retrieve",
                parameters=[
                    query("from_date", {"type": "string", "format": "date"}, required=True, description=text),
                    query("period", {"type": "string", "enum": ["1w", "1m"], "default": "1m"}, description=text),
                ],
            )
            operation.update({"summary": text, "description": f"<p>{text}</p>"})
            operation.update({"x-ortex-plans": [text], "x-ortex-addons": [text]})
            return g.render(spec({STOCK: {"get": operation}}), {})

        def shape(source: str) -> str:
            tree = ast.parse(source)
            for node in ast.walk(tree):
                if isinstance(node, ast.Constant) and isinstance(node.value, str):
                    node.value = ""
            return ast.dump(tree)

        plain, hostile = render("Daily rows."), render(self.HOSTILE)

        assert set(hostile) == set(plain)
        for name, source in hostile.items():
            assert shape(source) == shape(plain[name]), name

    def test_an_operation_id_that_is_not_a_name_is_refused(self) -> None:
        with pytest.raises(g.GenerationError, match="is not letters, digits and underscores"):
            g.read_operations(spec({STOCK: {"get": endpoint('x"); import os; ("')}}), {})


def test_the_committed_tree_matches_the_specs() -> None:
    assert g.main(["--check"]) == 0


def test_the_result_does_not_depend_on_the_working_directory(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.chdir(tmp_path)

    assert g.main(["--check"]) == 0
    assert g.load_config()
    assert not list(tmp_path.iterdir())


def test_lines_of_keeps_paragraphs_and_markdown_list_items_apart() -> None:
    text = (
        "Pick a period.\n\n**Or ask** for:\n\n"
        "- `LASTY` the latest\n  fiscal year.\n* `LASTQ` the latest quarter.\n1. third\n\nDone."
    )

    assert g.lines_of(text).splitlines() == [
        "Pick a period.",
        "**Or ask** for:",
        "- `LASTY` the latest fiscal year.",
        "- `LASTQ` the latest quarter.",
        "- third",
        "Done.",
    ]


def test_lines_of_cleans_every_line_like_plain() -> None:
    assert g.lines_of('- a """quote""" \\ <b>bold</b>\n\n') == "- a '''quote''' / bold"


def test_argument_text_shows_the_examples_the_text_points_at() -> None:
    parameter = {
        "description": "The index. Pick one from the examples, or type another.",
        "examples": {"US500": {"value": "US500"}, "DE40": {"value": "DE40"}, "odd": {"value": "a`b"}},
    }

    assert g.argument_text(parameter) == (
        "The index. Pick one from the examples, or type another. Examples: ``US500``, ``DE40``, ``a'b``."
    )


def test_argument_text_leaves_examples_out_when_the_text_does_not_point_at_them() -> None:
    assert g.argument_text({"description": "The index.", "examples": {"x": {"value": "US500"}}}) == "The index."
    assert g.argument_text({"description": "Pick one from the examples."}) == "Pick one from the examples."


def test_a_wrapped_line_never_starts_with_a_dash_between_words() -> None:
    text = "word " * 20 + "- " + "tail " * 20

    lines = g.wrap(text.strip(), 8)

    assert len(lines) > 1
    assert not any(line.lstrip().startswith("- ") for line in lines)
    assert " ".join(line.strip() for line in lines) == text.strip()
