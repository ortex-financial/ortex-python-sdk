"""A real HTTP server on this machine for the end-to-end tests.

Nothing in this package is mocked. The client opens sockets, the clock is the real one, and the
server records the bytes that arrived, so these tests cover what the ``respx`` tests cannot: how
``httpx`` classifies a dropped or refused connection, what a timeout does to a request already
sent, and how long a wait really lasts. Each test scripts the replies it needs.
"""

from __future__ import annotations

import contextlib
import json
import socket
import sys
import threading
import time
from collections.abc import Iterator
from dataclasses import dataclass
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from typing import Any
from urllib.parse import parse_qs, urlsplit

import pytest

from ortex import Ortex
from tests.core.conftest import error_body, whoami_payload

API_PATH = "/api/v11/"
KEY = "e2e.key"


@dataclass(frozen=True)
class Reply:
    """What the server does with one request: answer, answer late, or hang up."""

    status: int = 200
    body: bytes = b""
    headers: tuple[tuple[str, str], ...] = ()
    delay: float = 0.0
    drop: bool = False


def json_reply(payload: Any, status: int = 200, *, headers: dict[str, str] | None = None, delay: float = 0.0) -> Reply:
    return Reply(
        status=status,
        body=json.dumps(payload).encode(),
        headers=(("Content-Type", "application/json"), *(headers or {}).items()),
        delay=delay,
    )


DROP = Reply(drop=True)


@dataclass(frozen=True)
class Arrival:
    """One request as the server received it. ``path`` is the raw path, still percent-encoded."""

    method: str
    path: str
    query: dict[str, list[str]]
    headers: dict[str, str]
    body: bytes
    at: float


class _Server(ThreadingHTTPServer):
    api: LocalApi

    def handle_error(self, request: Any, client_address: Any) -> None:
        """Keep a handler's failure for the fixture to report; a client that hung up is not one."""
        error = sys.exc_info()[1]
        if not isinstance(error, OSError):
            self.api.failures.append(repr(error))


class _Handler(BaseHTTPRequestHandler):
    protocol_version = "HTTP/1.1"
    server: _Server

    def log_message(self, format: str, *args: Any) -> None:
        return

    def _serve(self) -> None:
        if self.headers.get("Transfer-Encoding"):
            raise AssertionError("the test server reads a body by Content-Length and was sent a chunked one")
        length = int(self.headers.get("Content-Length") or 0)
        body = self.rfile.read(length) if length else b""
        reply = self.server.api.arrive(self.command, self.path, dict(self.headers.items()), body)
        if reply.delay:
            time.sleep(reply.delay)
        if reply.drop:
            self.close_connection = True
            with contextlib.suppress(OSError):
                self.connection.shutdown(socket.SHUT_RDWR)
            return
        try:
            self.send_response(reply.status)
            for name, value in reply.headers:
                self.send_header(name, value)
            self.send_header("Content-Length", str(len(reply.body)))
            self.end_headers()
            self.wfile.write(reply.body)
        except OSError:
            self.close_connection = True

    # The base class dispatches a request to the method named do_ and the HTTP method.
    do_GET = do_POST = do_PUT = do_PATCH = do_DELETE = _serve  # noqa: N815


class LocalApi:
    """An HTTP server on a free loopback port that answers from a script and records arrivals.

    A whoami reply is scripted from the start, with a rate high enough not to slow a test. Any
    other request without a script is answered 404 ``notFound``.
    """

    def __init__(self) -> None:
        self._lock = threading.Lock()
        self._scripts: dict[tuple[str, str], list[Reply]] = {}
        self._arrivals: list[Arrival] = []
        self.failures: list[str] = []
        self._server = _Server(("127.0.0.1", 0), _Handler)
        self._server.api = self
        self._thread = threading.Thread(target=self._server.serve_forever, kwargs={"poll_interval": 0.01}, daemon=True)
        self._thread.start()
        self.script("GET", "whoami/", json_reply(whoami_payload(rateLimit={"requests": 100, "per": "second"})))

    @property
    def url(self) -> str:
        """The API root, as a client's ``base_url``."""
        return f"http://127.0.0.1:{self._server.server_address[1]}{API_PATH}"

    def script(self, method: str, path: str, *replies: Reply) -> None:
        """Answer ``method`` on ``path`` under the API root with ``replies`` in turn; the last one repeats."""
        with self._lock:
            self._scripts[method, API_PATH + path] = list(replies)

    def arrive(self, method: str, target: str, headers: dict[str, str], body: bytes) -> Reply:
        parts = urlsplit(target)
        arrival = Arrival(
            method=method,
            path=parts.path,
            query=parse_qs(parts.query, keep_blank_values=True),
            headers={name.lower(): value for name, value in headers.items()},
            body=body,
            at=time.monotonic(),
        )
        with self._lock:
            self._arrivals.append(arrival)
            replies = self._scripts.get((method, parts.path))
            if not replies:
                return json_reply(error_body(404, "notFound", f"nothing scripted for {method} {parts.path}"), 404)
            return replies.pop(0) if len(replies) > 1 else replies[0]

    @property
    def arrivals(self) -> list[Arrival]:
        """Every request received so far, in order of arrival."""
        with self._lock:
            return list(self._arrivals)

    def received(self, method: str, path: str) -> list[Arrival]:
        """The requests received for ``method`` on ``path`` under the API root."""
        return [seen for seen in self.arrivals if (seen.method, seen.path) == (method, API_PATH + path)]

    def close(self) -> None:
        self._server.shutdown()
        self._server.server_close()
        self._thread.join(timeout=5)


@pytest.fixture
def server() -> Iterator[LocalApi]:
    api = LocalApi()
    try:
        yield api
    finally:
        api.close()
    assert api.failures == []


@pytest.fixture
def elsewhere() -> Iterator[LocalApi]:
    """A second server on another port: an origin the client must never send the key to."""
    api = LocalApi()
    try:
        yield api
    finally:
        api.close()
    assert api.failures == []


@pytest.fixture
def client(server: LocalApi) -> Iterator[Ortex]:
    """A client of the local server that retries once, so a test waits for one backoff at most."""
    with Ortex(api_key=KEY, base_url=server.url, timeout=5, max_retries=1) as instance:
        yield instance


def closed_port() -> int:
    """A loopback port nothing is listening on.

    The port is free when this returns and nothing holds it afterwards, so another process could
    take it before the test connects. A test that uses it checks the failure was a refused
    connection, so it cannot pass against whatever took the port.
    """
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as probe:
        probe.bind(("127.0.0.1", 0))
        port: int = probe.getsockname()[1]
    return port
