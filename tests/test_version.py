import tomllib
from importlib.metadata import version
from pathlib import Path

import ortex

MANIFEST = Path(__file__).resolve().parent.parent / "pyproject.toml"


def test_version_is_exported() -> None:
    assert ortex.__version__ == version("ortex")


def test_version_matches_the_manifest() -> None:
    project = tomllib.loads(MANIFEST.read_text(encoding="utf-8"))["project"]
    assert ortex.__version__ == project["version"]


def test_version_is_a_2x_prerelease_or_release() -> None:
    assert ortex.__version__.startswith("2.")
