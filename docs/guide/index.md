---
title: ORTEX Python SDK
sidebar_label: User guide
description: The user guide for the ORTEX Python SDK, with installation, a quickstart and a map of the guide, the cookbook, the migration guide and the API reference.
---

# ORTEX Python SDK

The official Python SDK for the [ORTEX API](https://docs.ortex.com). Version 2 is built on the
v11 API: one client, every endpoint as a method named after its URL, and responses that say what
was resolved, what was ignored and what it cost.

```bash
pip install ortex
```

Requires Python 3.11 or newer. Keys are issued at [app.ortex.com/apis](https://app.ortex.com/apis).

Coming from version 1? It is not a drop-in replacement. Read [Migrating from 1.x](migration.md)
first: every 1.x function has a replacement, and the guide lists them.

```python
import ortex

client = ortex.Ortex()  # reads ORTEX_API_KEY, or pass api_key="..."

response = client.stock("NYSE", "AMC").short.short_interest(from_date="2026-01-01")

response.df          # the rows as a DataFrame
response.instrument  # the listing the request resolved to
response.credits     # what the request cost and what is left
```

## Where to go next

| Page | Read it for |
|---|---|
| [The client](client.md) | Construction, the rate limit, retries, and what happens when credits run out |
| [Naming a stock](instruments.md) | Venues and tickers, ISIN, FIGI and ORTEX ids, and the anchor date |
| [Calling endpoints](endpoints.md) | How the SDK path mirrors the URL, and the rules every method follows |
| [Responses](responses.md) | DataFrames, pages, ignored parameters, empty results |
| [The operation index](operations.md) | Every endpoint as data: parameters, plans, add-ons, and a method from an operation id |
| [Errors](errors.md) | The exception for each error code |
| [Cookbook](cookbook.md) | Short recipes for common jobs |
| [Migrating from 1.x](migration.md) | Every 1.x function and its replacement |
| [API reference](https://docs.ortex.com/docs/python-sdk-reference) | The client, the response, the exceptions and every endpoint method |

The meaning of each dataset and field is documented with the API at
[docs.ortex.com](https://docs.ortex.com). Row keys in the SDK are the API's field names, so the
two line up.
