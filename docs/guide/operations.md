---
title: The operation index
sidebar_label: The operation index
description: Every endpoint the SDK serves as data, with its parameters and their kinds, plans, add-ons and charging, how to get a method from an operation id, which operations have no method, and what stays stable.
---

# The operation index

The endpoint methods are generated from the API's specification, and the same run writes an index
of them. `ortex.OPERATIONS` describes every endpoint the SDK serves, `client.method()` turns an
entry back into the method, and `ortex.EXCLUDED_OPERATIONS` names the operations that have no
method. A program built on the SDK, such as a tool server, a spreadsheet add-in or a documentation
page, reads the endpoints from here. Nothing on this page needs a name that starts with an
underscore.

## Listing operations

`ortex.OPERATIONS` is a read-only mapping from operation id to `ortex.Operation`, in the order of
the ids. The id is the `operationId` of the API's specification, so it is the name the
[API documentation](https://docs.ortex.com) uses for the endpoint.

```python
retail = [operation for operation in ortex.OPERATIONS.values() if operation.tree == "retail"]
enterprise = [operation for operation in ortex.OPERATIONS.values() if operation.tree == "enterprise"]

for operation in retail[:5]:
    print(operation.id, operation.http_method, operation.path, operation.summary)
```

An entry carries the endpoint's HTTP method, its URL path as a template, its tree, its one-line
summary, its longer `description` and its parameters:

```python
operation = ortex.OPERATIONS["stock_short_interest_retrieve"]

operation.path         # "/api/v11/stock/{namespace}/{identifier}/short/short_interest/"
operation.http_method  # "GET"
operation.tree         # "retail"
operation.summary      # one line
operation.description  # the paragraphs the method's docstring opens with, or "" when there are none

for parameter in operation.parameters:
    print(parameter.name, parameter.location, parameter.required, parameter.type, parameter.default)
```

`parameters` lists the path parameters first, in the order of the path, then the query parameters
and then the body's, each in the order of the method's signature. The API's `format` query
parameter and the `Accept` header are left out, as they are from the methods: the SDK always asks
for JSON. Each is an `ortex.Parameter`:

| Field | What it holds |
|---|---|
| `name` | The name, as the API and the method spell it |
| `location` | `"path"`, `"query"` or `"body"` |
| `required` | Whether a call must pass it; a path parameter always is |
| `type` | The method's annotation as text, such as `"int"`, `"DateLike"` or `"Literal['1m', '1w']"`; `"str"` for a path parameter. For display |
| `kind` | The kind of value: `"string"`, `"integer"`, `"number"`, `"boolean"`, `"date"`, `"datetime"` or `"object"` |
| `many` | `True` when the parameter takes a sequence of values of that kind |
| `choices` | The values the API accepts, or `None` when it does not enumerate them; when `many` is true, the values each element may take |
| `default` | What the API uses when the parameter is left out, or `None` when the specification names none |
| `description` | What the parameter does, in the words of the method's docstring; for a path parameter, which the method does not take, the API's specification's text for it, with a link to the API documentation reduced to its text |

The SDK never sends `default`: a parameter you leave out is left out of the request, as
[Calling endpoints](endpoints.md#parameters) describes.

`kind` and `many` say what to pass without reading `type`. A `"date"` takes what a `DateLike`
parameter takes and a `"datetime"` what a `DateTimeLike` one takes, as
[Calling endpoints](endpoints.md#parameters) describes; an `"object"` is a `dict`. An enumeration
has the kind of its values, so `period` below is a `"string"`.

```python
dtc = ortex.OPERATIONS["stock_short_dtc_retrieve"]
period = next(parameter for parameter in dtc.parameters if parameter.name == "period")

period.choices  # ("1m", "1w", "2w", "3m")
period.default  # "3m", which the API uses when period is omitted
period.kind     # "string"
period.many     # False

add = ortex.OPERATIONS["universes_constituents_add"]
constituents = next(parameter for parameter in add.parameters if parameter.name == "constituents")

constituents.kind  # "object"
constituents.many  # True: a sequence of dicts
```

That is enough to describe an operation's input to another program, as a JSON Schema for
instance:

```python
def schema(parameter):
    item = {"type": "string" if parameter.kind in ("date", "datetime") else parameter.kind}
    if parameter.choices:
        item["enum"] = list(parameter.choices)
    value = {"type": "array", "items": item} if parameter.many else item
    return {**value, "description": parameter.description}


ctb = ortex.OPERATIONS["stock_ctb_retrieve"]
tool = {
    "name": ctb.id,
    "description": ctb.description or ctb.summary,
    "input": {
        "type": "object",
        "properties": {parameter.name: schema(parameter) for parameter in ctb.parameters},
        "required": [parameter.name for parameter in ctb.parameters if parameter.required],
    },
}
```

The descriptions are text for a person to read. They keep the line breaks and list items of the
docstring. Code is marked with double backticks, except where the text carries a Markdown code
span that the API's specification writes with single backticks.

## Plans, add-ons and charging

`plans` and `addons` are what the API's specification states for the endpoint, and are empty
tuples where it states none. `charged` says whether a call costs credits, and `charged_per_page`
whether every page fetched does.

```python
chain = ortex.OPERATIONS["stock_options_chain_retrieve"]

chain.plans             # the plans that include the endpoint
chain.addons            # ("options",)
chain.charged           # True
chain.charged_per_page  # True

needs_an_addon = [operation.id for operation in ortex.OPERATIONS.values() if operation.addons]
free = [operation.id for operation in ortex.OPERATIONS.values() if not operation.charged]
```

`plans` is for display. Its values are the specification's own lowercase names for the plans an
endpoint is listed under, and they are not the values of `client.key_info.tier`: a tier is
reported capitalized, there are tiers the lists never name, and enterprise access is the flag
`client.key_info.enterprise`, not a tier. Do not refuse a call because the key's tier is missing
from `plans`; the API serves keys the list leaves out. What a key may actually call is the API's
decision: a call outside the key's plan raises
[`EndpointNotInPlanError` or `AddOnRequiredError`](errors.md).

## Pagination

`paginated` is true for an operation that takes `page`, which is every endpoint that answers in
pages:

```python
paged = [operation.id for operation in ortex.OPERATIONS.values() if operation.paginated]

ortex.OPERATIONS["stock_short_interest_retrieve"].paginated  # True
ortex.OPERATIONS["universes_create"].paginated               # False
```

## Getting a method by id

`client.method(operation_id, **path_parameters)` returns the endpoint method for an operation,
bound to the client. It sends nothing; calling the method does.

```python
ctb = client.method("stock_ctb_retrieve", namespace="NYSE", identifier="AMC")
response = ctb(from_date="2026-01-01")

response.df
```

That is the method `client.stock("NYSE", "AMC").short.ctb`, reached through the same tree, so the
path parameters are validated exactly as they are there. Pass them by the names the entry gives:
`namespace` and `identifier` for a stock endpoint, `universe_name` for a universe, and none for
most others.

```python
client.method("bulk_ctb_retrieve")(index="US500", date="2026-03-31")
client.method("universes_constituents_list", universe_name="growth")()
client.method("enterprise_stock_ctb_retrieve", namespace="isin", identifier="US00165C1045")
```

With the entry's `parameters`, a program can route a call it knows only as an id and a dictionary
of arguments:

```python
def call(operation_id, arguments):
    operation = ortex.OPERATIONS[operation_id]
    path = {p.name: arguments[p.name] for p in operation.parameters if p.location == "path"}
    rest = {name: value for name, value in arguments.items() if name not in path}
    return client.method(operation_id, **path)(**rest)


response = call("stock_ctb_retrieve", {"namespace": "NYSE", "identifier": "AMC", "from_date": "2026-01-01"})
```

`client.method()` raises before anything is sent:

| Mistake | Raises |
|---|---|
| An id that is not in `ortex.OPERATIONS` | `ValueError` naming the id, with the reason when the id is in `ortex.EXCLUDED_OPERATIONS` |
| A path parameter missing, or one the operation's path does not have | `TypeError` naming them |
| A path parameter that is empty, contains `/`, is `.` or `..`, or is neither a string nor an integer | The `ValueError` or `TypeError` that `client.stock(...)` raises for it |

## Operations without a method

An operation that a hand-written part of the client serves has no generated method. And where
the retail and the enterprise specification publish one endpoint under two ids, the SDK uses one
of them and the other leads nowhere. `ortex.EXCLUDED_OPERATIONS` is a read-only mapping from each
such id to the reason:

```python
for operation_id, reason in ortex.EXCLUDED_OPERATIONS.items():
    print(operation_id, reason)

"whoami_retrieve" in ortex.EXCLUDED_OPERATIONS  # True: the client reads it as client.key_info
ortex.EXCLUDED_OPERATIONS["enterprise_whoami_retrieve"]  # "The same endpoint as whoami_retrieve. ..."
```

Every operation id in the API's specifications is a key of exactly one of the two mappings.

## What stays stable

The shape of the index follows the SDK's version:

- The two mappings, `client.method()`, and the names and meanings of the fields of `Operation`
  and `Parameter` change only in a major release. So do the values `location`, `tree` and `kind`
  can take: the seven kinds above are all there are.
- Fields are added to `Operation` and `Parameter` in minor releases. Build the two classes by
  keyword, or better not at all, and read their fields by name.
- `type` is text for display, and its spelling can change in any release. Use `kind`, `many`,
  `choices`, `required` and `location` for logic.

The contents of the index follow the API:

- Which ids there are, an operation's parameters and whether each is required, `choices`,
  `default`, `plans`, `addons`, the charging flags, the descriptions and the reasons in
  `ortex.EXCLUDED_OPERATIONS` are what the API's specification said when the release was built.
  Any release can add, drop or rename an id or change a parameter, as it can for the method the
  id leads to.
- The changelog of a release names every id it dropped or renamed.
- A program that stores ids should check them against `ortex.OPERATIONS` when it starts, or pin
  the SDK version.
