"""Normalizers for the values the generated methods put into a request.

Dates accept ``str``, ``date`` and ``datetime`` and go out as ``YYYY-MM-DD``; a ``datetime`` is
truncated to its date and the SDK never guesses a timezone. Path segments are validated the same
way everywhere a user-supplied value becomes part of a URL, and a ``page`` is checked against the
one bound that does not depend on the key: pages are counted from 1.
"""

from __future__ import annotations

from datetime import date, datetime
from numbers import Integral

DateLike = str | date | datetime
"""A calendar date as the API takes it: ``YYYY-MM-DD``, or a ``date`` or ``datetime`` to format."""

DateTimeLike = str | datetime
"""A timestamp as the API takes it: an ISO 8601 string, or a ``datetime`` to format."""


def date_param(value: DateLike | None) -> str | None:
    """Format a date parameter as ``YYYY-MM-DD``, or pass ``None`` through to be omitted.

    A ``datetime`` is truncated to its date. A string is sent as given; the API validates it.

    Raises:
        TypeError: The value is none of ``str``, ``date`` and ``datetime``.
    """
    if value is None or isinstance(value, str):
        return value
    if isinstance(value, datetime):
        return value.date().isoformat()
    if isinstance(value, date):
        return value.isoformat()
    raise TypeError(f"expected a date as str, date or datetime, not {type(value).__name__}")


def datetime_param(value: DateTimeLike | None) -> str | None:
    """Format a timestamp parameter as ISO 8601, or pass ``None`` through to be omitted.

    Raises:
        TypeError: The value is neither ``str`` nor ``datetime``.
    """
    if value is None or isinstance(value, str):
        return value
    if isinstance(value, datetime):
        return value.isoformat()
    raise TypeError(f"expected a timestamp as str or datetime, not {type(value).__name__}")


def path_segment(name: str, value: object) -> str:
    """Validate one user-supplied URL path segment and return it stripped.

    Accepts a string or an integer, including a NumPy integer taken from a DataFrame. Refuses an
    empty value, a ``/``, and a segment made only of dots, which an HTTP client would fold into
    the path.

    Raises:
        TypeError: The value is neither a string nor an integer.
        ValueError: The value is empty, contains ``/``, or is ``.`` or ``..``.
    """
    if isinstance(value, bool) or not isinstance(value, str | Integral):
        raise TypeError(f"{name} must be a string or an integer, not {type(value).__name__}")
    segment = str(value).strip()
    if not segment:
        raise ValueError(f"{name} must not be empty")
    if "/" in segment:
        raise ValueError(f"{name} must not contain '/': {value!r}")
    if segment.strip(".") == "":
        raise ValueError(f"{name} must not be a dot segment: {value!r}")
    return segment


def page_number(value: object) -> None:
    """Refuse a ``page`` that cannot name a page: pages are counted from 1.

    ``None`` is the parameter left out. Anything else that is not an integer is sent as given
    and the API answers it.

    Raises:
        TypeError: The value is a ``bool``.
        ValueError: The value is an integer below 1.
    """
    if isinstance(value, bool):
        raise TypeError("page must be an integer, not bool")
    if isinstance(value, Integral) and value < 1:
        raise ValueError(f"page must be 1 or greater: {value!r}")
