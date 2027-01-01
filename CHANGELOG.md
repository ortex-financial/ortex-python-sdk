# Changelog

All notable changes to this project are documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and this project
adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

## [2.0.0] - 2027-01-01

### Added

- `ortex.Ortex`: the client. Construction performs no I/O; the first request reads the key's
  rate limit from `/whoami/` and throttles to it across threads, with `requests_per_second` as an
  override. Processes sharing a key adapt their share of its rate from the `RateLimit-Remaining`
  header and back off on a 429. `client.key_info`, `client.refresh_key_info()` and
  `client.credits_remaining`.
- Retries: `Retry-After` on 429 and on retryable errors, exponential backoff with jitter for
  transport failures and server errors, bounded by `max_retries` and `max_retry_wait`. A write
  is retried only when the server cannot have acted on it, and a denylisted key never.
- A credits circuit breaker: after a 402 `creditsExhausted` the client refuses metered requests
  locally until `refresh_key_info()` reports credits, so a retry loop cannot earn a denylisting.
- `OrtexResponse` over the v11 envelope: rows as received, a lazy DataFrame, typed `Instrument`,
  `FundInstrument`, `Pagination`, `Credits` and `Meta` blocks, `scope` on bulk and regional
  endpoints, `request_id` from the `Ortex-Request-Id` header, and `pages()`, `iter_rows()` and
  `all()` to walk `pagination.next` through the same client. A parameter the server ignored raises
  `IgnoredParameterWarning`, or `IgnoredParameterError` on a `strict=True` client. `page_size` is
  lowered to the key's `maxPageSize` once whoami has reported it, except on a call that passes a
  `page` after the first, which is sent as given.
- The resource trees, generated from the API's specification: `client.stock(...)`, `client.bulk`,
  `client.market`, `client.reference` and `client.universes`, and `stock`, `bulk`, `market`,
  `reference` and `logos` under `client.enterprise`. One method per endpoint, named after the URL, with keyword-only
  parameters named as the API names them, `Literal` enumerations, dates as `str`, `date` or
  `datetime`, and docstrings carrying the endpoint description, URL, charging, plans, parameter
  defaults and row fields. Every paged method takes `page` and `page_size`; a response fetched
  with `page` walks on from that page, and a `page` below 1 is a `ValueError`, and `True` or
  `False` a `TypeError`, before any request is sent.
- The operation index, written by the same generation as the methods: `ortex.OPERATIONS` maps
  each operation id to an `ortex.Operation` with its HTTP method, URL path, tree, summary,
  description, `ortex.Parameter` list, plans, add-ons and charging; an `ortex.Parameter` carries
  the kind of value it takes, whether it takes several, its choices, the API's default and its
  description; `ortex.EXCLUDED_OPERATIONS` gives the reason for each operation id that has no
  entry; and `client.method(operation_id,
  **path_parameters)` returns the endpoint method for an id. A program built on the SDK needs no
  private import to enumerate or call the endpoints.
- `client.stock(namespace, identifier)` and `client.enterprise.stock(...)`: an immutable
  `StockHandle` holding the two path segments every stock endpoint takes, with the scheme
  constructors `client.stock.isin(...)`, `.figi(...)`, `.tid(...)`, `.sid(...)` and `.cid(...)`.
- `OrtexError` built from the v11 error envelope, selected by error code first and HTTP status
  second: `ValidationError`, `AuthenticationError`, `CreditsExhaustedError`, the
  `AccessDeniedError` family (`EndpointNotInPlanError`, `AddOnRequiredError`,
  `InsufficientSubscriptionError`, `RegionRestrictedError`, `RestrictedDateRangeError`,
  `RestrictedInstrumentError`, `SeriesNotAvailableError`, `KeyExpiredError`, `KeyRevokedError`,
  `KeyDisabledError`, `KeyDenylistedError`), `NotFoundError` and
  `InstrumentNotFoundError`, `ConflictError`, `RateLimitError`, `ServerError` and
  `DataServiceBusyError`, plus `TransportError` and `RequestTimeout` for failures without a
  response. The documented code table is checked against the registry by a test.
- The six published v11 OpenAPI specs are vendored under `specs/` and checked for consistency in CI.

### Changed

- Rewritten on the ORTEX v11 API. The 1.x module-level functions, `set_api_key` and the per-call
  `api_key` parameter are gone; a single `ortex.Ortex` client replaces them. See the migration
  guide.
- Transport moved from `requests` to `httpx`; `tenacity` is no longer a dependency.
- The README is rewritten for 2.0. A user guide, a cookbook, a guide to migrating from 1.x and
  an API reference generated from the package are published with each release.

## [1.1.2] - 2026-12-23

The last 1.x release. Version 1 of the ORTEX API is retired on
2027-03-31.

### Added

- `import ortex` emits one `FutureWarning` naming the retirement date and the migration guide.
  Silence it with a `FutureWarning` filter.

### Fixed

- Calls made with `api_key=` share one client per key. Each call used to build its own client,
  so calls with an explicit key were not rate limited.

## [1.1.1] - 2026-11-16

### Fixed

- The request throttler could admit more requests than its configured rate under concurrency.
- `requests_per_second=None` now disables throttling as documented.
- The User-Agent header reports the installed version.
- Error bodies in any shape produce a string message; a non-JSON 200 raises `APIError`.

## [1.1.0] - 2026-10-22

### Added

- Python 3.15 support.

### Removed

- Python 3.9 and 3.10 support.

[Unreleased]: https://github.com/ortex-financial/ortex-python-sdk/compare/v2.0.0...HEAD
[2.0.0]: https://github.com/ortex-financial/ortex-python-sdk/compare/v1.1.2...v2.0.0
[1.1.2]: https://github.com/ortex-financial/ortex-python-sdk/compare/v1.1.1...v1.1.2
[1.1.1]: https://github.com/ortex-financial/ortex-python-sdk/compare/v1.1.0...v1.1.1
[1.1.0]: https://github.com/ortex-financial/ortex-python-sdk/compare/v1.0.5...v1.1.0
