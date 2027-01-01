---
title: Errors
sidebar_label: Errors
description: Every exception the SDK raises, which API error code or status selects it, what it carries, and which ones are retried.
---

# Errors

Every error the SDK raises is an `ortex.OrtexError`. The class is chosen by the API's error
`code` first and by the HTTP status second, so a code the SDK has never seen still lands in the
right family: an unknown 403 is an `AccessDeniedError`, an unknown 5xx is a `ServerError`.
Every code class subclasses its status family, so `except ortex.AccessDeniedError` catches every
403 whatever its code.

```python
import ortex

client = ortex.Ortex()
try:
    client.request("GET", "stock/NASDAQ/AAPL/short/short_interest/", params={"from_date": "2026-01-01"})
except ortex.CreditsExhaustedError as exc:
    print(exc.cycle_ends_at, exc.help_url)
except ortex.AccessDeniedError as exc:
    print(exc.code, exc.help_summary)
except ortex.OrtexError as exc:
    print(exc)
```

## What every error carries

| Attribute | From | Meaning |
|---|---|---|
| `message` | envelope | Human-readable description. |
| `status` | HTTP | Status code; `None` when no response arrived. |
| `code` | envelope | Machine-readable code; `None` for transport errors and non-envelope bodies. |
| `details` | envelope | Field-level problems, each `{"field": ..., "issue": ...}`. |
| `request_id` | envelope or header | Quote it to support. |
| `help` | envelope | `summary`, `url` and `examples`; also `help_url` and `help_summary`. |
| `retryable` | envelope | Whether the server says the identical request could succeed later. |
| `context` | envelope | Structured facts specific to the code. |
| `request` | envelope | The parameters the server understood. |
| `retry_after` | header | Seconds the server asked the client to wait. |
| `body` | response | Raw text, when the body was not the envelope. |

The string form is a complete support ticket:

```text
[402 creditsExhausted] Your Trader plan's 10,000 credits for the cycle ending 2026-11-10 are used up (request id 1461981c-...; see https://app.ortex.com/apis/plans)
```

## Code and status table

The table is checked against the SDK's registry by a test, so it cannot drift from the code.

| Status | Code | Class | Retried |
|---|---|---|---|
| none | none | `TransportError` | backoff |
| none | none | `RequestTimeout` | backoff |
| 400 | any | `ValidationError` | no |
| 401 | any | `AuthenticationError` | no |
| 402 | `creditsExhausted` | `CreditsExhaustedError` | never; opens the credits breaker |
| 402 | any other | `CreditsExhaustedError` | never; opens the credits breaker |
| 403 | `endpointNotInPlan` | `EndpointNotInPlanError` | no |
| 403 | `addOnRequired` | `AddOnRequiredError` | no |
| 403 | `insufficientSubscription` | `InsufficientSubscriptionError` | no |
| 403 | `restrictedRegion` | `RegionRestrictedError` | no |
| 403 | `restrictedDateRange` | `RestrictedDateRangeError` | no |
| 403 | `restrictedInstrument` | `RestrictedInstrumentError` | no |
| 403 | `seriesNotAvailable` | `SeriesNotAvailableError` | no |
| 403 | `apiKeyExpired` | `KeyExpiredError` | no |
| 403 | `apiKeyRevoked` | `KeyRevokedError` | no |
| 403 | `apiKeyDisabled` | `KeyDisabledError` | no |
| 403 | `apiKeyDenylisted` | `KeyDenylistedError` | never |
| 403 | any other | `AccessDeniedError` | only when `retryable` |
| 404 | `instrumentNotFound` | `InstrumentNotFoundError` | no |
| 404 | any other | `NotFoundError` | no |
| 409 | any | `ConflictError` | no |
| 422 | any | `ValidationError` | no |
| 429 | any | `RateLimitError` | `Retry-After` |
| 503 | `dataServiceBusy` | `DataServiceBusyError` | `Retry-After` |
| 5xx | any other | `ServerError` | `retryable`, or backoff without an envelope |

"Retried" describes `GET`, `HEAD` and `PUT`; a write is retried only on a 429 or when the
connection was never made. The rules are in [the client page](client.md#retries).

The API's code vocabulary is closed, and most of it is one class per status: the forty
`invalid*` codes on 400 are all `ValidationError`, with the offending parameter in `details`;
`apiKeyMissing` and `apiKeyInvalid` on 401 are `AuthenticationError`; `indexNotFound`,
`universeNotFound`, `filerNotFound`, `insiderNotFound`, `pageOutOfRange` and `malformedUrl` on
404 are `NotFoundError`; `universeNameConflict` and `universeSizeExceeded` on 409 are
`ConflictError`. Every error keeps its `code`, so you can still branch on the exact one. The
published list is in the API reference under *Response & Error Codes*.

## Classes with extra attributes

| Class | Attribute | Meaning |
|---|---|---|
| `CreditsExhaustedError` | `cycle_ends_at` | When the current credit cycle ends. |
| `CreditsExhaustedError` | `renews` | Whether credits renew at the end of the cycle; `None` when unknown. |
| `AddOnRequiredError` | `required_add_on` | The add-on the account needs, such as `options`. |
| `KeyDenylistedError` | `until` | When the block lifts, when the API states it. |
| `KeyDenylistedError` | `lifts_on_credit_top_up` | Whether a top-up lifts the block instead. |
| `RateLimitError` | `retry_after` | Seconds the server asked for. |
| `ValidationError` | `details` | The fields the server rejected. |

The raw `context` is always available too.

## Bodies that are not the envelope

A gateway page, an empty body, a bare string or a JSON list still produces the status-level
class, with the text in `body` and a message that starts with the status:

```text
[502] HTTP 502: <html><body>Bad gateway</body></html>
```

The SDK never raises `AttributeError` or `KeyError` on a server response.

## Transport failures

`TransportError` means no response was received: connection refused, DNS failure, a dropped
connection. `RequestTimeout` is the timeout case; it is also a built-in `TimeoutError`, so a
generic `except TimeoutError` catches it. Both carry the underlying exception as `__cause__`.
