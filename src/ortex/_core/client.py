"""The client: one key, one connection pool, one throttler, one view of the key's credits."""

from __future__ import annotations

import logging
import math
import os
import threading
import time
from collections.abc import Callable
from typing import Any

import httpx

from ortex._core.errors import (
    AuthenticationError,
    CreditsExhaustedError,
    OrtexError,
    RequestTimeout,
    TransportError,
    error_from_response,
)
from ortex._core.key_info import FALLBACK_RATE_LIMIT, KeyInfo
from ortex._core.operations import bound_method
from ortex._core.response import OrtexResponse
from ortex._core.retry import RetryPolicy
from ortex._core.throttle import RateLimiter
from ortex._generated.enterprise import Enterprise
from ortex._generated.retail import Bulk, Market, Reference, StockSelector, Universes
from ortex._version import __version__

logger = logging.getLogger("ortex")

JsonDict = dict[str, Any]

DEFAULT_BASE_URL = "https://api.ortex.com/api/v11/"
DEFAULT_TIMEOUT = 30.0
USER_AGENT = f"ortex-python-sdk/{__version__}"
API_KEY_ENV = "ORTEX_API_KEY"
API_KEYS_URL = "https://app.ortex.com/apis"
DEFAULT_PORTS = {"http": 80, "https": 443}
LOOPBACK_HOSTS = frozenset({"localhost", "127.0.0.1", "::1"})


class Ortex:
    """A client for the ORTEX v11 API.

    The resource trees hang off it: ``client.stock(...)``, ``client.bulk``, ``client.market``,
    ``client.reference`` and ``client.universes`` for the retail API, and ``stock``, ``bulk``,
    ``market``, ``reference`` and ``logos`` under ``client.enterprise`` for the enterprise API.

    Construction performs no I/O. The first request that needs the key's rate limit calls
    ``/whoami/`` once, under a lock, and configures the throttler from it; pass
    ``requests_per_second`` to skip that lookup. The client is thread-safe and reusable, and
    should be closed when finished, either explicitly or as a context manager.

    Args:
        api_key: The API key. Read from ``ORTEX_API_KEY`` when omitted.
        base_url: The API root. Only for testing against another deployment. Must be ``https``
            unless the host is this machine, because the key is sent to it.
        timeout: Seconds to wait for a connection and for each read.
        requests_per_second: Throttle at this rate instead of the one whoami reports. Either
            way the client slows down after a 429 and speeds up again once the key is quiet.
        max_retries: Retries after the first attempt. A write is repeated only when the server
            cannot have acted on it.
        max_retry_wait: The longest single wait between attempts, in seconds.
        strict: Raise on parameters the server ignored instead of warning (read by the response
            layer).

    Raises:
        AuthenticationError: No key was passed and ``ORTEX_API_KEY`` is not set, or the key
            holds characters no key does.
        ValueError: A numeric argument is out of range, or ``base_url`` is not ``https``.
    """

    def __init__(
        self,
        api_key: str | None = None,
        *,
        base_url: str = DEFAULT_BASE_URL,
        timeout: float = DEFAULT_TIMEOUT,
        requests_per_second: float | None = None,
        max_retries: int = 3,
        max_retry_wait: float = 60.0,
        strict: bool = False,
    ) -> None:
        key = (api_key if api_key is not None else os.environ.get(API_KEY_ENV, "")).strip()
        if not key:
            raise AuthenticationError(
                f"No API key: pass api_key= or set {API_KEY_ENV}. Keys are issued at {API_KEYS_URL}"
            )
        if not (key.isascii() and key.isprintable()) or " " in key:
            raise AuthenticationError(
                "The API key holds a space, a line break or a character outside ASCII, which no key does; "
                "check how it was copied. It is not shown here."
            )
        _require_secure(base_url)
        if timeout <= 0:
            raise ValueError(f"timeout must be positive, not {timeout!r}")
        if max_retries < 0:
            raise ValueError(f"max_retries must not be negative, not {max_retries!r}")
        if max_retry_wait < 0:
            raise ValueError(f"max_retry_wait must not be negative, not {max_retry_wait!r}")

        self._base_url = base_url if base_url.endswith("/") else base_url + "/"
        self._timeout = float(timeout)
        self.strict = strict
        self._retry = RetryPolicy(max_retries=max_retries, max_retry_wait=max_retry_wait)
        self._rate_overridden = requests_per_second is not None
        self._limiter = (
            RateLimiter.from_rate(requests_per_second)
            if requests_per_second is not None
            else RateLimiter(FALLBACK_RATE_LIMIT.requests, FALLBACK_RATE_LIMIT.window)
        )
        self._http = httpx.Client(
            base_url=self._base_url,
            timeout=self._timeout,
            headers={"Ortex-Api-Key": key, "Accept": "application/json", "User-Agent": USER_AGENT},
        )
        self._whoami_lock = threading.Lock()
        self._whoami_attempts = 0
        self._whoami_failure: OrtexError | None = None
        self._state_lock = threading.Lock()
        self._key_info: KeyInfo | None = None
        self._credits_remaining: float | None = None
        self._credits_exhausted: CreditsExhaustedError | None = None
        self.stock = StockSelector(self)
        self.bulk = Bulk(self)
        self.market = Market(self)
        self.reference = Reference(self)
        self.universes = Universes(self)
        self.enterprise = Enterprise(self)

    def __repr__(self) -> str:
        return f"Ortex(base_url={getattr(self, '_base_url', None)!r})"

    def __enter__(self) -> Ortex:
        return self

    def __exit__(self, *exc_info: object) -> None:
        self.close()

    def close(self) -> None:
        """Close the connection pool. The client cannot be used afterwards."""
        self._http.close()

    @property
    def base_url(self) -> str:
        """The API root every path is resolved against, with a trailing slash."""
        return self._base_url

    @property
    def timeout(self) -> float:
        """The request timeout in seconds."""
        return self._timeout

    @property
    def key_info(self) -> KeyInfo:
        """What whoami says about the key, fetched once and cached. See ``refresh_key_info``."""
        return self._load_key_info(force=False)

    def refresh_key_info(self) -> KeyInfo:
        """Fetch whoami again, reapply its rate limit and, if credits are back, resume metered requests."""
        return self._load_key_info(force=True)

    @property
    def credits_remaining(self) -> float | None:
        """Credits left as last reported by any response or by whoami; ``None`` until one has said."""
        with self._state_lock:
            return self._credits_remaining

    @property
    def credits_exhausted(self) -> bool:
        """Whether the client is refusing metered requests after a 402 ``creditsExhausted``."""
        with self._state_lock:
            return self._credits_exhausted is not None

    def method(self, operation_id: str, /, **path_parameters: str | int) -> Callable[..., OrtexResponse]:
        """The endpoint method for an operation id, bound to this client. Performs no I/O.

        ``client.method("stock_ctb_retrieve", namespace="NYSE", identifier="AMC")`` is
        ``client.stock("NYSE", "AMC").short.ctb``: the same method, reached by the id the API's
        specification gives the endpoint. ``ortex.OPERATIONS`` lists the ids, and each entry's
        ``parameters`` names the path parameters to pass here and the keywords the method takes.

        Args:
            operation_id: An id in ``ortex.OPERATIONS``.
            **path_parameters: The operation's path parameters, by name: ``namespace`` and
                ``identifier`` for a stock endpoint, ``universe_name`` for a universe, none for
                most others. They are validated as the tree validates them.

        Returns:
            The bound method. Call it with the operation's other parameters as keywords.

        Raises:
            ValueError: No operation has that id, or the operation has no generated method, in
                which case the message gives the reason from ``ortex.EXCLUDED_OPERATIONS``. Also
                a path parameter that is empty, contains ``/``, or is ``.`` or ``..``.
            TypeError: A path parameter is missing, one was passed that the operation's path
                does not have, or one is neither a string nor an integer.
        """
        return bound_method(self, operation_id, path_parameters)

    def fetch(
        self,
        method: str,
        path: str,
        *,
        params: dict[str, Any] | None = None,
        json: Any = None,
        metered: bool = True,
    ) -> OrtexResponse:
        """Send one request and return the envelope as an ``OrtexResponse``.

        Takes the same arguments as ``request``. The response warns, or raises when the client
        is ``strict``, if the server ignored a parameter, and can walk the following pages.
        """
        self._ensure_rate_configured()
        body, request_id = self._exchange(method, path, params=self._cap_page_size(params), json=json, metered=metered)
        return OrtexResponse(body, client=self, metered=metered, strict=self.strict, request_id=request_id)

    def request(
        self,
        method: str,
        path: str,
        *,
        params: dict[str, Any] | None = None,
        json: Any = None,
        metered: bool = True,
    ) -> JsonDict:
        """Send one request and return the decoded v11 envelope.

        Args:
            method: HTTP method. ``GET``, ``HEAD`` and ``PUT`` are retried after any transient
                failure; other methods only when the server cannot have acted on the request.
            path: A path relative to ``base_url``, or an absolute URL under it such as a
                pagination link.
            params: Query parameters; a ``None`` value is omitted.
            json: A JSON body, for the few write endpoints.
            metered: Whether the endpoint charges credits. Metered requests are refused
                locally while the key's credits are exhausted.

        Returns:
            The envelope as sent by the server: ``request``, ``instrument``, ``resolved``,
            ``ignored``, ``pagination``, ``data`` and ``meta``, those present.

        Raises:
            OrtexError: Any failure, as the subclass the error code or status selects.
            ValueError: An absolute URL outside ``base_url``.
        """
        self._ensure_rate_configured()
        return self._send(method, path, params=self._cap_page_size(params), json=json, metered=metered)

    def _cap_page_size(self, params: dict[str, Any] | None) -> dict[str, Any] | None:
        """Lower ``page_size`` to the key's ``maxPageSize`` when whoami has reported one.

        Only where the walk starts at the first page. With a later ``page`` a smaller page would
        hold other rows than the ones asked for, so the value is sent as given and the API
        answers it.
        """
        requested = params.get("page_size") if params else None
        info = self._key_info
        if (
            info is None
            or info.max_page_size is None
            or isinstance(requested, bool)
            or not isinstance(requested, int)
            or requested <= info.max_page_size
            or (params or {}).get("page") not in (None, 1)
        ):
            return params
        logger.warning(
            "page_size %d exceeds the key's maximum of %d; sending %d",
            requested,
            info.max_page_size,
            info.max_page_size,
        )
        return {**(params or {}), "page_size": info.max_page_size}

    def _ensure_rate_configured(self) -> None:
        if not self._rate_overridden and self._key_info is None:
            self._load_key_info(force=False)

    def _load_key_info(self, *, force: bool) -> KeyInfo:
        """Fetch whoami under a lock, once for every thread that was waiting on the same attempt.

        A thread that queued behind an attempt that failed raises that attempt's error rather than
        sending whoami again, so twenty threads behind a failing whoami cost one request and its
        retries, not twenty. The next call after that failure tries again, and so does a forced
        refresh, which always sends its own request.
        """
        attempts_seen = self._whoami_attempts
        with self._whoami_lock:
            if self._key_info is not None and not force:
                return self._key_info
            failure = self._whoami_failure
            if not force and failure is not None and self._whoami_attempts != attempts_seen:
                raise failure._clone()
            self._whoami_failure = None
            try:
                envelope = self._send("GET", "whoami/", params=None, json=None, metered=False)
                data = envelope.get("data")
                if not isinstance(data, dict):
                    raise OrtexError("whoami returned no data block", status=200, body=str(envelope)[:200])
                info = KeyInfo.from_payload(data)
            except OrtexError as error:
                self._whoami_failure = error
                raise
            finally:
                self._whoami_attempts += 1
            with self._state_lock:
                self._key_info = info
                if not self._rate_overridden:
                    self._limiter.reconfigure(info.rate_limit.requests, info.rate_limit.window)
                if info.credits_remaining is not None or force:
                    self._credits_remaining = info.credits_remaining
                if self._credits_exhausted is not None and (
                    info.credits_remaining is None or info.credits_remaining > 0
                ):
                    self._credits_exhausted = None
                    logger.info("credits available again (%s); metered requests resume", info.credits_remaining)
            logger.debug(
                "whoami: tier %s, rate limit %s, credits %s", info.tier, info.rate_limit, info.credits_remaining
            )
            return info

    def _send(
        self,
        method: str,
        path: str,
        *,
        params: dict[str, Any] | None,
        json: Any,
        metered: bool,
    ) -> JsonDict:
        return self._exchange(method, path, params=params, json=json, metered=metered)[0]

    def _exchange(
        self,
        method: str,
        path: str,
        *,
        params: dict[str, Any] | None,
        json: Any,
        metered: bool,
    ) -> tuple[JsonDict, str | None]:
        """Send with throttling and retries; return the envelope and its ``Ortex-Request-Id``."""
        method = method.upper()
        query = {name: value for name, value in (params or {}).items() if value is not None}
        url = self._resolve(path)
        if query:
            url = url.copy_merge_params(query)
        attempt = 0
        while True:
            if metered:
                self._refuse_if_exhausted()
            self._limiter.acquire()
            if metered:
                self._refuse_if_exhausted()
            error: OrtexError
            cause: BaseException | None = None
            unsent = False
            try:
                response = self._http.request(method, url, json=json)
            except httpx.TimeoutException as exc:
                cause = exc
                unsent = isinstance(exc, httpx.ConnectTimeout | httpx.PoolTimeout)
                error = RequestTimeout(f"{method} {path} timed out after {self._timeout:g}s")
            except httpx.HTTPError as exc:
                cause = exc
                unsent = isinstance(exc, httpx.ConnectError)
                error = TransportError(f"{method} {path} failed: {exc}")
            else:
                self._observe_rate_headers(response)
                if response.is_success:
                    return self._accept(response, method, path)
                error = error_from_response(response)
                if error.status == 429 and self._limiter.back_off():
                    logger.info(
                        "429: something else is using this key's rate limit; slowing to %.3g requests per second",
                        self._limiter.rate,
                    )
                if isinstance(error, CreditsExhaustedError):
                    self._trip_breaker(error)
                logger.debug("%s %s -> %s", method, path, error)

            attempt += 1
            wait = self._retry.wait_before_retry(error, attempt, method, unsent=unsent)
            if wait is None:
                raise error from cause
            logger.info(
                "%s %s: %s; retry %d of %d in %.1fs",
                method,
                path,
                error,
                attempt,
                self._retry.max_retries,
                wait,
            )
            if error.status == 429:
                self._limiter.observe(0, wait, force=True)
            else:
                time.sleep(wait)

    def _resolve(self, path: str) -> httpx.URL:
        """The URL a relative path or a pagination link names, refusing anything outside ``base_url``.

        The key travels in a header on every request, so an absolute URL is compared with the
        base as parsed: scheme, host and port must be the same and the path must be under the
        base path. What is sent is the base with that path and query, so the origin of a request
        is never taken from the argument. A relative path is always sent to the base.
        """
        try:
            url = httpx.URL(path)
        except httpx.InvalidURL as exc:
            raise ValueError(f"{path!r} is not a valid URL: {exc}") from exc
        if url.is_relative_url:
            return httpx.URL(path.lstrip("/"))
        base = self._http.base_url
        if _origin(url) != _origin(base) or not url.raw_path.startswith(base.raw_path):
            raise ValueError(f"{path!r} is not under {self._base_url}")
        return base.copy_with(raw_path=url.raw_path)

    def _accept(self, response: httpx.Response, method: str, path: str) -> tuple[JsonDict, str | None]:
        request_id = response.headers.get("Ortex-Request-Id")
        try:
            body = response.json()
        except (ValueError, RecursionError):
            content_type = response.headers.get("Content-Type", "unknown")
            raise OrtexError(
                f"{method} {path} returned {content_type} instead of JSON",
                status=response.status_code,
                request_id=request_id,
                body=response.text[:2000] or None,
            ) from None
        if not isinstance(body, dict):
            raise OrtexError(
                f"{method} {path} returned a JSON {type(body).__name__} instead of the v11 envelope",
                status=response.status_code,
                request_id=request_id,
                body=response.text[:2000] or None,
            )
        used, remaining = self._record_credits(body)
        logger.debug(
            "%s %s -> %d, request id %s, credits used %s remaining %s",
            method,
            path,
            response.status_code,
            request_id,
            used,
            remaining,
        )
        return body, request_id

    def _record_credits(self, body: JsonDict) -> tuple[float | None, float | None]:
        meta = body.get("meta")
        credits = meta.get("credits") if isinstance(meta, dict) else None
        if not isinstance(credits, dict):
            return None, None
        used = _number(credits.get("used"))
        remaining = _number(credits.get("remaining"))
        if remaining is not None:
            with self._state_lock:
                self._credits_remaining = remaining
        return used, remaining

    def _observe_rate_headers(self, response: httpx.Response) -> None:
        """Tighten the limiter to the server's count, never holding back longer than ``max_retry_wait``.

        ``RateLimit-Reset`` is a number of seconds. A value that is not one, or one far larger
        than any window, is a header the client cannot act on, so it is bounded like every other
        wait the server asks for.
        """
        remaining = _int_header(response, "RateLimit-Remaining")
        reset = _number_header(response, "RateLimit-Reset")
        if remaining is not None and reset is not None:
            self._limiter.observe(remaining, min(reset, self._retry.max_retry_wait))

    def _trip_breaker(self, error: CreditsExhaustedError) -> None:
        with self._state_lock:
            self._credits_remaining = 0.0
            if self._credits_exhausted is None:
                self._credits_exhausted = error
                logger.warning(
                    "credits exhausted; metered requests are refused until refresh_key_info() reports credits"
                )

    def _refuse_if_exhausted(self) -> None:
        with self._state_lock:
            stored = self._credits_exhausted
        if stored is not None:
            raise stored._clone(
                f"{stored.message} (not sent: the client refuses metered requests until "
                "refresh_key_info() reports credits)"
            )


def _require_secure(base_url: str) -> None:
    """Refuse a base URL that would send the key in clear text to another machine."""
    try:
        url = httpx.URL(base_url)
    except httpx.InvalidURL as exc:
        raise ValueError(f"base_url {base_url!r} is not a valid URL: {exc}") from exc
    if url.scheme != "https" and not (url.scheme == "http" and url.host in LOOPBACK_HOSTS):
        raise ValueError(f"base_url must be https, not {base_url!r}: the API key is sent to it")


def _origin(url: httpx.URL) -> tuple[str, str, int | None]:
    """Scheme, host and port, with the scheme's default port filled in."""
    return url.scheme, url.host, url.port or DEFAULT_PORTS.get(url.scheme)


def _number(value: object) -> float | None:
    if isinstance(value, bool) or not isinstance(value, int | float):
        return None
    return float(value)


def _int_header(response: httpx.Response, name: str) -> int | None:
    value = response.headers.get(name)
    if value is None:
        return None
    try:
        return int(value.strip())
    except ValueError:
        return None


def _number_header(response: httpx.Response, name: str) -> float | None:
    """A header as a finite number that is not negative, or ``None`` when it is anything else."""
    value = response.headers.get(name)
    if value is None:
        return None
    try:
        number = float(value.strip())
    except ValueError:
        return None
    return number if math.isfinite(number) and number >= 0 else None
