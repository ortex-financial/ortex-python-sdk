# ORTEX Python SDK

The official Python SDK for the [ORTEX API](https://docs.ortex.com): short interest, cost to
borrow, options, fundamentals, stock scores, alternative data and more, as pandas DataFrames.

[![PyPI version](https://img.shields.io/pypi/v/ortex.svg)](https://pypi.org/project/ortex/)
[![Python versions](https://img.shields.io/pypi/pyversions/ortex.svg)](https://pypi.org/project/ortex/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

Version 2 is a rewrite on the v11 API with a new public surface. Coming from 1.x? Read
[Migrating from 1.x](https://docs.ortex.com/docs/python-sdk-migration) first: every function has a
replacement, and none is a rename.

## Install

```bash
pip install ortex
```

Requires Python 3.11 or newer. Keys are issued at [app.ortex.com/apis](https://app.ortex.com/apis).

## Quickstart

```python
import ortex

client = ortex.Ortex()  # reads ORTEX_API_KEY, or pass api_key="..."

response = client.stock("NYSE", "AMC").short.short_interest(from_date="2026-01-01")

response.df          # the rows as a DataFrame
response.instrument  # the listing the request resolved to
response.credits     # what the request cost and what is left
```

One key is one client. It reads the key's rate limit from the API on first use, throttles to it
across threads, retries what is safe to retry, and stops sending charged requests once credits
run out. Create it once and reuse it.

## One example per shape

The SDK path mirrors the URL path, so the endpoint documentation and your editor's completion
agree.

```python
# One instrument: by venue and ticker, or by ISIN, FIGI or ORTEX id
aapl = client.stock("NASDAQ", "AAPL")
ctb = aapl.short.ctb(from_date="2026-01-01", to_date="2026-03-31")
chain = client.stock.isin("US0378331005").options.chain(expiry="2026-06-19")

# Bulk: one row per constituent of an index, or of one of your universes
si = client.bulk.short.short_interest(index="US500", date="2026-03-31")

# Market-level datasets
events = client.market.events.macro_events(from_date="2026-03-01", country="US")

# Reference data
exchanges = client.reference.exchanges.list(country="US")

# Your universes
client.universes.create(name="watchlist")
client.universes("watchlist").constituents.add(constituents=[{"exchange_symbol": "NASDAQ", "ticker": "AAPL"}])

# The enterprise API has the same shapes under client.enterprise
ent = client.enterprise.stock("NYSE", "AMC").short.short_interest(from_date="2026-01-01", to_date="2026-03-31")
```

Every parameter after the instrument is keyword-only and named as the API names it. An optional
parameter you leave out is left out of the request, so the API's own default applies.

## Pages

```python
response = client.stock("NYSE", "AMC").short.short_interest(from_date="2020-01-01")

frame = response.all()            # every page as one DataFrame
for page in response.pages():     # or page by page, fetched as you go
    ...

# or ask for one page directly; pages are counted from 1
second = client.stock("NYSE", "AMC").short.short_interest(from_date="2020-01-01", page=2, page_size=100)
```

## Errors

Every failure is an `ortex.OrtexError` carrying the API's error code, message and request id.
Catch the subclass you can act on:

```python
try:
    client.stock("NYSE", "AMC").short.ctb(from_date="2026-01-01")
except ortex.InstrumentNotFoundError:
    ...  # no such listing on that date
except ortex.CreditsExhaustedError as error:
    print("out of credits until", error.cycle_ends_at)
except ortex.AccessDeniedError as error:
    print("not in your plan:", error.code)
except ortex.OrtexError as error:
    print(error)  # code, message, request id and a link to the documentation
```

A parameter the server ignored is never silent. It raises `ortex.IgnoredParameterWarning`, or
`ortex.IgnoredParameterError` on a client built with `strict=True`.

## Documentation

- [User guide](https://docs.ortex.com/docs/python-sdk-quickstart): the client, naming a stock, calling endpoints, responses,
  errors
- [Cookbook](https://docs.ortex.com/docs/python-sdk-cookbook): short recipes for common jobs
- [Migrating from 1.x](https://docs.ortex.com/docs/python-sdk-migration): every 1.x function and its replacement
- [Calling endpoints](https://docs.ortex.com/docs/python-sdk-endpoints): how the SDK path mirrors the API path; each
  endpoint method's docstring lists its parameters
- [The operation index](https://docs.ortex.com/docs/python-sdk-operations): every endpoint as data in
  `ortex.OPERATIONS`, with its parameters, plans and add-ons, and `client.method()` to call one by operation id
- [ORTEX API documentation](https://docs.ortex.com): what each dataset means
- [Changelog](https://github.com/ortex-financial/ortex-python-sdk/blob/main/CHANGELOG.md)

Support: support@ortex.com

## Test results

<!-- ORTEX-RESULTS v1 -->
**Test results for version 2.0.0**

| Python | Tests passed |
|---|---|
| 3.11 | 7723 |
| 3.12 | 7723 |
| 3.13 | 7723 |
| 3.14 | 7723 |
| 3.15 | 7723 |

Coverage: 99%, measured on Python 3.11.

Not run in public: the live API smoke tests, which need an ORTEX API key.
<!-- /ORTEX-RESULTS -->

## License

The SDK's source code is released under the [MIT License](https://github.com/ortex-financial/ortex-python-sdk/blob/main/LICENSE), copyright 2025-2026 ORTEX
Technologies LTD.

The MIT License covers the SDK code only. It does not cover the ORTEX API, the data the API
returns, or the API specifications in `specs/` and the dataset descriptions and examples taken
from them, which are included to document the API. Use of the API and its data is governed by
your agreement with ORTEX and the [ORTEX Terms and Conditions](https://public.ortex.com/terms-and-conditions).
The ORTEX name and logo are not licensed under the MIT License.
