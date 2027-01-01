---
title: Migrating from 1.x
sidebar_label: Migrating from 1.x
description: Every function of version 1 of the Python SDK with its 2.0 replacement and what changed, the ten changes that would otherwise return different data without an error, and the changes to imports, the client, the response and the exceptions.
---

# Migrating from 1.x

Version 2 talks to the v11 API. Version 1 talks to the v1 API, which is retired on 31 March 2027.
Every 1.x function has a replacement, but none is a rename: the v11 API changed required
parameters, merged endpoints and changed the response. This page lists each function with its
replacement and says what is different, so you can port a script top to bottom.

There are no compatibility wrappers. The old names would have to guess at behavior the new API
no longer has, and they could not be tested against v1 once it is gone.

## The four things that change everywhere

**1. There is a client.** The module-level functions, `ortex.set_api_key()` and the per-call
`api_key=` argument are gone. One key is one client:

```python
import ortex

client = ortex.Ortex()                  # reads ORTEX_API_KEY
client = ortex.Ortex(api_key="...")     # or pass it
```

| 1.x | 2.0 |
|---|---|
| `ortex.set_api_key(key)` | `client = ortex.Ortex(api_key=key)` |
| `ortex.get_client(key)`, `ortex.OrtexClient(key)` | `ortex.Ortex(api_key=key)` |
| `api_key=` on a call | one client per key |
| `requests_per_second=3.0` by default | read from your key; pass `requests_per_second=` to override |
| `max_concurrent_requests=` | removed; the rate limit is the only limit |
| `max_retries=5`, counting attempts | `max_retries=3`, counting retries after the first attempt |
| `timeout=30` | `timeout=30.0`, seconds to connect and for each read |
| `OrtexClient.get(endpoint, params)`, `OrtexClient.post(endpoint, params, json)` | `client.request(method, path, params=, json=)`, which returns the decoded envelope |
| `OrtexClient.fetch(endpoint, params)`, `OrtexClient.fetch_post(endpoint, params, json)` | `client.fetch(method, path, params=, json=)`, which returns an `OrtexResponse` |
| `OrtexClient.BASE_URL`, `DEFAULT_TIMEOUT` and the other class constants | `client.base_url` and `client.timeout`; `base_url=` points the client elsewhere |
| `OrtexClient.throttler`, `ortex.RequestThrottler` | removed; `client.key_info.rate_limit` is the rate the client keeps to |

A path for `request` and `fetch` is relative to the v11 root, for example
`stock/NYSE/AMC/short/short_interest/`; a v1 endpoint path does not exist there. 1.x retried a
`GET` or a `POST` after a 429, a 5xx or a timeout. 2.0 retries a `GET`, `HEAD` or `PUT` after any
transient failure, a dropped connection included, and repeats a `POST`, `PATCH` or `DELETE` only
when the server cannot have acted on it: after a 429, or when the connection was never made.

**2. The instrument comes first and everything else is a keyword.** `ortex.get_short_interest("NYSE", "AMC", "2026-01-01")`
becomes `client.stock("NYSE", "AMC").short.short_interest(from_date="2026-01-01")`. No parameter
after the instrument can be passed by position, and each is named as the API names it. A
parameter an endpoint does not take does not exist on its method, so a leftover 1.x argument is
a `TypeError` before any request is sent.

**3. `from_date` is required on every stock timeseries.** In 1.x it was optional on nine stock
functions, and the API chose a window for you; now you choose it. Of the three 1.x feeds that
also left it optional, macro events now require it, and the bulk earnings and government-trades
feeds still do not.

**4. Pages are walked through the response.** `page` and `page_size` remain keywords on every
paged method, so a call that asked for one page still does. A loop that counted pages up until
one came back empty becomes a walk from the response, which follows the API's own link to the
next page:

```python
response = client.stock("NYSE", "AMC").short.short_interest(from_date="2020-01-01")

frame = response.all()

third = client.stock("NYSE", "AMC").short.short_interest(from_date="2020-01-01", page=3)
```

## Imports and installation

Everything is imported from `ortex` itself. The 1.x modules `ortex.api`, `ortex.client`,
`ortex.response`, `ortex.exceptions` and `ortex.throttler` are gone, so an import such as
`from ortex.exceptions import NotFoundError` becomes `from ortex import NotFoundError`. The helpers
in `ortex.client` went with them:

| 1.x | 2.0 |
|---|---|
| `normalize_exchange(exchange)`, `normalize_ticker(ticker)` | not needed. 1.x upper-cased both; 2.0 sends them as given and the API matches venues and tickers without regard to case. |
| `normalize_date(value)` | not needed. Every date parameter takes a `YYYY-MM-DD` string, a `date` or a `datetime`. |
| `to_dataframe(data)` | `response.df`, or `pandas.DataFrame(rows)` for rows you hold |

Upgrade with `pip install --upgrade ortex`. Python 3.11 or later is still required. The HTTP
library changes from `requests`, with `tenacity` for retries, to `httpx`, and pandas 2.2 or later
is required. If you reach the API through a proxy or a private certificate authority, `httpx`
reads `HTTP_PROXY`, `HTTPS_PROXY`, `ALL_PROXY`, `NO_PROXY`, `SSL_CERT_FILE` and `SSL_CERT_DIR`,
but not `REQUESTS_CA_BUNDLE`; set `SSL_CERT_FILE` to the same bundle. Log records still go to the
`ortex` logger.

## Function by function

`s` below is a stock handle: `s = client.stock(exchange, ticker)`. A venue can also be a MIC or an
ISO country code, and `client.stock.isin(...)`, `.figi(...)`, `.tid(...)`, `.sid(...)` and
`.cid(...)` name the instrument without a ticker. See [Naming a stock](instruments.md).

### Short interest

| 1.x | 2.0 | What changed |
|---|---|---|
| `get_short_interest(exchange, ticker, from_date, to_date)` | `s.short.short_interest(from_date=, to_date=)` | `from_date` required. New `split_adjusted`, default true. |
| `get_short_availability(exchange, ticker, from_date, to_date)` | `s.short.availability(from_date=, to_date=)` | `from_date` required. New `split_adjusted`. |
| `get_cost_to_borrow(exchange, ticker, loan_type, from_date, to_date)` | `s.short.ctb(from_date=, to_date=)` | `loan_type` is gone. Every row carries both series, `costToBorrowAll` and `costToBorrowNew`; pick the column. `from_date` required. |
| `get_days_to_cover(exchange, ticker, from_date, to_date, period)` | `s.short.dtc(from_date=, to_date=, period=)` | `from_date` required. 1.x sent `period="1m"` when you passed none; 2.0 sends nothing and the API's default is `3m`. Pass `period="1m"` to keep the old numbers. |
| `get_official_short_interest(ticker, country_code, settlement_from_date, settlement_to_date)` | `client.stock(country, ticker).short.official_short_interest(from_date=, to_date=)` | The listing moves into the path, country first. `settlement_*` become `from_date` and `to_date`. See [risk 5](#5-official-short-interest-with-no-to_date). Fields are renamed with an `official` prefix. |

### Index and bulk

| 1.x | 2.0 | What changed |
|---|---|---|
| `get_index_short_interest(index, date_val)` | `client.bulk.short.short_interest(index=, date=)` | Index ids changed; see [risk 1](#1-index-identifiers). `date_val` is `date`. `index` has no default. New `universe=` for your own universes, and `split_adjusted`. |
| `get_index_short_availability(index, date_val)` | `client.bulk.short.availability(index=, date=)` | As above. |
| `get_index_cost_to_borrow(index, date_val)` | `client.bulk.short.ctb(index=, date=)` | As above, without `split_adjusted`. |
| `get_index_days_to_cover(index, date_val)` | `client.bulk.short.dtc(index=, date=)` | As above, without `split_adjusted`. |

### Prices and reference data

| 1.x | 2.0 | What changed |
|---|---|---|
| `get_price(exchange, ticker, from_date, to_date, volume_from_all_exchanges)` | `s.reference.closing_prices(from_date=, to_date=, volume_from_all_exchanges=)` | `from_date` required; v1 returned the latest day without it. The result is paginated. New `split_adjusted`. |
| `get_close_price(exchange, ticker, from_date, to_date)` | `s.reference.closing_prices(from_date=, to_date=)` | Was an alias of `get_price`. |
| `get_free_float(exchange, ticker, from_date, to_date)` | `s.reference.free_float(from_date=, to_date=)` | Rows now include `sharesOutstanding`. New `split_adjusted`, `point_in_time`, `min_lag_days`. |
| `get_shares_outstanding(exchange, ticker, from_date, to_date)` | `s.reference.free_float(from_date=, to_date=)` | Merged into free float: read the `sharesOutstanding` column. |
| `get_stock_splits(exchange, ticker, from_date)` | `s.corporate_actions.events(from_date=, to_date=, types="split")` | Splits are one type of corporate action. `from_date` required. Without `types` you get every action type. |
| `get_exchanges(country)` | `client.reference.exchanges.list(country=)` | See [risk 2](#2-what-country-means). |

### Stock scores

| 1.x | 2.0 | What changed |
|---|---|---|
| `get_stock_scores(exchange, ticker, from_date)` | `s.scores.stock_scores(from_date=, to_date=)` | `from_date` required; v1 returned an empty list without it. |
| `get_stock_scores_custom(exchange, ticker, weights, from_date)` | `s.scores.stock_scores(from_date=, weights="quality:50,growth:50")` | One endpoint. `weights` is a string of `metric:weight` pairs, each weight an integer from 0 to 100, not a dict. A bad weight is a `ValidationError` with code `invalidWeights`. |

To turn a 1.x weights dict into the new string:

```python
weights = {"quality": 50, "growth": 50, "momentum": 65}

as_text = ",".join(f"{metric}:{int(weight)}" for metric, weight in weights.items())
```

### Options

| 1.x | 2.0 | What changed |
|---|---|---|
| `get_options_chain(exchange, ticker, expiry, as_of_date)` | `s.options.chain(expiry=, date=)` | `as_of_date` is `date`. See [risk 3](#3-as_of_date-on-the-options-endpoints). |
| `get_options_details(exchange, ticker, parameter_name, as_of_date, days_back)` | `s.options.details(parameter_name=, date=)` | `parameter_name` is a keyword with sixteen allowed values. `as_of_date` and `days_back` are replaced by `date`. Rows are reshaped: one row with `expiries`, each holding its strikes. New `num_strikes`, `all_data`. |
| `get_options_expiries(exchange, ticker)` | `s.options.expiries(from_date=, to_date=, date=)` | `from_date` required. The window bounds the expiries returned; `date` picks the snapshot. |
| `get_options_sentiment(exchange, ticker, days_fwd)` | `s.options.pcr(days_fwd=, date=)` | Renamed to what it is, the put/call ratio. New `date`. |

### Fundamentals

| 1.x | 2.0 | What changed |
|---|---|---|
| `get_income_statement(exchange, ticker, period)` | `s.fundamentals.income(period=)` | See below. |
| `get_balance_sheet(exchange, ticker, period)` | `s.fundamentals.balance(period=)` | See below. |
| `get_cash_flow(exchange, ticker, period)` | `s.fundamentals.cash(period=)` | See below. |
| `get_financial_ratios(exchange, ticker, period)` | `s.fundamentals.ratios(period=)` | See below. |
| `get_fundamentals_summary(exchange, ticker, period)` | `s.fundamentals.summary(period=)` | See below. |
| `get_valuation(exchange, ticker, period)` | `s.fundamentals.valuation(period=)` | See below. Enterprise-value ratios were corrected in the API in October 2026 and differ from earlier values. |

All six: `period` still takes `2024` or `2024Q3`, and now also `LASTY` and `LASTQ`. The figures
are under the `fundamentals` key of the single row, not under `data`. `response.company`,
`response.period` and `response.category` are gone: the company is `response.instrument`, and
the period you asked for is in `response.resolved`. Twenty-two keys were renamed to plain
camelCase, for example `ev/revenue` to `evToRevenue`.

### European short positions

| 1.x | 2.0 | What changed |
|---|---|---|
| `get_eu_short_positions(exchange, ticker, date_val)` | `s.short.esma_positions(from_date=day, to_date=day)` | See [risk 6](#6-european-short-positions). |
| `get_eu_short_positions_history(exchange, ticker, from_date, to_date)` | `s.short.esma_positions(from_date=, to_date=)` | See risk 6. The window may not exceed one year. |
| `get_eu_short_total(exchange, ticker)` | `s.short.esma_positions(from_date=today, to_date=today)` and sum | See risk 6. There is no total endpoint. |

### Events

| 1.x | 2.0 | What changed |
|---|---|---|
| `get_earnings(from_date, to_date)` | `client.bulk.events.earnings(from_date=, to_date=)` | The window may not exceed 31 days. One stock's earnings are `s.events.earnings(from_date=)`. |
| `get_macro_events(country, from_date, to_date)` | `client.market.events.macro_events(from_date=, to_date=, country=)` | `from_date` is now required and `country` optional, the reverse of 1.x. The window may not exceed 31 days. `to_date` is inclusive. |
| `get_us_government_trades(from_date, to_date, ticker, exchange, filer_name, party, chamber, transaction_type)` | `client.bulk.events.government_trades(from_date=, to_date=, filer_name=, party=, chamber=, transaction_type=)` | See [risk 4](#4-government-trades-filters) and [risk 7](#7-filer_name-matching). New `branch`, `committees`. One stock's trades are `s.events.government_trades(from_date=)`. |

## The ten changes that would not have raised

The v11 API does not reject a parameter it does not recognize. It answers, and lists the
parameter in the response's `ignored` block. A 1.x script pointed at v11 unchanged would have
received plausible data for a different question in each case below. In 2.0 most of these cannot
happen, because the old parameter no longer exists on the method, and the rest raise
`IgnoredParameterWarning`. They still deserve a look, because your results will differ from
what 1.x returned.

### 1. Index identifiers

1.x used names such as `"US-S 500"`, and that was the default. v11 uses ORTEX index identifiers:
`US500`, `US100`, `UK100`, `US1000` and others. There is no default; pass `index=` or
`universe=`. The full list, with each index's name and constituent count, comes from the API:

```python
indices = client.reference.indices.list().df
```

An identifier the API does not know raises `NotFoundError` with code `indexNotFound`.

### 2. What `country` means

`get_exchanges(country="United States")` took a country name. Everywhere in 2.0 `country` is an
ISO 3166-1 alpha-2 code, so it is `client.reference.exchanges.list(country="US")`. The same holds
for macro events and for the country you put first in `client.stock("US", "AMC")`. A name sent
where a code belongs filters to nothing.

### 3. `as_of_date` on the options endpoints

The options chain and details took `as_of_date`, and details also took `days_back`. Both are
replaced by `date`, the snapshot date. v11 ignores `as_of_date`, so an unported call would have
returned today's chain for a historical question. In 2.0 `as_of_date=` is a `TypeError`.

### 4. Government trades filters

`get_us_government_trades(ticker=, exchange=)` filtered the feed to one stock. The v11 feed has
no such filters and ignores them, returning every member's trades. One stock's trades are a
different endpoint:

```python
trades = client.stock("NASDAQ", "NVDA").events.government_trades(from_date="2026-01-01")
```

### 5. Official short interest with no `to_date`

In 1.x, `settlement_from_date` alone meant that one settlement day. In 2.0, `from_date` alone
means every settlement date from then until today. For one day, pass the same date twice:

```python
one_day = client.stock("US", "AMC").short.official_short_interest(from_date="2026-01-15", to_date="2026-01-15")
```

Values are also split-adjusted by default now. Pass `split_adjusted=False` for the figures as
they were reported.

### 6. European short positions

Three 1.x functions map to one endpoint, and the rows differ:

- For a single day, positions opened on that day are now included, one row per holder.
- For a range, positions held open through the window are now returned too, not only those that
  changed inside it.
- There is no total. Request today to today and sum `shortInterestPc` yourself. That request is
  charged per row, where the 1.x total was a flat fee. Positions under 0.5% are never disclosed,
  so the sum is a floor, not the whole short interest.
- UK listings carry a single row, `All Holders (Aggregate)`, for dates from 13 July 2026, because
  the regulator stopped publishing per-holder positions.

```python
from datetime import date

today = date.today()
positions = client.stock("XTRA", "SAP").short.esma_positions(from_date=today, to_date=today)
total_pct = sum(row["shortInterestPc"] for row in positions.iter_rows())
```

### 7. `filer_name` matching

`filer_name` on government trades was an exact match. It is now a case-insensitive substring
match, so `filer_name="Smith"` returns every filer whose name contains it.

### 8. Pagination

1.x read `paginationLinks`, which v11 does not send, so against v11 `has_next_page` was always
false and `iter_all_pages()` and `to_dataframe_all()` returned page one only. 2.0 follows
`pagination.next` exactly as the API gives it. See [Responses](responses.md).

### 9. Credits

1.x read `creditsUsed` and `creditsLeft`, and reported `0.0` when they were absent, so "unknown"
and "none left" looked the same. 2.0 reads `meta.credits`, and `response.credits` is `None` on a
response that was not charged. After a `402` the client stops sending charged requests until you
call `client.refresh_key_info()`; see [The client](client.md).

### 10. Defaults the SDK used to send

1.x filled in `period="1m"` for days to cover and `index="US-S 500"` for the index functions.
2.0 never sends a default of its own. What the API chose is in `response.resolved`, and the
fields it defaulted are listed in `response.resolved["defaultedFields"]`.

## The response

| 1.x | 2.0 |
|---|---|
| `response.df` | `response.df` |
| `response.rows` | `response.rows` |
| `response.data` on fundamentals | `response.rows[0]["fundamentals"]` |
| `response.company`, `.period`, `.category` | `response.instrument`, `response.resolved` |
| `response.length`, `len(response)` | `len(response.rows)`; `response.pagination.total_rows` for all pages |
| `response.credits_used` | `response.credits.used`, with `response.credits` `None` when not charged |
| `response.credits_left` | `response.credits.remaining`, or `client.credits_remaining` |
| `response.pagination_links` | `response.pagination`, with `next` and `previous` |
| `response.has_next_page` | `response.pagination.has_next` |
| `response.has_previous_page` | `response.pagination.previous is not None` |
| `response.next_page()` | `client.fetch("GET", response.pagination.next)`, or `response.pages()` to walk them all |
| `response.iter_all_pages()` | `response.pages()` |
| `response.to_dataframe_all()` | `response.all()` |
| `for row in response` | `for row in response.rows`, or `response.iter_rows()` across pages |

New in 2.0: `response.instrument` says which listing your request resolved to,
`response.resolved` what the server used, `response.ignored` what it did not, and
`response.meta.empty_reason` why an empty result is empty. Row keys are the API's camelCase field
names, as in the endpoint documentation.

## The exceptions

| 1.x | 2.0 |
|---|---|
| `ortex.APIError`, `ortex.OrtexError` | `ortex.OrtexError` |
| `ortex.AuthenticationError` | `ortex.AuthenticationError` |
| `ortex.RateLimitError` | `ortex.RateLimitError` |
| `ortex.NotFoundError` | `ortex.NotFoundError`, and `ortex.InstrumentNotFoundError` for an unknown listing |
| `ortex.ValidationError` | `ortex.ValidationError` |
| `ortex.ServerError` | `ortex.ServerError` |
| `ortex.NetworkError` | `ortex.TransportError` |
| `ortex.TimeoutError` | `ortex.RequestTimeout`, which is also a built-in `TimeoutError` |
| `error.status_code` | `error.status` |
| `error.message` | `error.message` |
| `error.retry_after` on `RateLimitError` | `error.retry_after`, on any error whose response gave one |

Check every `except` clause and every attribute read inside one. Python looks up the class in an
`except` clause only when an exception reaches it, so `except ortex.APIError:`,
`except ortex.NetworkError:` or `except ortex.TimeoutError:` imports cleanly and then raises
`AttributeError` at the moment it is needed. `error.status_code` fails the same way. Test code
that raises these exceptions by hand changes too: everything after the message is a keyword, so
`ortex.NotFoundError("gone", 404)` becomes `ortex.NotFoundError("gone", status=404)`. See
[Errors](errors.md).

New in 2.0: `CreditsExhaustedError` for a `402`, and the `AccessDeniedError` family for a `403`,
which says whether the endpoint is outside your plan, needs an add-on, or the key is expired or
blocked. Every exception carries `code`, `details`, `request_id` and `help_url`. See
[Errors](errors.md).

## A script, ported

1.x:

```text
import ortex

ortex.set_api_key("...")

si = ortex.get_short_interest("NYSE", "AMC", "2026-01-01").to_dataframe_all()
ctb = ortex.get_cost_to_borrow("NYSE", "AMC", "new", "2026-01-01").df
index = ortex.get_index_short_interest("US-S 500").df
print(ortex.get_short_interest("NYSE", "AMC").credits_left)
```

2.0:

```python
import ortex

client = ortex.Ortex(api_key="...")
amc = client.stock("NYSE", "AMC")

si = amc.short.short_interest(from_date="2026-01-01").all()
ctb = amc.short.ctb(from_date="2026-01-01").df[["date", "costToBorrowNew"]]
index = client.bulk.short.short_interest(index="US500").df
print(client.credits_remaining)
```
