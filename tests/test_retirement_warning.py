"""The 1.x retirement notice shown on import."""

from __future__ import annotations

import subprocess
import sys

import ortex


def run(*args: str) -> subprocess.CompletedProcess[str]:
    """Run the interpreter with the given arguments."""
    return subprocess.run([sys.executable, *args], capture_output=True, text=True, check=False)


def test_import_warns_with_the_date_and_the_guide() -> None:
    """Importing the package warns, naming the date and the guide."""
    result = run("-c", "import ortex")

    assert result.returncode == 0
    assert "FutureWarning" in result.stderr
    assert ortex.RETIREMENT_DATE in result.stderr
    assert ortex.MIGRATION_GUIDE in result.stderr


def test_warning_points_at_the_importing_line() -> None:
    """The warning is attributed to the line that imports the package."""
    result = run("-c", "import ortex")

    assert "<string>:1: FutureWarning" in result.stderr


def test_warning_can_be_silenced_by_category() -> None:
    """A FutureWarning filter silences the notice."""
    result = run("-W", "ignore::FutureWarning", "-c", "import ortex")

    assert result.returncode == 0
    assert result.stderr == ""


def test_retirement_date() -> None:
    """The retirement date is the agreed one."""
    assert ortex.RETIREMENT_DATE == "2027-03-31"
