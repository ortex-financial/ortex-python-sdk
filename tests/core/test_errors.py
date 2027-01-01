from __future__ import annotations

import re
from datetime import UTC, datetime, timedelta
from email.utils import format_datetime
from pathlib import Path
from typing import Any

import httpx
import pytest

import ortex
from ortex import (
    AccessDeniedError,
    AddOnRequiredError,
    AuthenticationError,
    ConflictError,
    CreditsExhaustedError,
    DataServiceBusyError,
    EndpointNotInPlanError,
    InstrumentNotFoundError,
    InsufficientSubscriptionError,
    KeyDenylistedError,
    KeyDisabledError,
    KeyExpiredError,
    KeyRevokedError,
    NotFoundError,
    OrtexError,
    RateLimitError,
    RegionRestrictedError,
    RequestTimeout,
    RestrictedDateRangeError,
    RestrictedInstrumentError,
    SeriesNotAvailableError,
    ServerError,
    TransportError,
    ValidationError,
)
from ortex._core import errors
from tests.core.conftest import error_body

DOCS_TABLE = Path(__file__).parents[2] / "docs" / "guide" / "errors.md"


def response(
    status: int, body: Any = None, *, text: str | None = None, headers: dict[str, str] | None = None
) -> httpx.Response:
    if text is not None:
        return httpx.Response(status, text=text, headers=headers)
    return httpx.Response(status, json=body, headers=headers)


# One row per documented code: status, code, class, and the family the class belongs to.
DOCUMENTED_CODES: list[tuple[int, str, type[OrtexError], type[OrtexError]]] = [
    (402, "creditsExhausted", CreditsExhaustedError, CreditsExhaustedError),
    (403, "endpointNotInPlan", EndpointNotInPlanError, AccessDeniedError),
    (403, "addOnRequired", AddOnRequiredError, AccessDeniedError),
    (403, "insufficientSubscription", InsufficientSubscriptionError, AccessDeniedError),
    (403, "restrictedRegion", RegionRestrictedError, AccessDeniedError),
    (403, "restrictedDateRange", RestrictedDateRangeError, AccessDeniedError),
    (403, "restrictedInstrument", RestrictedInstrumentError, AccessDeniedError),
    (403, "seriesNotAvailable", SeriesNotAvailableError, AccessDeniedError),
    (403, "apiKeyExpired", KeyExpiredError, AccessDeniedError),
    (403, "apiKeyRevoked", KeyRevokedError, AccessDeniedError),
    (403, "apiKeyDisabled", KeyDisabledError, AccessDeniedError),
    (403, "apiKeyDenylisted", KeyDenylistedError, AccessDeniedError),
    (404, "instrumentNotFound", InstrumentNotFoundError, NotFoundError),
    (503, "dataServiceBusy", DataServiceBusyError, ServerError),
]

# Codes the API documents by example only: they land in the status-level class.
STATUS_LEVEL_CODES: list[tuple[int, str, type[OrtexError]]] = [
    (400, "invalidDateRange", ValidationError),
    (400, "invalidTtl", ValidationError),
    (401, "apiKeyMissing", AuthenticationError),
    (401, "apiKeyInvalid", AuthenticationError),
    (403, "brandNewCode", AccessDeniedError),
    (404, "malformedUrl", NotFoundError),
    (409, "universeNameConflict", ConflictError),
    (409, "universeSizeExceeded", ConflictError),
    (422, "invalidParameter", ValidationError),
    (429, "rateLimitExceeded", RateLimitError),
    (500, "internalServerError", ServerError),
    (502, "badGateway", ServerError),
    (503, "logoServiceUnavailable", ServerError),
    (405, "methodNotAllowed", OrtexError),
    (418, "teapot", OrtexError),
]


@pytest.mark.parametrize(("status", "code", "cls", "family"), DOCUMENTED_CODES, ids=lambda v: getattr(v, "__name__", v))
def test_every_documented_code_selects_its_class(
    status: int, code: str, cls: type[OrtexError], family: type[OrtexError]
) -> None:
    body = error_body(status, code, f"{code} happened", context={"k": "v"}, retryable=status == 503)

    error = errors.error_from_response(response(status, body, headers={"Retry-After": "4"}))

    assert type(error) is cls
    assert isinstance(error, family)
    assert isinstance(error, OrtexError)
    assert error.status == status
    assert error.code == code
    assert error.message == f"{code} happened"
    assert error.request_id == "req-1"
    assert error.help_url == f"https://docs.ortex.com/errors#{code}"
    assert error.retryable is (status == 503)
    assert error.context == {"k": "v"}
    assert error.retry_after == 4.0
    assert (
        str(error) == f"[{status} {code}] {code} happened (request id req-1; see https://docs.ortex.com/errors#{code})"
    )


@pytest.mark.parametrize(("status", "code", "cls"), STATUS_LEVEL_CODES, ids=lambda v: getattr(v, "__name__", v))
def test_an_unregistered_code_degrades_to_the_status_class(status: int, code: str, cls: type[OrtexError]) -> None:
    error = errors.error_from_response(response(status, error_body(status, code)))

    assert type(error) is cls
    assert error.code == code
    assert error.status == status


def test_the_docs_table_matches_the_registry() -> None:
    rows = re.findall(
        r"^\| (\S+) \| (.+?) \| `(\w+)` \| .+ \|$", DOCS_TABLE.read_text(encoding="utf-8"), flags=re.MULTILINE
    )
    assert rows, "the code and status table was not found"

    documented_codes: dict[str, str] = {}
    documented_statuses: dict[int, str] = {}
    for status, code, cls in rows:
        if code.startswith("`"):
            documented_codes[code.strip("`")] = cls
        elif status.isdigit():
            documented_statuses[int(status)] = cls

    assert documented_codes == {code: cls.__name__ for code, cls in errors.BY_CODE.items()}
    assert documented_statuses == {status: cls.__name__ for status, cls in errors.BY_STATUS.items()}
    assert {cls for status, _, cls in rows if status == "none"} == {"TransportError", "RequestTimeout"}
    assert {cls for _, _, cls in rows} <= set(ortex.__all__)


def test_every_registered_class_is_exported() -> None:
    registered = (
        set(errors.BY_CODE.values()) | set(errors.BY_STATUS.values()) | {ServerError, TransportError, RequestTimeout}
    )

    for cls in registered:
        assert cls.__name__ in ortex.__all__
        assert getattr(ortex, cls.__name__) is cls


def test_error_class_order_is_code_then_status_then_5xx() -> None:
    assert errors.error_class(200, "dataServiceBusy") is DataServiceBusyError
    assert errors.error_class(403, None) is AccessDeniedError
    assert errors.error_class(599, None) is ServerError
    assert errors.error_class(None, None) is OrtexError
    assert errors.error_class(None, "creditsExhausted") is CreditsExhaustedError


def test_envelope_fields_are_carried() -> None:
    body = error_body(
        402,
        "creditsExhausted",
        "No credits left",
        details=[{"field": "page_size", "issue": "too large"}, "not a dict"],
        context={"plan": "Quant", "remaining": 0, "cycleEndsAt": "2026-11-10T00:00:00Z", "renews": True},
        request={"page_size": 5000},
        retryable=False,
    )

    error = errors.error_from_response(response(402, body, headers={"Ortex-Request-Id": "hdr-1"}))

    assert type(error) is CreditsExhaustedError
    assert error.details == [{"field": "page_size", "issue": "too large"}]
    assert error.request_id == "req-1"
    assert error.help_summary is None
    assert error.request == {"page_size": 5000}
    assert error.retry_after is None
    assert error.body is None
    assert error.cycle_ends_at == datetime(2026, 11, 10, tzinfo=UTC)
    assert error.renews is True


def test_credits_exhausted_without_context() -> None:
    error = CreditsExhaustedError("gone", status=402, code="creditsExhausted")

    assert error.cycle_ends_at is None
    assert error.renews is None
    assert CreditsExhaustedError("gone", context={"renews": False}).renews is False


def test_add_on_required_names_the_add_on() -> None:
    body = error_body(403, "addOnRequired", context={"requiredAddOn": "options"})

    error = errors.error_from_response(response(403, body))

    assert type(error) is AddOnRequiredError
    assert error.required_add_on == "options"
    assert AddOnRequiredError("x").required_add_on is None


def test_help_summary_is_read() -> None:
    body = error_body(401, "apiKeyMissing", help={"summary": "Send Ortex-Api-Key.", "url": None, "examples": []})

    error = errors.error_from_response(response(401, body))

    assert error.help_summary == "Send Ortex-Api-Key."
    assert error.help_url is None
    assert str(error) == "[401 apiKeyMissing] Something went wrong (request id req-1)"


def test_request_id_falls_back_to_the_header() -> None:
    body = error_body(500, "internalServerError", requestId=None)

    error = errors.error_from_response(response(500, body, headers={"Ortex-Request-Id": "hdr-1"}))

    assert type(error) is ServerError
    assert error.request_id == "hdr-1"


@pytest.mark.parametrize("value", ["true", "false", 1, [True], {"retry": True}])
def test_only_a_json_true_marks_an_error_retryable(value: object) -> None:
    body = error_body(503, "dataServiceBusy", retryable=value)

    error = errors.error_from_response(response(503, body))

    assert type(error) is DataServiceBusyError
    assert error.retryable is False


def test_denylisted_carries_until_and_top_up_flag() -> None:
    body = error_body(
        403,
        "apiKeyDenylisted",
        context={"until": "2026-11-05T00:00:00Z", "liftsOnCreditTopUp": True, "block": 2},
        retryable=True,
    )

    error = errors.error_from_response(response(403, body))

    assert type(error) is KeyDenylistedError
    assert error.until == datetime(2026, 11, 5, tzinfo=UTC)
    assert error.lifts_on_credit_top_up is True
    assert error.retryable is True


def test_denylisted_without_context_has_no_until() -> None:
    error = KeyDenylistedError("blocked", status=403, code="apiKeyDenylisted")
    assert error.until is None
    assert error.lifts_on_credit_top_up is False

    error = KeyDenylistedError("blocked", status=403, code="apiKeyDenylisted", context={"until": "soon"})
    assert error.until is None


def test_retry_after_header_is_read_in_seconds_and_as_a_date() -> None:
    error = errors.error_from_response(
        response(429, error_body(429, "rateLimitExceeded"), headers={"Retry-After": "7"})
    )
    assert error.retry_after == 7.0

    when = datetime.now(UTC) + timedelta(seconds=30)
    error = errors.error_from_response(
        response(429, error_body(429, "rateLimitExceeded"), headers={"Retry-After": format_datetime(when, usegmt=True)})
    )
    assert error.retry_after is not None
    assert 25.0 <= error.retry_after <= 30.0


@pytest.mark.parametrize(
    ("value", "expected"),
    [
        (None, None),
        ("3", 3.0),
        (" 2.5 ", 2.5),
        ("-4", 0.0),
        ("Thu, 01 Jan 2015 00:00:00 GMT", 0.0),
        ("not a date", None),
    ],
)
def test_parse_retry_after(value: str | None, expected: float | None) -> None:
    assert errors.parse_retry_after(value) == expected


@pytest.mark.parametrize(
    ("status", "kwargs", "expected_message", "cls"),
    [
        (
            502,
            {"text": "<html><body>Bad gateway</body></html>"},
            "HTTP 502: <html><body>Bad gateway</body></html>",
            ServerError,
        ),
        (503, {"text": ""}, "HTTP 503", ServerError),
        (400, {"body": ["not", "an", "envelope"]}, 'HTTP 400: ["not","an","envelope"]', ValidationError),
        (400, {"body": "just a string"}, 'HTTP 400: "just a string"', ValidationError),
        (404, {"body": {"error": "Not found"}}, "HTTP 404: Not found", NotFoundError),
        (404, {"body": {"detail": "Not found"}}, "HTTP 404: Not found", NotFoundError),
        (500, {"body": {"message": "Boom"}}, "HTTP 500: Boom", ServerError),
        (500, {"body": {"error": {"message": 42}}}, "HTTP 500", ServerError),
        (418, {"text": "short and stout"}, "HTTP 418: short and stout", OrtexError),
    ],
)
def test_non_envelope_bodies_produce_a_sensible_error(
    status: int, kwargs: dict[str, Any], expected_message: str, cls: type[OrtexError]
) -> None:
    error = errors.error_from_response(response(status, **kwargs))

    assert type(error) is cls
    assert error.status == status
    assert error.message == expected_message
    assert error.code is None
    assert str(error) == f"[{status}] {expected_message}"
    if kwargs.get("text"):
        assert error.body == kwargs["text"]


def test_non_envelope_status_level_class_still_applies() -> None:
    error = errors.error_from_response(response(429, text="Too many", headers={"Retry-After": "1"}))

    assert type(error) is RateLimitError
    assert error.retry_after == 1.0


def test_long_bodies_are_truncated() -> None:
    error = errors.error_from_response(response(500, text="x" * 5000))

    assert error.body is not None
    assert len(error.body) == errors.BODY_EXCERPT_LIMIT
    assert error.message.endswith("...")


def test_timeout_is_a_transport_error_and_a_builtin_timeout() -> None:
    error = RequestTimeout("GET x timed out")

    assert isinstance(error, TransportError)
    assert isinstance(error, OrtexError)
    assert isinstance(error, TimeoutError)
    assert str(error) == "GET x timed out"


def test_clone_keeps_every_field_and_may_change_the_message() -> None:
    original = errors.error_from_response(
        response(402, error_body(402, "creditsExhausted", context={"plan": "Quant"}), headers={"Retry-After": "3"})
    )

    clone = original._clone("new message")

    assert type(clone) is type(original)
    assert clone is not original
    assert clone.message == "new message"
    assert (clone.status, clone.code, clone.context, clone.retry_after, clone.request_id) == (
        402,
        "creditsExhausted",
        {"plan": "Quant"},
        3.0,
        "req-1",
    )
    assert original._clone().message == original.message


def test_help_url_requires_a_string() -> None:
    assert OrtexError("x", help={"url": None}).help_url is None
    assert OrtexError("x", help={"url": ""}).help_url is None
    assert OrtexError("x").help_url is None
