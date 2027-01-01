---
title: Naming a stock
sidebar_label: Naming a stock
description: How client.stock names one instrument by venue and ticker, by country, or by ORTEX id, ISIN or FIGI, and why the anchor date matters.
---

# Naming a stock

Every stock endpoint, retail and enterprise, takes the same two path segments:

```text
stock/{namespace}/{identifier}/{domain}/{endpoint}/
```

The namespace says where to look and the identifier says what to look for there. The SDK
models the pair once, as a handle:

```python
aapl = client.stock("NASDAQ", "AAPL")
```

A handle is cheap, immutable and reusable. It carries no network state, so build it once and
call as many endpoints on it as you like. Resolution is the API's job: what the pair resolved to
comes back on every response as `instrument`.

Every stock endpoint is a method on the handle, grouped as the URL groups them; see
[Calling endpoints](endpoints.md).

## A venue and a ticker

The positional form takes a venue and a ticker. A venue can be written three ways, and the API
treats them alike:

| Namespace | Example | Meaning |
|---|---|---|
| An ORTEX exchange symbol | `NYSE`, `NASDAQ`, `LSE` | That exchange. |
| A MIC, operating or segment | `XNYS`, `XNGS`, `XLON` | The exchange or exchanges with that MIC. `instrument.mic` and `instrument.operating_mic` both paste straight back in. |
| An ISO 3166-1 alpha-2 country code | `US`, `CA`, `GB` | Every exchange in that country, when you know where a stock trades but not on which exchange. |

```python
client.stock("NYSE", "AMC")
client.stock("XNAS", "AAPL")
client.stock("GB", "VOD")
```

Venues and tickers are case-insensitive, so the SDK sends them as you wrote them.

## An identifier instead

The five identifier schemes have named constructors, so the keyword cannot be mistyped:

```python
client.stock.isin("US00165C1045")
client.stock.figi("BBG000B9XRY4")
client.stock.tid(6684014)
client.stock.sid(3020802)
client.stock.cid(1045749)
```

| Constructor | Takes | Resolves to |
|---|---|---|
| `tid` | an ORTEX trading-item id, `ortexTid` | exactly that listing, even one no longer active |
| `sid` | an ORTEX security id, `ortexSid` | that security's primary listing |
| `cid` | an ORTEX company id, `ortexCid` | the company's primary security, then its primary listing |
| `isin` | an ISIN | the security that held the ISIN on the anchor date, then its primary listing |
| `figi` | a FIGI | an exchange-level FIGI is exactly that listing; a share-class FIGI names a security, then its primary listing |

The ORTEX ids are the public ids every response reports as `instrument.ortex_tid`,
`instrument.ortex_sid` and `instrument.ortex_cid`. `client.stock("isin", "US00165C1045")` is the
same handle; the keyword is case-insensitive and always means its scheme.

## The anchor date

**Tickers are reused.** When a company changes its ticker, or a ticker passes from one company
to another, the API resolves the ticker as of your anchor date: `from_date`, or `to_date` if you
sent none. The response is about the listing that held the ticker on that date, and `instrument`
tells you which one that was.

ISINs move between securities in the same way. ORTEX ids and FIGIs are never reassigned, so they
resolve the same on any date. For anything automated, name the stock by `tid`, `figi` or `isin`
rather than by ticker, or read `instrument.ortex_tid` from a first response and use that:

```python
first = client.stock("NASDAQ", "AAPL").short.short_interest(from_date="2026-01-01")
stable = client.stock.tid(first.instrument.ortex_tid)
```

Endpoints without a date window have no anchor date. On those, `sid`, `cid`, `isin` and a
share-class FIGI resolve only to active listings, as a ticker does; `tid` and an exchange-level
FIGI reach a listing even when it is no longer active.

## Every listing of a security

An ISIN, `sid`, `cid` or share-class FIGI answers for the security's main listing only. To reach
another listing, ask for the security's listings and use the one you want:

```python
listings = client.stock.isin("GB00BH4HKS39").reference.listings()
```

Each row's `ortexTid`, or its `exchangeSymbol` and `ticker`, pastes straight back into a handle.

## Validation

The SDK checks only what it can: both segments are non-empty strings, an ORTEX id may be passed
as an integer, and neither segment contains `/` or is `.` or `..`. Everything else is the API's call. A value that
cannot be an identifier in its scheme, such as an ISIN with a wrong check digit, raises
[`ValidationError`](errors.md) with the code `invalidIdentifier`; a well-formed identifier that
matches nothing raises `InstrumentNotFoundError`.

## Enterprise

`client.enterprise.stock(...)` takes the same forms and returns the enterprise handle, which carries that tree's groups, bound to
the enterprise tree:

```python
client.enterprise.stock("NYSE", "AMC")
client.enterprise.stock.isin("US00165C1045")
```
