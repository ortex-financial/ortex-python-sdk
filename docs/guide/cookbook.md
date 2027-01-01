---
title: Cookbook
sidebar_label: Cookbook
description: Short recipes for common jobs with the ORTEX Python SDK, including full history to a DataFrame, bulk pulls, paging under a credit budget, strict handling of ignored parameters, ISINs and enterprise regional pulls.
---

# Cookbook

Each recipe is complete and runs as written with a key that covers the endpoint. They all start
from one client:

```python
import ortex

client = ortex.Ortex()
```

## Full history to a DataFrame

Ask for the window you want and let the response walk the pages. `all()` fetches every page
through the client, so the walk is throttled to your key's rate limit and retried like any other
request.

```python
history = client.stock("NYSE", "AMC").short.short_interest(from_date="2015-01-01").all()

history["date"] = history["date"].astype("datetime64[ns]")
history = history.set_index("date").sort_index()
```

The column names are the API's field names, so `history["siPctFreeFloat"]` is the field of that
name in the endpoint documentation.

## One date across an index

The bulk endpoints return one row per constituent, with the identifiers on every row. Choose an
index, or one of your own universes, and a date:

```python
snapshot = client.bulk.short.short_interest(index="US500", date="2026-03-31").all()

most_shorted = snapshot.sort_values("siPctFreeFloat", ascending=False).head(20)
```

For your own list of stocks, build a universe once and reuse it:

```python
client.universes.create(name="watchlist")
client.universes("watchlist").constituents.add(
    constituents=[
        {"exchange_symbol": "NASDAQ", "ticker": "AAPL"},
        {"exchange_symbol": "NYSE", "ticker": "AMC"},
    ]
)

mine = client.bulk.short.ctb(universe="watchlist", date="2026-03-31").df
```

## Walking pages under a credit budget

Charged endpoints are charged per page, and every response says what it cost. Walk the pages
yourself when you want to stop at a budget rather than at the end:

```python
budget = 50.0
spent = 0.0
frames = []

first = client.stock("NASDAQ", "AAPL").options.flow(from_date="2026-03-01")
for page in first.pages():
    frames.append(page.df)
    if page.credits is not None and page.credits.used is not None:
        spent += page.credits.used
    if spent >= budget:
        break

print(f"{len(frames)} pages, {spent} credits, {client.credits_remaining} left")
```

`pages()` fetches each page only when the loop reaches it, so breaking out stops the spending.
`page.credits` is `None` on an endpoint that is not charged.

## Failing on an ignored parameter

The API answers a request even when it did not apply one of your parameters, and says so in the
response. By default the SDK turns that into a warning. For anything unattended, make it an
error with a strict client, so a job cannot quietly produce an answer to a different question:

```python
strict = ortex.Ortex(strict=True)

try:
    response = strict.fetch("GET", "stock/NYSE/AMC/short/short_interest/", params={"from_date": "2026-01-01"})
except ortex.IgnoredParameterError as error:
    for item in error.ignored:
        print(item.parameter, item.reason, item.note)
    raise
```

The generated methods already refuse a parameter the endpoint does not take, with a `TypeError`
before any request. The strict client covers what a signature cannot: a parameter that is valid
for the endpoint but does not apply to this request.

To keep the default client and be strict in one place, turn the warning into an error there:

```python
import warnings

with warnings.catch_warnings():
    warnings.simplefilter("error", ortex.IgnoredParameterWarning)
    response = client.stock("NYSE", "AMC").short.ctb(from_date="2026-01-01")
```

## Using ISINs instead of tickers

Tickers are reused and resolved as of your `from_date`. An ISIN, a FIGI or an ORTEX id is the
stable way to name an instrument, and the response tells you what it resolved to:

```python
response = client.stock.isin("US0378331005").short.short_interest(from_date="2026-01-01")

listing = response.instrument
print(listing.exchange_symbol, listing.ticker, listing.ortex_tid)
```

To pull the same series for a list of ISINs, reuse the client and tag each frame:

```python
import pandas as pd

isins = ["US0378331005", "US5949181045", "US00165C3025"]

frames = []
for isin in isins:
    response = client.stock.isin(isin).short.ctb(from_date="2026-01-01", to_date="2026-03-31")
    frames.append(response.all().assign(isin=isin, ticker=response.instrument.ticker))

ctb = pd.concat(frames, ignore_index=True)
```

An ISIN answers for the security's main listing. For another listing, look the listings up and
use the trading-item id of the one you want:

```python
listings = client.stock.isin("GB00BH4HKS39").reference.listings().df

xetra = listings[listings["exchangeSymbol"] == "XTRA"]["ortexTid"]
```

## Enterprise regional pulls

The enterprise bulk endpoints select by region rather than by index, and are not charged. One
date for a whole region is one call and its pages:

```python
us = client.enterprise.bulk.short.short_interest(region="US", date="2026-03-31").all()
```

For a range of dates, loop over the dates and keep the client. Rows carry their own `date`, so
the frames concatenate directly:

```python
import pandas as pd

days = pd.bdate_range("2026-03-23", "2026-03-27")

week = pd.concat(
    [client.enterprise.bulk.short.short_interest(region="EU", date=day.date()).all() for day in days],
    ignore_index=True,
)
```

When a key's date range is narrower than the request, the result is trimmed and
`response.meta.restriction` says what was served. A region outside the key's entitlement raises
`ortex.RegionRestrictedError`.
