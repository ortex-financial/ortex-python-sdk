---
title: Responses
sidebar_label: Responses
description: What an OrtexResponse carries, how to get a DataFrame, how pages are walked, and why an ignored parameter is loud.
---

# Responses

Every successful call returns an `OrtexResponse` over the API's response envelope. The rows
are exactly what the API sent; the blocks around them are typed.

```python
response = client.fetch("GET", "stock/NASDAQ/AAPL/short/short_interest/", params={"from_date": "2026-01-01"})

response.rows            # list of dicts, camelCase keys as documented
response.df              # the same rows as a DataFrame
response.instrument      # Instrument(exchange_symbol="NASDAQ", ticker="AAPL", ...)
response.pagination      # Pagination(next=..., previous=None, rows_this_page=100, total_rows=107)
response.credits         # Credits(used=1.2, remaining=8746.8), or None without a credits block
```

## What a response carries

| Attribute | Type | Meaning |
|---|---|---|
| `data` | list or dict | The `data` block as received: rows, or one object on single-object endpoints. |
| `rows` | list of dicts | The rows of this page, one row for a single-object response. |
| `df` | DataFrame | The rows as a DataFrame, built on first access. |
| `request` | dict | The parameters the server understood, under the names you sent them. |
| `resolved` | dict | What the server actually used, including defaults; `defaultedFields` names them. |
| `scope` | dict or `None` | On bulk and regional endpoints: the selection and the snapshot date. |
| `instrument` | `Instrument`, `FundInstrument` or `None` | What the identifier resolved to, as at the anchor date. |
| `ignored` | tuple of `IgnoredParameter` | Parameters the server did not apply. See below. |
| `pagination` | `Pagination` | Page links and counts. |
| `meta` | `Meta` | Credits, empty reason, availability, restriction, generation time. |
| `request_id` | `str` or `None` | The `Ortex-Request-Id` header. Quote it to ORTEX support about a response that looks wrong. Each page has its own. |
| `credits` | `Credits` or `None` | `meta.credits`; `None` when the response carries no credits block. On the TEST key the block is present and both fields are `None`. |
| `raw` | dict | The whole envelope. |

Row keys keep the API's camelCase, so a column name in your DataFrame is the field name in the
endpoint documentation. The SDK does not rename data.

## Ignored parameters are loud

The API applies only the parameters an endpoint declares. Anything else you send, a typo or a
parameter another endpoint takes, is reported in `ignored` and was not applied. The result is
then an answer to a different question than you asked, with no other sign of it.

The SDK makes that visible. By default a non-empty `ignored` raises an `IgnoredParameterWarning`
naming each parameter and the reason:

```text
IgnoredParameterWarning: the server ignored 1 parameter(s), so the result does not reflect them: split_adjusted (notSupportedByEndpoint: This endpoint serves a single basis ...)
```

A client built with `strict=True` raises `IgnoredParameterError` instead, which is the right
setting for anything automated:

```python
client = ortex.Ortex(strict=True)
```

## Empty results

A request that matches no data is a `200` with no rows, never a `404`. `meta.empty_reason` says
why, and on dated endpoints `meta.availability` says what range the instrument does have, so an
out-of-range request is distinguishable from a real gap. The SDK logs both at `INFO`.

## Restricted windows

When your key's allowed date range is narrower than the window you asked for, the request still
succeeds and `meta.restriction` carries the window actually served, so a shorter result is
explained rather than silent.

## Pages

`pagination.next` is an absolute URL, and the SDK follows it through the same client, throttled
and retried like any request:

```python
for page in response.pages():        # this page, then each following page
    ...
for row in response.iter_rows():     # every row across every page, fetched as reached
    ...
frame = response.all()               # every row across every page as one DataFrame
```

To fetch one page rather than walk from the first, pass `page`, counted from 1:

```python
second = client.stock("NYSE", "AMC").short.short_interest(from_date="2020-01-01", page=2, page_size=100)

second.rows                          # the rows of page two only
second.pagination.has_next           # whether a third page exists
```

`pages()`, `iter_rows()` and `all()` start at the page the response holds, so on `second` they
yield page two and those after it, never page one.

A `page` below 1 is a `ValueError` before any request is sent, and `True` or `False` a
`TypeError`.

The `TEST` trial key always serves the first page, whatever page is asked for, so walking a
multi-page result with it raises an `OrtexError` naming the repeated link rather than looping.

Which rows a page holds depends on `page_size`, so pass the same `page_size` with every `page`.
After a first page whose `page_size` was lowered, that is the lowered value.

When a call starts at the first page, a `page_size` above the largest value your key allows, as
reported by whoami, is lowered to that value, with a warning when the SDK lowers it. Walking the
pages still returns everything. A call that passes a `page` after the first is never changed,
because a smaller page would hold different rows than the ones you asked for: the value is sent
as given, and the API answers one above the maximum with `400 invalidPageSize`, which raises
`ValidationError`. A client built with `requests_per_second` does not call whoami on its own, so
it sends every value as given until `client.key_info` has been read.

## Instruments

On the stock trees the response says what the identifier resolved to, as at the anchor date.
Tickers move between companies, so `instrument.isin`, `instrument.figi` and the ORTEX ids are
the stable choice for anything automated.

Enterprise responses carry the extended block: `exchange_country`, `main_tid`,
`share_class_figi`, `tid_currency`, and `changes`, which lists identity that moved inside the
requested window. An exchange-traded product resolves to a `FundInstrument` with the fund
identifiers instead of the listing ids.

## Single-object endpoints

whoami and the universe maintenance endpoints return one object rather than rows. `data` is that
object, `rows` is a one-element list, and `df` has one row.
