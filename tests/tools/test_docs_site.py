from __future__ import annotations

import json
import re
from pathlib import Path

import pytest

import ortex
from tools import docs_site as d
from tools.generate import Param

FILES = d.render()
PAGES = {name: text for name, text in FILES.items() if name.endswith(".md")}
OPERATIONS, EXAMPLES = d.load_operations()


class TestRender:
    def test_every_guide_page_is_rendered_under_its_slug(self) -> None:
        for _, slug, _ in d.GUIDES:
            assert f"{d.CATEGORY}/{slug}.md" in FILES

    def test_every_operation_has_exactly_one_entry_linking_to_its_endpoint_page(self) -> None:
        everything = "\n".join(PAGES.values())
        for operation in OPERATIONS:
            assert everything.count(f"]({d.endpoint_url(operation)})") == 1, operation.operation_id

    def test_enterprise_entries_link_into_the_enterprise_version(self) -> None:
        operation = next(o for o in OPERATIONS if o.tree == "enterprise")
        assert d.endpoint_url(operation).startswith(f"{d.SITE}/{d.ENTERPRISE_VERSION}/reference/enterprise_")

    def test_the_order_files_list_every_page_once(self) -> None:
        top = FILES[f"{d.CATEGORY}/_order.yaml"].split()
        assert [slug for slug in top if slug != "-"] == [*(slug for _, slug, _ in d.GUIDES), d.REFERENCE]
        nested = [line[2:] for line in FILES[f"{d.CATEGORY}/{d.REFERENCE}/_order.yaml"].splitlines()]
        on_disk = sorted(
            Path(name).stem
            for name in PAGES
            if name.startswith(f"{d.CATEGORY}/{d.REFERENCE}/") and not name.endswith("index.md")
        )
        assert sorted(nested) == on_disk
        assert len(set(nested)) == len(nested)

    def test_pages_open_with_front_matter_and_have_no_top_heading(self) -> None:
        for name, text in PAGES.items():
            assert text.startswith('---\ntitle: "'), name
            assert "Python SDK" in text.split("\n", 2)[1], name
            body = text.split("\n---\n", 1)[1]
            assert not body.startswith("# "), name
            assert text.endswith("\n"), name
            assert not text.endswith("\n\n"), name

    def test_no_page_links_to_a_markdown_file(self) -> None:
        for name, text in PAGES.items():
            assert not re.search(r"\]\([^)]*\.md[)#]", text), name

    def test_the_landing_page_is_the_quickstart(self) -> None:
        quickstart = PAGES[f"{d.CATEGORY}/python-sdk-quickstart.md"].split("\n---\n", 1)[1]
        assert PAGES[d.LANDING_PAGE].split("\n---\n", 1)[1] == quickstart

    def test_a_large_group_gets_its_own_page_and_the_tree_page_links_to_it(self) -> None:
        tree_page = PAGES[f"{d.CATEGORY}/{d.REFERENCE}/python-sdk-stock-methods.md"]
        assert "(doc:python-sdk-stock-altdata-methods)" in tree_page
        assert "## `client.stock(namespace, identifier).altdata`" not in tree_page

    def test_every_public_class_is_documented(self) -> None:
        everything = "\n".join(PAGES.values())
        for name in ortex.__all__:
            value = getattr(ortex, name)
            if isinstance(value, type):
                assert f"## `{name}`" in everything, name


class TestEscape:
    def test_braces_and_angle_brackets_outside_code_are_escaped(self) -> None:
        assert d.escape("a {b} <c> `{d} <e>`") == "a \\{b\\} \\<c> `{d} <e>`"

    def test_a_cell_escapes_pipes_everywhere(self) -> None:
        assert d.escape("x | `a | b`", cell=True) == "x \\| `a \\| b`"

    def test_already_escaped_text_is_left_alone(self) -> None:
        assert d.escape("\\{x\\}") == "\\{x\\}"


class TestShorten:
    def test_short_text_is_kept(self) -> None:
        assert d.shorten("Short.") == "Short."

    def test_long_prose_is_cut_at_a_sentence(self) -> None:
        text = "First sentence here. " * 40
        cut = d.shorten(text)
        assert len(cut) < d.DESCRIPTION_LIMIT + 60
        assert cut.endswith("here. The endpoint page has the rest.")

    def test_a_long_list_is_cut_between_items_never_inside_code(self) -> None:
        text = "One of: " + ", ".join(f"`value_{n}, x`" for n in range(80))
        cut = d.shorten(text)
        assert cut.endswith(", and more. The endpoint page has the full list.")
        assert cut.count("`") % 2 == 0


class TestGuideLinks:
    def test_a_link_to_a_guide_page_becomes_a_slug_link_and_keeps_its_anchor(self) -> None:
        slugs = {"client.md": "python-sdk-client"}
        assert d.site_links("see [x](client.md#retries)", "a.md", slugs) == "see [x](doc:python-sdk-client#retries)"

    def test_site_urls_external_urls_and_anchors(self) -> None:
        body = "[a](https://docs.ortex.com/docs/python-sdk-reference) [b](https://pypi.org/project/ortex/) [c](#x)"
        expected = "[a](doc:python-sdk-reference) [b](https://pypi.org/project/ortex/) [c](#x)"
        assert d.site_links(body, "a.md", {}) == expected

    def test_a_link_inside_a_code_block_is_left_alone(self) -> None:
        body = "```python\nx = [a](client.md)\n```\n"
        assert d.site_links(body, "a.md", {"client.md": "python-sdk-client"}) == body

    def test_a_link_to_a_file_that_is_not_a_guide_page_is_refused(self) -> None:
        with pytest.raises(d.DocsError, match="not a guide page"):
            d.site_links("[x](../design.md)", "a.md", {})


class TestValidate:
    def page(self, body: str, slug: str = "p") -> d.Page:
        return d.Page(path=f"{d.CATEGORY}/{slug}.md", title="T", excerpt="E", body=body)

    def test_a_clean_page_passes(self) -> None:
        d.validate([self.page("## One\n\n`{x}` and [o](#one)\n\n```python\n{<}\n```")])

    @pytest.mark.parametrize(
        ("body", "message"),
        [
            ("a {b}", "unescaped '{'"),
            ("a <b>", "unescaped '<'"),
            ("[x](doc:nowhere)", "unknown page 'nowhere'"),
            ("[x](doc:p#missing)", "not a heading there"),
            ("[x](#missing)", "not a heading on the page"),
            ("## Same\n\n## Same", "appears twice"),
        ],
    )
    def test_what_would_not_display_as_written_is_refused(self, body: str, message: str) -> None:
        with pytest.raises(d.DocsError, match=message):
            d.validate([self.page(body)])


class TestDocstrings:
    def test_sections_are_split_and_continuation_lines_joined(self) -> None:
        def function() -> None:
            """Summary line.

            More.

            Args:
                first: One
                    and the rest.
                second: Two.

            Returns:
                Something
                useful.

            Raises:
                ValueError: When wrong.
            """

        doc = d.parse_docstring(function)
        assert doc.description == "Summary line.\n\nMore."
        assert doc.entries["Args"] == [("first", "One and the rest."), ("second", "Two.")]
        assert doc.entries["Raises"] == [("ValueError", "When wrong.")]
        assert doc.returns == "Something useful."

    def test_a_signature_is_wrapped_when_long_and_drops_self(self) -> None:
        assert d.signature("close", ortex.Ortex.close) == "close()"
        by_id = d.signature("method", ortex.Ortex.method)
        assert by_id == "method(operation_id: str, /, **path_parameters: str | int) -> Callable[..., OrtexResponse]"

        def only(value: int, /) -> None:
            raise NotImplementedError

        assert d.signature("only", only, bound=False) == "only(value: int, /)"
        wrapped = d.signature("ortex.Ortex", ortex.Ortex, bound=False)
        assert wrapped.startswith("ortex.Ortex(\n    api_key: str | None = None,\n    *,\n")
        assert '    base_url: str = "https://api.ortex.com/api/v11/",' in wrapped


class TestSamples:
    def test_a_required_parameter_with_no_example_is_refused(self) -> None:
        operation = next(o for o in OPERATIONS if any(p.required for p in o.params))
        param = Param(name="unheard_of", annotation="str", required=True, description="")
        with pytest.raises(d.DocsError, match="unheard_of"):
            d.sample_argument(operation, param, {})

    def test_an_enumeration_falls_back_to_its_first_value(self) -> None:
        operation = OPERATIONS[0]
        param = Param(name="kind", annotation="Literal['a', 'b']", required=True, description="")
        assert d.sample_argument(operation, param, {}) == '"a"'

    def test_literals_are_written_as_the_formatter_writes_them(self) -> None:
        assert d.literal([{"a": "b", "n": 1}]) == '[{"a": "b", "n": 1}]'
        assert d.literal(True) == "True"


class TestCommandLine:
    def checkout(self, tmp_path: Path) -> Path:
        (tmp_path / "docs").mkdir()
        return tmp_path

    def test_writing_then_checking_is_clean_and_stale_pages_are_removed(
        self, tmp_path: Path, capsys: pytest.CaptureFixture[str]
    ) -> None:
        out = self.checkout(tmp_path)
        stale = out / d.CATEGORY / "python-sdk-gone.md"
        stale.parent.mkdir(parents=True)
        stale.write_text("old\n", encoding="utf-8")
        assert d.main(["--out", str(out)]) == 0
        assert not stale.exists()
        assert d.main(["--out", str(out), "--check"]) == 0
        (out / d.LANDING_PAGE).write_text("edited\n", encoding="utf-8")
        assert d.main(["--out", str(out), "--check"]) == 1
        assert f"differs: {d.LANDING_PAGE}" in capsys.readouterr().err

    def test_check_alone_is_refused(self, capsys: pytest.CaptureFixture[str]) -> None:
        with pytest.raises(SystemExit) as exit_info:
            d.main(["--check"])
        assert exit_info.value.code == 2
        assert "--check needs --out or --samples" in capsys.readouterr().err

    def test_a_directory_that_is_not_the_documentation_repository_is_refused(self, tmp_path: Path) -> None:
        assert d.main(["--out", str(tmp_path)]) == 2

    def test_the_samples_file_is_written_and_checked(self, tmp_path: Path) -> None:
        target = tmp_path / d.SAMPLES_FILE
        assert d.main(["--samples", str(target), "--check"]) == 1
        assert d.main(["--samples", str(target)]) == 0
        written = json.loads(target.read_text(encoding="utf-8"))
        assert len(written["samples"]) == len(OPERATIONS)
        assert d.main(["--samples", str(target), "--check"]) == 0
