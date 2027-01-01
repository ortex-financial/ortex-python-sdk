"""Exceptions raised by the SDK, built from the v11 error envelope.

Every error the SDK raises is an ``OrtexError``. HTTP errors carry the fields of the v11 error
envelope; transport failures carry a message and the underlying exception as ``__cause__``.

The subclass is chosen by ``error.code`` through ``BY_CODE`` first and by HTTP status through
``BY_STATUS`` second, with any other 5xx as ``ServerError``, so a code the SDK has never seen
degrades to the status-level class rather than to the base. Each code class subclasses its
status family, so ``except AccessDeniedError`` catches every 403 whatever its code. The two
registries are the single place a new code or status is added; the documentation table in
``docs/guide/errors.md`` is checked against them by a test.
"""

from __future__ import annotations

from datetime import UTC, datetime
from email.utils import parsedate_to_datetime
from typing import Any

import httpx

JsonDict = dict[str, Any]

BODY_EXCERPT_LIMIT = 2000


class OrtexError(Exception):
    """Base class of every error the SDK raises.

    Attributes mirror the v11 error envelope. On a transport failure or a body that is not the
    envelope, the envelope fields are ``None`` and ``body`` holds the raw text the server sent.

    Attributes:
        message: Human-readable description from the envelope, or the SDK's own wording.
        status: HTTP status code, or ``None`` when no response was received.
        code: Machine-readable error code from the envelope, or ``None``.
        details: Field-level validation problems, each ``{"field": ..., "issue": ...}``.
        request_id: The request id to quote to support, from the envelope or the response header.
        help: The envelope's help block (``summary``, ``url``, ``examples``), or ``None``.
        retryable: Whether the server says retrying the identical request could succeed.
        context: Structured facts about the condition, specific to ``code``.
        request: The parameters the server understood, when it got far enough to parse them.
        retry_after: Seconds the server asked the client to wait, from ``Retry-After``.
        body: Raw response text (at most 2000 characters) when the body was not the envelope.
    """

    def __init__(
        self,
        message: str,
        *,
        status: int | None = None,
        code: str | None = None,
        details: list[JsonDict] | None = None,
        request_id: str | None = None,
        help: JsonDict | None = None,
        retryable: bool = False,
        context: JsonDict | None = None,
        request: JsonDict | None = None,
        retry_after: float | None = None,
        body: str | None = None,
    ) -> None:
        super().__init__(message)
        self.message = message
        self.status = status
        self.code = code
        self.details = details
        self.request_id = request_id
        self.help = help
        self.retryable = retryable
        self.context = context
        self.request = request
        self.retry_after = retry_after
        self.body = body

    @property
    def help_url(self) -> str | None:
        """The documentation URL from the help block, when the server sent one."""
        url = self.help.get("url") if self.help else None
        return url if isinstance(url, str) and url else None

    @property
    def help_summary(self) -> str | None:
        """The one-line advice from the help block, when the server sent one."""
        summary = self.help.get("summary") if self.help else None
        return summary if isinstance(summary, str) and summary else None

    def __str__(self) -> str:
        """Code, message, request id and help URL: a pasted traceback is a complete support ticket."""
        label = " ".join(str(part) for part in (self.status, self.code) if part is not None)
        text = f"[{label}] {self.message}" if label else self.message
        extras = []
        if self.request_id:
            extras.append(f"request id {self.request_id}")
        if self.help_url:
            extras.append(f"see {self.help_url}")
        return f"{text} ({'; '.join(extras)})" if extras else text

    def _clone(self, message: str | None = None) -> OrtexError:
        """A fresh instance with the same fields, so a stored error can be raised again cleanly."""
        return type(self)(
            message if message is not None else self.message,
            status=self.status,
            code=self.code,
            details=self.details,
            request_id=self.request_id,
            help=self.help,
            retryable=self.retryable,
            context=self.context,
            request=self.request,
            retry_after=self.retry_after,
            body=self.body,
        )


# Raised by the SDK itself


class IgnoredParameterWarning(UserWarning):
    """The server did not apply a parameter that was sent, so the result does not reflect it."""


class IgnoredParameterError(OrtexError):
    """The server did not apply a parameter that was sent, and the client is ``strict``.

    Attributes:
        ignored: The parameters the server did not apply, each with its reason and note.
    """

    def __init__(self, message: str, *, ignored: tuple[Any, ...] = (), **fields: Any) -> None:
        fields.setdefault("status", 200)
        super().__init__(message, **fields)
        self.ignored = ignored

    def _clone(self, message: str | None = None) -> IgnoredParameterError:
        clone = super()._clone(message)
        assert isinstance(clone, IgnoredParameterError)
        clone.ignored = self.ignored
        return clone


# Transport


class TransportError(OrtexError):
    """No HTTP response was received: connection refused, DNS failure, protocol error."""


class RequestTimeout(TransportError, TimeoutError):  # noqa: N818
    """The request timed out. Also a built-in ``TimeoutError`` so generic handlers catch it."""


# 400 and 422


class ValidationError(OrtexError):
    """The request was malformed or a parameter was invalid (400 or 422). See ``details``."""


# 401


class AuthenticationError(OrtexError):
    """The key is missing, malformed or unknown (401), or no key was configured at all."""


# 402


class CreditsExhaustedError(OrtexError):
    """The key has no credits left this cycle (402 ``creditsExhausted``).

    This class covers every 402, whatever its code or body, because payment required means
    the same thing for the client in each case. After it the client refuses further metered
    requests locally until ``refresh_key_info()`` reports credits, and never retries, because a
    key that keeps sending after a 402 is denylisted by the API with escalating durations.
    ``context`` carries the credit position on ``creditsExhausted``:
    ``plan``, ``allowance``, ``used``, ``remaining``, ``requestCost``, ``cycleEndsAt``,
    ``renews``, ``subscriptionStatus`` and ``plansUrl``.
    """

    @property
    def cycle_ends_at(self) -> datetime | None:
        """When the current credit cycle ends, from the envelope context."""
        return _parse_datetime(self.context.get("cycleEndsAt") if self.context else None)

    @property
    def renews(self) -> bool | None:
        """Whether credits renew at the end of the cycle; ``None`` when the API does not know."""
        value = (self.context or {}).get("renews")
        return value if isinstance(value, bool) else None


# 403


class AccessDeniedError(OrtexError):
    """The key is valid but may not do this (403). The code classes below say why."""


class EndpointNotInPlanError(AccessDeniedError):
    """The key's plan does not include this endpoint (403 ``endpointNotInPlan``)."""


class AddOnRequiredError(AccessDeniedError):
    """This endpoint needs an add-on the owning account lacks (403 ``addOnRequired``).

    Upgrading the API plan does not help; the add-on is added to the account.
    """

    @property
    def required_add_on(self) -> str | None:
        """The add-on's name from the envelope context, such as ``options``."""
        value = (self.context or {}).get("requiredAddOn")
        return value if isinstance(value, str) and value else None


class InsufficientSubscriptionError(AccessDeniedError):
    """The subscription tier does not reach this endpoint (403 ``insufficientSubscription``).

    This is also what a retail key gets from the enterprise tree.
    """


class RegionRestrictedError(AccessDeniedError):
    """The key's data is limited to other regions (403 ``restrictedRegion``)."""


class RestrictedDateRangeError(AccessDeniedError):
    """The requested dates fall outside the key's allowed range (403 ``restrictedDateRange``)."""


class RestrictedInstrumentError(AccessDeniedError):
    """The instrument is outside the key's allowed set (403 ``restrictedInstrument``)."""


class SeriesNotAvailableError(AccessDeniedError):
    """The raw values of this alt data series cannot be redistributed (403 ``seriesNotAvailable``).

    The ORTEX-computed signals for the series are available instead.
    """


class KeyExpiredError(AccessDeniedError):
    """The key has passed its expiry (403 ``apiKeyExpired``)."""


class KeyRevokedError(AccessDeniedError):
    """The key has been revoked (403 ``apiKeyRevoked``)."""


class KeyDisabledError(AccessDeniedError):
    """The account owning the key is disabled (403 ``apiKeyDisabled``)."""


class KeyDenylistedError(AccessDeniedError):
    """The key is blocked (403 ``apiKeyDenylisted``). Never retried by the SDK.

    ``context`` carries the block: ``rejections``, ``block``, ``until`` and
    ``liftsOnCreditTopUp``.
    """

    @property
    def until(self) -> datetime | None:
        """When the block lifts, from the envelope context, or ``None`` when not stated."""
        return _parse_datetime(self.context.get("until") if self.context else None)

    @property
    def lifts_on_credit_top_up(self) -> bool:
        """Whether the block lifts when credits are topped up rather than at ``until``."""
        return (self.context or {}).get("liftsOnCreditTopUp") is True


# 404


class NotFoundError(OrtexError):
    """Nothing at that path (404)."""


class InstrumentNotFoundError(NotFoundError):
    """No instrument matched the identifier (404 ``instrumentNotFound``)."""


# 409


class ConflictError(OrtexError):
    """The request conflicts with the current state (409), such as a duplicate universe name."""


# 429


class RateLimitError(OrtexError):
    """The key's rate limit was exceeded (429) and the client did not wait it out. See ``retry_after``."""


# 5xx


class ServerError(OrtexError):
    """The API failed (5xx). Quote ``request_id`` to support."""


class DataServiceBusyError(ServerError):
    """A backing data service is busy (503 ``dataServiceBusy``); retried with ``Retry-After``."""


BY_CODE: dict[str, type[OrtexError]] = {
    "creditsExhausted": CreditsExhaustedError,
    "endpointNotInPlan": EndpointNotInPlanError,
    "addOnRequired": AddOnRequiredError,
    "insufficientSubscription": InsufficientSubscriptionError,
    "restrictedRegion": RegionRestrictedError,
    "restrictedDateRange": RestrictedDateRangeError,
    "restrictedInstrument": RestrictedInstrumentError,
    "seriesNotAvailable": SeriesNotAvailableError,
    "apiKeyExpired": KeyExpiredError,
    "apiKeyRevoked": KeyRevokedError,
    "apiKeyDisabled": KeyDisabledError,
    "apiKeyDenylisted": KeyDenylistedError,
    "instrumentNotFound": InstrumentNotFoundError,
    "dataServiceBusy": DataServiceBusyError,
}
"""The class for each documented code. Add a code here and in ``docs/guide/errors.md``."""

BY_STATUS: dict[int, type[OrtexError]] = {
    400: ValidationError,
    401: AuthenticationError,
    402: CreditsExhaustedError,
    403: AccessDeniedError,
    404: NotFoundError,
    409: ConflictError,
    422: ValidationError,
    429: RateLimitError,
}
"""The class for a status whose code is unknown. Any other 5xx is ``ServerError``."""


def error_class(status: int | None, code: str | None) -> type[OrtexError]:
    """The class for a response: by code, then by status, then ``ServerError`` for any 5xx."""
    if code is not None and code in BY_CODE:
        return BY_CODE[code]
    if status is not None and status in BY_STATUS:
        return BY_STATUS[status]
    if status is not None and status >= 500:
        return ServerError
    return OrtexError


def error_from_response(response: httpx.Response) -> OrtexError:
    """Build the error for a non-success response, whatever shape its body takes.

    A body that is not the error envelope, whether a list, a string, an HTML page or empty,
    produces the status-level class with the raw text attached. This function never raises.
    """
    status = response.status_code
    retry_after = parse_retry_after(response.headers.get("Retry-After"))
    header_request_id = response.headers.get("Ortex-Request-Id") or None
    payload = _json_or_none(response)
    envelope = payload.get("error") if isinstance(payload, dict) else None

    if not isinstance(envelope, dict):
        message = _message_from_loose_body(payload) or _excerpt(response.text) or f"HTTP {status}"
        return error_class(status, None)(
            f"HTTP {status}: {message}" if not message.startswith("HTTP ") else message,
            status=status,
            request_id=header_request_id,
            retry_after=retry_after,
            body=response.text[:BODY_EXCERPT_LIMIT] or None,
        )

    code = _string(envelope.get("code"))
    message = _string(envelope.get("message")) or f"HTTP {status}"
    details = envelope.get("details")
    return error_class(status, code)(
        message,
        status=status,
        code=code,
        details=[item for item in details if isinstance(item, dict)] if isinstance(details, list) else None,
        request_id=_string(envelope.get("requestId")) or header_request_id,
        help=_dict(envelope.get("help")),
        retryable=envelope.get("retryable") is True,
        context=_dict(envelope.get("context")),
        request=_dict(envelope.get("request")),
        retry_after=retry_after,
    )


def parse_retry_after(value: str | None) -> float | None:
    """Seconds from a ``Retry-After`` header, which is either a delay or an HTTP date."""
    if value is None:
        return None
    text = value.strip()
    try:
        return max(0.0, float(text))
    except ValueError:
        pass
    try:
        when = parsedate_to_datetime(text)
    except (TypeError, ValueError, IndexError, OverflowError):
        return None
    if when.tzinfo is None:
        when = when.replace(tzinfo=UTC)
    try:
        return max(0.0, (when - datetime.now(UTC)).total_seconds())
    except OverflowError:
        return None


def _parse_datetime(value: object) -> datetime | None:
    if not isinstance(value, str):
        return None
    try:
        parsed = datetime.fromisoformat(value)
    except ValueError:
        return None
    return parsed if parsed.tzinfo is not None else parsed.replace(tzinfo=UTC)


def _json_or_none(response: httpx.Response) -> Any:
    try:
        return response.json()
    except (ValueError, RecursionError):
        return None


def _message_from_loose_body(payload: Any) -> str | None:
    """A message from a body that is JSON but not the envelope, such as the 1.x shapes."""
    if isinstance(payload, dict):
        for key in ("error", "message", "detail"):
            value = payload.get(key)
            if isinstance(value, str) and value:
                return value
    return None


def _excerpt(text: str, limit: int = 200) -> str:
    text = " ".join(text.split())
    return text if len(text) <= limit else text[:limit] + "..."


def _string(value: object) -> str | None:
    return value if isinstance(value, str) and value else None


def _dict(value: object) -> JsonDict | None:
    return value if isinstance(value, dict) else None
