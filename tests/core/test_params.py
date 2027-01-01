from __future__ import annotations

from datetime import UTC, date, datetime

import pandas as pd
import pytest

from ortex import Ortex
from ortex._core.params import date_param, datetime_param, page_number, path_segment


class TestDateParam:
    def test_formats_dates_and_truncates_datetimes(self) -> None:
        assert date_param(date(2026, 1, 2)) == "2026-01-02"
        assert date_param(datetime(2026, 1, 2, 23, 59, tzinfo=UTC)) == "2026-01-02"

    def test_passes_strings_and_none_through(self) -> None:
        assert date_param("2026-01-02") == "2026-01-02"
        assert date_param("not a date") == "not a date"
        assert date_param(None) is None

    def test_rejects_other_types(self) -> None:
        with pytest.raises(TypeError, match="expected a date as str, date or datetime, not int"):
            date_param(20260102)  # type: ignore[arg-type]


class TestDatetimeParam:
    def test_formats_datetimes_with_their_offset(self) -> None:
        assert datetime_param(datetime(2026, 1, 2, 3, 4, 5, tzinfo=UTC)) == "2026-01-02T03:04:05+00:00"
        assert datetime_param(datetime(2026, 1, 2, 3, 4, 5)) == "2026-01-02T03:04:05"  # noqa: DTZ001

    def test_passes_strings_and_none_through(self) -> None:
        assert datetime_param("2026-01-02T00:00:00Z") == "2026-01-02T00:00:00Z"
        assert datetime_param(None) is None

    def test_rejects_other_types(self) -> None:
        with pytest.raises(TypeError, match="expected a timestamp as str or datetime, not date"):
            datetime_param(date(2026, 1, 2))  # type: ignore[arg-type]


class TestPathSegment:
    def test_accepts_strings_and_integers(self) -> None:
        assert path_segment("x", " AAPL ") == "AAPL"
        assert path_segment("x", 6684014) == "6684014"

    def test_accepts_an_integer_taken_from_a_dataframe(self) -> None:
        frame = pd.DataFrame({"ortexTid": [6684014]})

        assert path_segment("x", frame["ortexTid"].iloc[0]) == "6684014"

    @pytest.mark.parametrize(
        ("value", "message"),
        [("", "must not be empty"), ("a/b", "must not contain '/'"), ("..", "must not be a dot segment")],
    )
    def test_rejects_bad_values(self, value: str, message: str) -> None:
        with pytest.raises(ValueError, match=f"x {message}"):
            path_segment("x", value)

    @pytest.mark.parametrize("value", [None, 1.5, True, b"x"])
    def test_rejects_other_types(self, value: object) -> None:
        with pytest.raises(TypeError, match="x must be a string or an integer"):
            path_segment("x", value)


class TestPageNumber:
    def test_accepts_a_page_from_1_and_a_page_left_out(self) -> None:
        page_number(None)
        page_number(1)
        page_number(250)

    @pytest.mark.parametrize("value", [0, -1])
    def test_refuses_a_page_below_1(self, value: int) -> None:
        with pytest.raises(ValueError, match=f"page must be 1 or greater: {value}"):
            page_number(value)

    def test_refuses_a_page_below_1_taken_from_a_dataframe(self) -> None:
        frame = pd.DataFrame({"page": [0]})

        with pytest.raises(ValueError, match="page must be 1 or greater"):
            page_number(frame["page"].iloc[0])

    @pytest.mark.parametrize("value", [True, False])
    def test_refuses_a_bool(self, value: bool) -> None:
        with pytest.raises(TypeError, match="page must be an integer, not bool"):
            page_number(value)

    def test_leaves_any_other_value_to_the_api(self) -> None:
        page_number("0")
        page_number(1.5)


def test_handles_refuse_deletion(client: Ortex) -> None:
    handle = client.stock("NASDAQ", "AAPL")
    with pytest.raises(AttributeError, match="immutable"):
        del handle.identifier
