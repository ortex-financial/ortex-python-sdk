---
title: The client
sidebar_label: The client
description: Constructing ortex.Ortex, how it reads the key's limits from whoami, how it throttles and retries, and what it does when credits run out.
---

# The client

Everything starts from one object:

```python
import ortex

client = ortex.Ortex()                 # key from ORTEX_API_KEY
client = ortex.Ortex(api_key="...")    # or explicit
```

One key is one client. Several keys are several clients. The client holds a connection pool, so
create it once and reuse it; close it when you are done, or use it as a context manager:

```python
with ortex.Ortex() as scoped:
    scoped.stock("NYSE", "AMC").short.ctb(from_date="2026-01-01")
```

Constructing a client performs no network I/O.

`client.stock(...)` names an instrument; see [Naming a stock](instruments.md).

Every endpoint is a method on the client; see [Calling endpoints](endpoints.md). Underneath,
`client.fetch(method, path, params=...)` sends any request and returns an
[`OrtexResponse`](responses.md), and `client.request(...)` returns the decoded envelope as a
plain dict.

## Options

| Argument | Default | What it does |
|---|---|---|
| `api_key` | `ORTEX_API_KEY` | The key. Keys are issued at [app.ortex.com/apis](https://app.ortex.com/apis). |
| `timeout` | `30` | Seconds to wait for a connection and for each read. |
| `requests_per_second` | from whoami | Throttle at this rate instead of the key's own. |
| `max_retries` | `3` | Retries after the first attempt. |
| `max_retry_wait` | `60` | The longest single wait between attempts, in seconds. |
| `strict` | `False` | Raise instead of warn when the server ignored a parameter. |

## What the client learns from whoami

Before the first request the client calls `/whoami/` once, under a lock, and keeps the answer as
`client.key_info`: the plan, the rate limit, the credits remaining, the expiry, whether the key
may call the enterprise endpoints, and any region restriction. The call costs no credits but
counts against the rate limit like any other request.

```python
info = client.key_info
info.tier               # "Quant"
info.rate_limit         # RateLimit(requests=5, per="second")
info.credits_remaining  # 1234.5, or None on a plan that is not charged
info.expires_at         # datetime, or None
```

`client.refresh_key_info()` fetches it again. `client.credits_remaining` is updated from every
response that reports credits, so it is current without another whoami call.

Passing `requests_per_second` skips the whoami lookup for throttling; `client.key_info` still
fetches on demand.

## Throttling

The API allows a key `N` requests in any window of one unit, and the client never sends more than
that. A burst of `N` is allowed after a quiet period, which is also what the API allows. The
limiter is shared by every thread using the client, and it is correct under concurrency by
construction: the check and the reservation happen under one lock.

Several processes can share one key without being told about each other. Each response's
`RateLimit-Remaining` header gives the server's count for the key, and the client subtracts its
own requests to see everyone else's. Once per window it moves its share of the rate so that the
key's total use heads for 90%, by a step in proportion to its own part of that use. Processes
sharing a key settle on a split of it between them and take the rate back as the others stop. A
429 halves the client's share at once. A process alone on its key keeps the full rate.

In a simulation of clients sharing a 5-requests-per-second key, two, three and five processes
see about 4%, 8% and 15% of their requests answered with 429, against 17%, 29% and 44% without
the adaptation, while using 99% of the key. Each such 429 is retried after `Retry-After`. To avoid
them entirely, give each process a fixed part of the key's rate with `requests_per_second`.

## Retries

A request is sent again only when that cannot change the outcome. `GET`, `HEAD` and `PUT` get
the same answer however often they are sent, so they are retried after any transient failure:

| Response | Action |
|---|---|
| 429 | wait `Retry-After`, retry |
| any error the server marks `retryable`, with `Retry-After` | wait the header, retry |
| any error the server marks `retryable`, without `Retry-After` | exponential backoff with jitter |
| 5xx that is not the API's error envelope, such as a gateway page | exponential backoff with jitter |
| connection failure, timeout | exponential backoff with jitter |
| 403 `apiKeyDenylisted` | `KeyDenylistedError` at once, never retried |
| 402 `creditsExhausted` | `CreditsExhaustedError` at once, never retried |
| any other 4xx | raised at once |

A write (`POST`, `PATCH`, `DELETE`) is retried only when the server cannot have acted on it: the
API answered 429, or the connection was never made. After a timeout or a 5xx the first attempt
may have taken effect, and repeating a delete that worked would answer 404, so the error is
raised for your code to check.

`Retry-After` decides when; `retryable` decides whether. `max_retries` counts every retry. A
`Retry-After` longer than `max_retry_wait` is not slept on: the error is raised with
`retry_after` attached so your code can decide.

## When credits run out

After a 402 `creditsExhausted` the client refuses further metered requests locally, raising
`CreditsExhaustedError` without a network call, until `refresh_key_info()` reports credits. The
API denylists a key that keeps sending requests after a 402, with escalating durations, so a
retry loop in your code cannot earn that block through the SDK. `client.credits_exhausted` says
whether the breaker is open.

## Errors

Every error is an `ortex.OrtexError` with the fields of the API's error envelope, and the class
is chosen by the error code first and the HTTP status second. The full table, what each class
carries and which are retried are on [the errors page](errors.md).

## Logging

The SDK logs to the `ortex` logger: each request with its status, request id and credits at
`DEBUG`, each retry at `INFO`, and degraded conditions such as an open credits breaker at
`WARNING`. The key is never logged.

```python
import logging
logging.getLogger("ortex").setLevel(logging.DEBUG)
```

## Thread safety

One client may be shared by any number of threads. The throttler, the whoami cache and the
credits state are all protected, and the connection pool is thread-safe.
