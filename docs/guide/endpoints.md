---
title: Calling endpoints
sidebar_label: Calling endpoints
description: How the SDK path mirrors the API path, what the generated methods accept, and how the retail and enterprise trees differ.
---

# Calling endpoints

Every endpoint of the v11 API is a method on the client, and the SDK path mirrors the URL path.
Each segment of `[enterprise/]{shape}/.../{endpoint}/` is an attribute or a call, in the same
order, and the method is the last segment:

| URL | SDK |
|---|---|
| `stock/NASDAQ/AAPL/short/short_interest/` | `client.stock("NASDAQ", "AAPL").short.short_interest(from_date=...)` |
| `stock/isin/US00165C1045/options/chain/` | `client.stock.isin("US00165C1045").options.chain(...)` |
| `bulk/short/ctb/` | `client.bulk.short.ctb(index="US500", date=...)` |
| `market/altdata/inflation/` | `client.market.altdata.inflation(...)` |
| `reference/exchanges/list/` | `client.reference.exchanges.list()` |
| `universes/` | `client.universes.list()`, `client.universes.create(name=...)` |
| `universes/growth/constituents/` | `client.universes("growth").constituents.add(constituents=[...])` |
| `enterprise/stock/NYSE/AMC/short/short_interest/` | `client.enterprise.stock("NYSE", "AMC").short.short_interest(from_date=..., to_date=...)` |
| `enterprise/bulk/short/short_interest/` | `client.enterprise.bulk.short.short_interest(region="US", date=...)` |

A URL that carries one read operation drops the verb: the method is the endpoint's name. A URL that
carries several keeps them, so `client.universes("growth")` has `retrieve()`, `rename(name=...)`
and `delete()`. Nothing is renamed, so the endpoint documentation and your editor's completion
agree.

Every method returns an [`OrtexResponse`](responses.md).

## Parameters

The methods are generated from the API's own specification, and four rules hold on every one of
them:

- **Everything is keyword-only.** Only the instrument identifier is positional, and it is given
  to `client.stock(...)`, not to the method. `client.bulk.short.ctb("US500")` is a `TypeError`.
- **Names are the API's names.** `from_date`, `to_date`, `date`, `index`, `universe`, `region`,
  `period`, `split_adjusted`. A parameter the endpoint does not take does not exist on the
  method, so a typo is a `TypeError` before any request is sent rather than a silently ignored
  parameter after one.
- **Omitted means the API's default.** Every optional parameter defaults to `None` and is left out
  of the request. The docstring quotes the API's default, and the SDK never sends one of its own.
- **Required means required.** Retail timeseries endpoints require `from_date`; most enterprise
  stock ones require `to_date` as well. The signature says which. A missing one is a `TypeError`, again before any request.

Dates accept a string in `YYYY-MM-DD` form, a `date` or a `datetime`, which is truncated to its
date. Enumerated parameters are typed as `Literal`, so an editor completes them and a type checker
rejects a bad value:

```python
from datetime import date

client.stock("NASDAQ", "AAPL").short.short_interest(from_date=date(2026, 1, 1))
client.stock("NASDAQ", "AAPL").short.dtc(from_date="2026-01-01", period="1m")
```

Every paged method ends with `page` and `page_size`. Leave `page` out and the API serves the
first page; the following pages are [walked through the response](responses.md#pages). Pages are
counted from 1: a `page` below 1 is a `ValueError`, and `True` or `False` a `TypeError`, before
any request is sent. `format` is not a parameter: the SDK always asks for JSON.

## Docstrings

Each method's docstring carries the endpoint's description, its URL and HTTP method, whether it
is charged, the plans that include it, every parameter with the API's default, and the fields a
row carries, so `help(client.stock("NASDAQ", "AAPL").short.short_interest)` is the endpoint
reference.

## Writes

The universe maintenance endpoints send a JSON body, and their parameters follow the same rules:

```python
client.universes.create(name="growth")
client.universes("growth").constituents.add(constituents=[{"ortex_tid": 6684014}], as_of="2026-01-01")
client.universes("growth").constituents.remove(constituents=[{"exchange_symbol": "NASDAQ", "ticker": "AAPL"}])
client.universes("growth").rename(name="growth-2026")
client.universes("growth").delete()
```

## Charged and uncharged endpoints

The SDK knows which endpoints charge credits. After a `402 creditsExhausted` the client refuses
charged requests locally, as [the client page](client.md) describes, but uncharged endpoints,
such as the enterprise tree and the fails-to-deliver and threshold-list data, keep working.

## The enterprise tree

`client.enterprise` carries the enterprise API with the same shapes: `stock`, `bulk`, `market`,
`reference` and `logos`. The methods differ where the API differs: most stock timeseries
endpoints require both dates, bulk endpoints select by `region` rather than `index` or `universe`, and
responses are not charged. A retail key calling the enterprise tree receives
`InsufficientSubscriptionError`, which is the API's own answer.
