"""Generated from the vendored v11 specs by tools/generate.py. Do not edit; regenerate instead."""

from typing import Literal

Scalar = str | int | float | bool
Kind = Literal["string", "integer", "number", "boolean", "date", "datetime", "object"]
ParameterRecord = tuple[
    str, Literal["path", "query", "body"], bool, str, Kind, bool, tuple[Scalar, ...] | None, Scalar | None, int
]
OperationRecord = tuple[
    str,
    str,
    str,
    Literal["retail", "enterprise"],
    str,
    str,
    tuple[ParameterRecord, ...],
    tuple[str, ...],
    tuple[str, ...],
    bool,
    bool,
    tuple[str | tuple[str, ...], ...],
    str,
]

DESCRIPTIONS: tuple[str, ...] = (
    "'Active' excludes the passive index-fund mega-managers; 'Passive giant' returns only them.",
    "A non-empty list of constituent identifiers.",
    "Branch of government (case-insensitive exact match): 'Legislative' covers House "
    "and Senate, 'Executive' executive-branch officials, 'Judicial' federal judges "
    "and justices.",
    "Comma-separated ORTEX index codes, matched case-insensitively: HSI, HSCEI or "
    "HSTECH. Omit it for every index served by expiry. Any other code is rejected "
    "with 400 invalidSelection.",
    "Comma-separated committee names; a trade matches when its filer sits on any of "
    "them (case-insensitive). For executive-branch filers this field holds the "
    "agency, for judicial filers the court.",
    "Comma-separated index identifiers, e.g. US500, matched case-insensitively. Use "
    "the index values the index_list endpoint returns; for an index with no "
    "identifier yet, its indexName. An index ORTEX does not forecast is rejected with"
    " 404 indexNotFound.",
    "Comma-separated index identifiers, e.g. US500, matched case-insensitively. Use "
    "the index values the index_list endpoint returns; for an index with no "
    "identifier yet, its indexName. Omit it for every forecast index. An index ORTEX "
    "does not forecast is rejected with 400 invalidSelection.",
    "Comma-separated list of action types to include. Valid values: split, dividend, "
    "deal, spinoff, buyback, index_change, lockup_expiry. Omit to include every "
    "action type.",
    "Comma-separated list of optional fields to add to each row. Valid values: "
    "`headline`, `body`, `provenance`, `pulse_type`, `theme`, `identifiers`. Omitted "
    "by default because each costs a query or a Markdown render per row, and most "
    "callers listing content are building an index rather than reading the articles. "
    "Unrecognized names are ignored.",
    "Comma-separated topic slugs. Rows matching **any** requested topic are returned,"
    " so `topics=short_interest,options` reads as 'short interest or options'. A "
    "value naming no known topic returns an empty result rather than silently "
    "widening the response.",
    "Custom weights, replacing ORTEX's standard weight set: a comma-separated list of"
    " metric:weight pairs, each weight an integer from 0 to 100, metric names case-"
    "sensitive (lower case, as listed). Any component metric you leave out is "
    "weighted 0; a family key (quality, growth, momentum, value) scales its family "
    "and one you leave out keeps its standard weight. At least one component must be "
    "weighted above 0. At most 75 pairs. Omit to score with the standard weights. An "
    "unknown or retired metric, a weight outside 0-100, a repeated metric, or no "
    "component above 0 returns 400 invalidWeights.",
    "Default as_of (YYYY-MM-DD) for every exchange_symbol + ticker item that does not carry its own.",
    "Filer name (case-insensitive substring match).",
    "Filer name (case-insensitive substring; the most active matching filer is "
    "chosen). Provide either filer_cik or filer_name.",
    "Free-text search across the headline and body. Supports quoted phrases and "
    "`-exclusion` the way a search engine does. Capped at 100 characters; anything "
    "longer is truncated rather than rejected.",
    "How correlation weight is distributed across the returned peers. Negative "
    "correlations are clamped to zero before weighting. linear (the default): weight "
    "is proportional to the raw correlation. power: each correlation is raised to the"
    " power 1.25 before normalizing, which separates strong peers from weak ones "
    "without collapsing the lower-ranked ones. softmax: a softmax over correlations "
    "scaled by a temperature of 0.1, which concentrates weight on the strongest "
    "peers. Values are lower case and case-sensitive, as in v1; any other value "
    "returns 400 invalidModel.",
    "How long the token should live, in seconds (60-3600). Defaults to 3600, the "
    "longest the logo service allows. Mint one per page view, or one every few "
    "minutes and share it across a session.",
    "How many upcoming events to return, nearest first: 1 to 24; defaults to 4. "
    "Events after the eighth reach up to four calendar years ahead. Anything else "
    "returns 400 invalidNumEvents.",
    "Inclusive earliest announcement date. Format: YYYY-MM-DD. Defaults to seven days before today.",
    "Inclusive earliest date (the effective date, or the announcement date with "
    "date_basis=announced). Format: YYYY-MM-DD. Omit it to start at the beginning of "
    "the history.",
    "Inclusive earliest date a membership period must overlap. Format: YYYY-MM-DD. "
    "Omit it to start at the beginning of the history.",
    "Inclusive earliest date. Format: YYYY-MM-DD. Defaults to 30 days before to_date."
    " A row is dated by its transaction date where the venue publishes one, otherwise"
    " by its publication date.",
    "Inclusive earliest filed date. Format: YYYY-MM-DD. Defaults to 30 days before to_date.",
    "Inclusive earliest filed date. Format: YYYY-MM-DD. Defaults to one year before to_date.",
    "Inclusive earliest report (filing) date. Format: YYYY-MM-DD. Defaults to one year before to_date.",
    "Inclusive earliest report date. Format: YYYY-MM-DD. Defaults to seven days before to_date.",
    "Inclusive earliest trade date. Format: YYYY-MM-DD. Events whose trade date is "
    "not yet scheduled are always included.",
    "Inclusive end of the returned date window (defaults to today). Format: YYYY-MM-DD.",
    "Inclusive end of the returned date window. Required - a missing value returns "
    "400 invalidDateRange. Format: YYYY-MM-DD.",
    "Inclusive latest announcement date. Format: YYYY-MM-DD. Defaults to 30 days "
    "after from_date, so the default window reaches into upcoming announcements. The "
    "window may span at most 31 days.",
    "Inclusive latest date (defaults to today). Format: YYYY-MM-DD. The window may "
    "span at most 92 days with a country or insider_name filter, and at most 31 days "
    "without one.",
    "Inclusive latest date (the effective date, or the announcement date with "
    "date_basis=announced) (defaults to today). Format: YYYY-MM-DD.",
    "Inclusive latest date a membership period must overlap (defaults to today). Format: YYYY-MM-DD.",
    "Inclusive latest filed date (defaults to today). Format: YYYY-MM-DD. The window may span at most 92 days.",
    "Inclusive latest filed date (defaults to today). Format: YYYY-MM-DD. The window may span at most one year.",
    "Inclusive latest report (filing) date (defaults to today). Format: YYYY-MM-DD. "
    "The window may span at most one year.",
    "Inclusive latest report date (defaults to today). Format: YYYY-MM-DD. The window may span at most 31 days.",
    "Inclusive latest trade date. Format: YYYY-MM-DD. Defaults to three months after from_date.",
    "Inclusive start of the returned date window. Format: YYYY-MM-DD.",
    "Inclusive start of the returned date window. Format: YYYY-MM-DD.\n"
    "Also selects the instrument: the ticker resolves to the listing that held it on "
    "the exchange in the URL path on this date. To retrieve a delisted or renamed "
    "company, use its former exchange and ticker with a `from_date` from when it was "
    "listed. An identifier path (`/stock/isin|figi|sid|cid/<value>/...`) resolves at "
    "this date too. The `instrument` block in the response names the company the data"
    " belongs to.",
    "Inclusive start of the returned date window. Required - a missing value returns "
    "400 invalidDateRange. Also anchors instrument resolution: the instrument that "
    "owned the ticker at this date is the one the whole response describes. Format: "
    "YYYY-MM-DD.",
    "Insider name (case-insensitive substring match; EDGAR names read SURNAME FIRSTNAME).",
    "Insider name (case-insensitive substring; the most active matching insider is "
    "chosen). Provide either insider_cik or insider_name.",
    "Keep only stocks in these market-cap bands: a comma-separated list of nano, "
    "micro, small, mid, large and mega (case-insensitive). An unknown band returns "
    "400 invalidMarketCap, whose message lists the valid ones.",
    "Keep only stocks with a market cap below this many million USD (exclusive). A "
    "negative or non-numeric value, or one below market_cap_min, returns 400 "
    "invalidMarketCap.",
    "Keep only stocks with a market cap of at least this many million USD "
    "(inclusive). A negative or non-numeric value returns 400 invalidMarketCap.",
    "Limit the list to entries that are currently active (`true`) or to those that "
    "have been delisted or retired (`false`). Omit it for both. Any other value "
    "returns 400 invalidActive.",
    "Limit the result to one country, as an ISO 3166-1 alpha-2 code (case-"
    "insensitive). Omit it for every country covered. A code that is not covered "
    "returns 400 invalidCountry, whose message lists the codes that are valid.",
    "Name of the official who filed (case-insensitive substring match).",
    "Normalized transaction type, the same vocabulary in every market: buy, sell, "
    "grant, exercise, withhold, subscribe, transfer, other.",
    "Number of peers to return: the top N by correlation, 1 to 1000; defaults to 100."
    " Anything else returns 400 invalidNumPeers. (v1 called this weight.)",
    "Number of strikes returned each side of the at-the-money strike (default: 20, "
    "maximum: 500). Ignored when 'all_data' is true.",
    "Number of strikes returned each side of the at-the-money strike (default: 20, "
    "maximum: 500). Ignored when 'all_data' is true. Requests widening the window "
    "beyond the default are charged proportionally to the number of strikes returned.",
    "Only changes of this kind: add (joined the index), delete (left it) or initial "
    "(a member on the first date of the history, which is not an announced change). "
    "Omit it for all three. Any other value returns 400 invalidSelection.",
    "Only consider contracts expiring within this many days. Defaults to 1000.",
    "Pass true to add each stock's cost to borrow as published at the snapshot "
    "instant (costToBorrow and costToBorrowAt), null before 2022-03-21 12:00 UTC. Off"
    " by default. Any value other than true or false returns 400 invalidCostToBorrow.",
    "Period over which the average volume is calculated. Can be '1w', '2w' '1m', '3m'. Default is '3m'.",
    "Restrict the catalog to one theme tag, e.g. `semiconductors`. Series are tagged "
    "by theme rather than by a GICS code, so a taxonomy revision does not silently "
    "change what a series covers.",
    "Restrict the response to one market. Case-insensitive. This endpoint covers: "
    "`AL`, `BY`, `JP`, `MD`, `UA`, `US`, `XK`. Omit it to receive every market at "
    "once - the rows carry their own `market`, so one request is enough to chart all "
    "of them. An unrecognized value returns `400 invalidMarket` naming the accepted "
    "set.",
    "Restrict the response to one market. Case-insensitive. This endpoint covers: "
    "`AT`, `AU`, `BE`, `BG`, `CH`, `CY`, `CZ`, `DE`, `DK`, `EE`, `ES`, `EU`, `EU-"
    "EFTA-UK`, `FI`, `FR`, `GB`, `GR`, `HK`, `HR`, `HU`, `IE`, `IN`, `IS`, `IT`, "
    "`JP`, `KR`, `LT`, `LU`, `LV`, `MT`, `MX`, `MY`, `NL`, `NO`, `NZ`, `PL`, `PT`, "
    "`RO`, `SE`, `SG`, `SI`, `SK`, `UA`, `US`, `US-CA`, `US-CO`, `US-CT`, `US-ME`, "
    "`US-MN`, `US-MO`, `US-MT`, `US-NJ`, `US-NM`, `US-NY`, `US-OR`, `US-TN`, `US-WA`."
    " Omit it to receive every market at once - the rows carry their own `market`, so"
    " one request is enough to chart all of them. An unrecognized value returns `400 "
    "invalidMarket` naming the accepted set.",
    "Restrict the response to one market. Case-insensitive. This endpoint covers: "
    "`AT`, `AU`, `BR`, `CA`, `CH`, `ES`, `EUROPE`, `FR`, `GB`, `IE`, `IN`, `KR`, "
    "`MX`, `NL`, `NO`, `PE`, `SE`, `TR`, `TW`, `US`. Omit it to receive every market "
    "at once - the rows carry their own `market`, so one request is enough to chart "
    "all of them. An unrecognized value returns `400 invalidMarket` naming the "
    "accepted set.",
    "Restrict the response to one market. Case-insensitive. This endpoint covers: "
    "`AU`, `CA`, `US`. Omit it to receive every market at once - the rows carry their"
    " own `market`, so one request is enough to chart all of them. An unrecognized "
    "value returns `400 invalidMarket` naming the accepted set.",
    "Restrict the response to one market. Case-insensitive. This endpoint covers: "
    "`BR`, `CL`, `US`. Omit it to receive every market at once - the rows carry their"
    " own `market`, so one request is enough to chart all of them. An unrecognized "
    "value returns `400 invalidMarket` naming the accepted set.",
    "Restrict the response to one market. Case-insensitive. This endpoint covers: "
    "`BR`, `JP`, `US`. Omit it to receive every market at once - the rows carry their"
    " own `market`, so one request is enough to chart all of them. An unrecognized "
    "value returns `400 invalidMarket` naming the accepted set.",
    "Restrict the response to one market. Case-insensitive. This endpoint covers: "
    "`BR`. Omit it to receive every market at once - the rows carry their own "
    "`market`, so one request is enough to chart all of them. An unrecognized value "
    "returns `400 invalidMarket` naming the accepted set.",
    "Restrict the response to one market. Case-insensitive. This endpoint covers: "
    "`CA`, `DE`, `EA`, `ES`, `EU`, `FR`, `GB`, `IT`, `NL`, `PL`, `SE`, `US`. Omit it "
    "to receive every market at once - the rows carry their own `market`, so one "
    "request is enough to chart all of them. An unrecognized value returns `400 "
    "invalidMarket` naming the accepted set.",
    "Restrict the response to one market. Case-insensitive. This endpoint covers: "
    "`CA`, `EUROPE`, `US`. Omit it to receive every market at once - the rows carry "
    "their own `market`, so one request is enough to chart all of them. An "
    "unrecognized value returns `400 invalidMarket` naming the accepted set.",
    "Restrict the response to one market. Case-insensitive. This endpoint covers: "
    "`CA`, `GB`, `US`. Omit it to receive every market at once - the rows carry their"
    " own `market`, so one request is enough to chart all of them. An unrecognized "
    "value returns `400 invalidMarket` naming the accepted set.",
    "Restrict the response to one market. Case-insensitive. This endpoint covers: "
    "`CN`. Omit it to receive every market at once - the rows carry their own "
    "`market`, so one request is enough to chart all of them. An unrecognized value "
    "returns `400 invalidMarket` naming the accepted set.",
    "Restrict the response to one market. Case-insensitive. This endpoint covers: "
    "`DE`, `EA`, `ES`, `EU`, `FR`, `GB`, `IT`, `NL`, `PL`, `SE`. Omit it to receive "
    "every market at once - the rows carry their own `market`, so one request is "
    "enough to chart all of them. An unrecognized value returns `400 invalidMarket` "
    "naming the accepted set.",
    "Restrict the response to one market. Case-insensitive. This endpoint covers: "
    "`ES`, `IN`. Omit it to receive every market at once - the rows carry their own "
    "`market`, so one request is enough to chart all of them. An unrecognized value "
    "returns `400 invalidMarket` naming the accepted set.",
    "Restrict the response to one market. Case-insensitive. This endpoint covers: "
    "`GLOBAL`. Omit it to receive every market at once - the rows carry their own "
    "`market`, so one request is enough to chart all of them. An unrecognized value "
    "returns `400 invalidMarket` naming the accepted set.",
    "Restrict the response to one market. Case-insensitive. This endpoint covers: "
    "`HK`, `SG`. Omit it to receive every market at once - the rows carry their own "
    "`market`, so one request is enough to chart all of them. An unrecognized value "
    "returns `400 invalidMarket` naming the accepted set.",
    "Restrict the response to one market. Case-insensitive. This endpoint covers: "
    "`HK`. Omit it to receive every market at once - the rows carry their own "
    "`market`, so one request is enough to chart all of them. An unrecognized value "
    "returns `400 invalidMarket` naming the accepted set.",
    "Restrict the response to one market. Case-insensitive. This endpoint covers: "
    "`IN`. Omit it to receive every market at once - the rows carry their own "
    "`market`, so one request is enough to chart all of them. An unrecognized value "
    "returns `400 invalidMarket` naming the accepted set.",
    "Restrict the response to one market. Case-insensitive. This endpoint covers: "
    "`JP`, `KR`, `US`. Omit it to receive every market at once - the rows carry their"
    " own `market`, so one request is enough to chart all of them. An unrecognized "
    "value returns `400 invalidMarket` naming the accepted set.",
    "Restrict the response to one market. Case-insensitive. This endpoint covers: "
    "`JP`, `NZ`. Omit it to receive every market at once - the rows carry their own "
    "`market`, so one request is enough to chart all of them. An unrecognized value "
    "returns `400 invalidMarket` naming the accepted set.",
    "Restrict the response to one market. Case-insensitive. This endpoint covers: "
    "`MO`, `US-NJ`, `US-NV`, `US-NY`, `US-PA`. Omit it to receive every market at "
    "once - the rows carry their own `market`, so one request is enough to chart all "
    "of them. An unrecognized value returns `400 invalidMarket` naming the accepted "
    "set.",
    "Restrict the response to one market. Case-insensitive. This endpoint covers: "
    "`NL`, `TW`. Omit it to receive every market at once - the rows carry their own "
    "`market`, so one request is enough to chart all of them. An unrecognized value "
    "returns `400 invalidMarket` naming the accepted set.",
    "Restrict the response to one market. Case-insensitive. This endpoint covers: "
    "`NO`, `US`. Omit it to receive every market at once - the rows carry their own "
    "`market`, so one request is enough to chart all of them. An unrecognized value "
    "returns `400 invalidMarket` naming the accepted set.",
    "Restrict the response to one market. Case-insensitive. This endpoint covers: "
    "`TW`. Omit it to receive every market at once - the rows carry their own "
    "`market`, so one request is enough to chart all of them. An unrecognized value "
    "returns `400 invalidMarket` naming the accepted set.",
    "Restrict the response to one market. Case-insensitive. This endpoint covers: "
    "`US-CA`. Omit it to receive every market at once - the rows carry their own "
    "`market`, so one request is enough to chart all of them. An unrecognized value "
    "returns `400 invalidMarket` naming the accepted set.",
    "Restrict the response to one market. Case-insensitive. This endpoint covers: "
    "`US-MA`, `US-NJ`, `US-NY`, `US-PA`. Omit it to receive every market at once - "
    "the rows carry their own `market`, so one request is enough to chart all of "
    "them. An unrecognized value returns `400 invalidMarket` naming the accepted set.",
    "Restrict the response to one market. Case-insensitive. This endpoint covers: "
    "`US-NY`. Omit it to receive every market at once - the rows carry their own "
    "`market`, so one request is enough to chart all of them. An unrecognized value "
    "returns `400 invalidMarket` naming the accepted set.",
    "Restrict the response to one market. Case-insensitive. This endpoint covers: "
    "`US-TX`. Omit it to receive every market at once - the rows carry their own "
    "`market`, so one request is enough to chart all of them. An unrecognized value "
    "returns `400 invalidMarket` naming the accepted set.",
    "Restrict the response to one market. Case-insensitive. This endpoint covers: "
    "`US`, `US-CA`. Omit it to receive every market at once - the rows carry their "
    "own `market`, so one request is enough to chart all of them. An unrecognized "
    "value returns `400 invalidMarket` naming the accepted set.",
    "Restrict the response to one market. Case-insensitive. This endpoint covers: "
    "`US`. Omit it to receive every market at once - the rows carry their own "
    "`market`, so one request is enough to chart all of them. An unrecognized value "
    "returns `400 invalidMarket` naming the accepted set.",
    "Restrict the response to one measure within this dataset. Case-insensitive. "
    "Carried here: `ads_crashes`, `ads_driverless_crashes`, `ads_injury_crashes`, "
    "`adas_crashes`, `adas_fatal_crashes`, `cpuc_deployment_driverless_trips`, "
    "`cpuc_deployment_driverless_passengers`, "
    "`cpuc_deployment_driverless_vehicle_miles`, "
    "`cpuc_deployment_driverless_passenger_miles`, `cpuc_deployment_drivered_trips`, "
    "`cpuc_deployment_drivered_passengers`, `cpuc_deployment_drivered_vehicle_miles` "
    "(and 16 more - see the Alt Data catalog). Omit it to receive every measure. A "
    "slug is unique within a publisher rather than globally, so where several "
    "publishers in this dataset use the same one, pair it with `market` or `source` -"
    " an ambiguous slug returns `400 invalidSeries` naming the alternatives rather "
    "than guessing which country you meant.",
    "Restrict the response to one measure within this dataset. Case-insensitive. "
    "Carried here: `airline_passengers_uplifted`, `airline_seat_km_available`, "
    "`airline_passenger_load_factor`, `airline_cargo_tonnes_uplifted`, "
    "`airport_terminal_passengers`, `airport_air_transport_movements`, "
    "`airport_freight_tonnes`, `punctuality_airport_on_time_pct`, "
    "`punctuality_airport_cancelled_pct`, `punctuality_airline_on_time_pct`, "
    "`punctuality_airline_cancelled_pct`, `airport_passengers` (and 68 more - see the"
    " Alt Data catalog). Omit it to receive every measure. A slug is unique within a "
    "publisher rather than globally, so where several publishers in this dataset use "
    "the same one, pair it with `market` or `source` - an ambiguous slug returns `400"
    " invalidSeries` naming the alternatives rather than guessing which country you "
    "meant.",
    "Restrict the response to one measure within this dataset. Case-insensitive. "
    "Carried here: `airport_passengers_domestic`, `airport_passengers_international`,"
    " `airport_departures_domestic`, `airport_departures_international`, "
    "`airport_seats_domestic`, `airport_seats_international`, "
    "`state_passengers_domestic`, `state_passengers_international`, "
    "`state_departures_domestic`, `state_departures_international`, "
    "`state_seats_domestic`, `state_seats_international` (and 21 more - see the Alt "
    "Data catalog). Omit it to receive every measure. A slug is unique within a "
    "publisher rather than globally, so where several publishers in this dataset use "
    "the same one, pair it with `market` or `source` - an ambiguous slug returns `400"
    " invalidSeries` naming the alternatives rather than guessing which country you "
    "meant.",
    "Restrict the response to one measure within this dataset. Case-insensitive. "
    "Carried here: `announced_value`, `announced_awards`, `multiple_award_ceiling`, "
    "`obligated_at_award`, `notified_sale_value`, `notifications`, `notified_sale`, "
    "`award_flow`, `award_flow_settled`, `award_flow_estimate`, "
    "`obligation_to_announcement_ratio`. Omit it to receive every measure. A slug is "
    "unique within a publisher rather than globally, so where several publishers in "
    "this dataset use the same one, pair it with `market` or `source` - an ambiguous "
    "slug returns `400 invalidSeries` naming the alternatives rather than guessing "
    "which country you meant.",
    "Restrict the response to one measure within this dataset. Case-insensitive. "
    "Carried here: `area_median_price_1000kwh`, `area_lowest_price_1000kwh`, "
    "`area_median_price_500kwh`, `area_median_price_2000kwh`, "
    "`area_median_fixed_12m_price_1000kwh`, `area_renewable_share_pct`, "
    "`area_plan_count`, `area_provider_count`, `fixed_12m_median_price`, "
    "`fixed_12m_lowest_price`, `fixed_12m_matched_index`, `provider_count` (and 2 "
    "more - see the Alt Data catalog). Omit it to receive every measure. A slug is "
    "unique within a publisher rather than globally, so where several publishers in "
    "this dataset use the same one, pair it with `market` or `source` - an ambiguous "
    "slug returns `400 invalidSeries` naming the alternatives rather than guessing "
    "which country you meant.",
    "Restrict the response to one measure within this dataset. Case-insensitive. "
    "Carried here: `author_tokens`, `model_tokens`. Omit it to receive every measure."
    " A slug is unique within a publisher rather than globally, so where several "
    "publishers in this dataset use the same one, pair it with `market` or `source` -"
    " an ambiguous slug returns `400 invalidSeries` naming the alternatives rather "
    "than guessing which country you meant.",
    "Restrict the response to one measure within this dataset. Case-insensitive. "
    "Carried here: `br_operating_previews`, `br_material_facts`, "
    "`br_results_releases`. Omit it to receive every measure. A slug is unique within"
    " a publisher rather than globally, so where several publishers in this dataset "
    "use the same one, pair it with `market` or `source` - an ambiguous slug returns "
    "`400 invalidSeries` naming the alternatives rather than guessing which country "
    "you meant.",
    "Restrict the response to one measure within this dataset. Case-insensitive. "
    "Carried here: `broadband_subscribers`, `broadband_market_share_pct`, "
    "`wireless_broadband_subscribers`, `wired_broadband_subscribers`, `mnp_requests`,"
    " `mobile_lines`, `mobile_lines_market`, `fixed_lines`, `fixed_lines_market`, "
    "`broadband_lines`, `broadband_lines_market`, `mobile_port_in` (and 2 more - see "
    "the Alt Data catalog). Omit it to receive every measure. A slug is unique within"
    " a publisher rather than globally, so where several publishers in this dataset "
    "use the same one, pair it with `market` or `source` - an ambiguous slug returns "
    "`400 invalidSeries` naming the alternatives rather than guessing which country "
    "you meant.",
    "Restrict the response to one measure within this dataset. Case-insensitive. "
    "Carried here: `brokerage_fee_income_month`, `brokerage_fee_income_ytd`, "
    "`securities_lending_income_ytd`, `underwriting_income_ytd`, `dealing_gains_ytd`,"
    " `futures_commission_income_ytd`, `current_assets`, `non_current_assets`, "
    "`current_liabilities`, `non_current_liabilities`, `share_capital`. Omit it to "
    "receive every measure. A slug is unique within a publisher rather than globally,"
    " so where several publishers in this dataset use the same one, pair it with "
    "`market` or `source` - an ambiguous slug returns `400 invalidSeries` naming the "
    "alternatives rather than guessing which country you meant.",
    "Restrict the response to one measure within this dataset. Case-insensitive. "
    "Carried here: `bsee_gom_oil`, `bsee_gom_gas`, `sodir_field_oil`, "
    "`sodir_field_gas`, `sodir_field_ngl`, `sodir_field_oil_equivalents`. Omit it to "
    "receive every measure. A slug is unique within a publisher rather than globally,"
    " so where several publishers in this dataset use the same one, pair it with "
    "`market` or `source` - an ambiguous slug returns `400 invalidSeries` naming the "
    "alternatives rather than guessing which country you meant.",
    "Restrict the response to one measure within this dataset. Case-insensitive. "
    "Carried here: `buy_cluster_insiders`, `buy_cluster_value`, "
    "`buy_cluster_first_in_years`, `sell_cluster_insiders`, `sell_cluster_value`. "
    "Omit it to receive every measure. A slug is unique within a publisher rather "
    "than globally, so where several publishers in this dataset use the same one, "
    "pair it with `market` or `source` - an ambiguous slug returns `400 "
    "invalidSeries` naming the alternatives rather than guessing which country you "
    "meant.",
    "Restrict the response to one measure within this dataset. Case-insensitive. "
    "Carried here: `capital_expenditure`, `capital_expenditure_incl_finance_leases`, "
    "`finance_lease_additions`, `finance_lease_payments`. Omit it to receive every "
    "measure. A slug is unique within a publisher rather than globally, so where "
    "several publishers in this dataset use the same one, pair it with `market` or "
    "`source` - an ambiguous slug returns `400 invalidSeries` naming the alternatives"
    " rather than guessing which country you meant.",
    "Restrict the response to one measure within this dataset. Case-insensitive. "
    "Carried here: `car_registrations_group_eu`, "
    "`car_registrations_group_eu_efta_uk`, `car_registrations_brand_eu`, "
    "`car_registrations_brand_eu_efta_uk`, `car_registrations_make_au_vic`, "
    "`car_registrations_be`, `zev_sales_make_us_ca`, `car_registrations_pl`, "
    "`car_registrations_make_ch`, `car_registrations_ie`, `car_registrations_bev_ie`,"
    " `car_registrations_cz` (and 96 more - see the Alt Data catalog). Omit it to "
    "receive every measure. A slug is unique within a publisher rather than globally,"
    " so where several publishers in this dataset use the same one, pair it with "
    "`market` or `source` - an ambiguous slug returns `400 invalidSeries` naming the "
    "alternatives rather than guessing which country you meant.",
    "Restrict the response to one measure within this dataset. Case-insensitive. "
    "Carried here: `carrier_registrations_active`, `carrier_registrations_inactive`, "
    "`carrier_registrations_net`. Omit it to receive every measure. A slug is unique "
    "within a publisher rather than globally, so where several publishers in this "
    "dataset use the same one, pair it with `market` or `source` - an ambiguous slug "
    "returns `400 invalidSeries` naming the alternatives rather than guessing which "
    "country you meant.",
    "Restrict the response to one measure within this dataset. Case-insensitive. "
    "Carried here: `charge_off_rate_gross`, `charge_off_rate_net`, `base_rate`, "
    "`payment_rate`, `portfolio_yield`, `excess_spread`, `delinquency_30_plus`, "
    "`principal_receivables`. Omit it to receive every measure. A slug is unique "
    "within a publisher rather than globally, so where several publishers in this "
    "dataset use the same one, pair it with `market` or `source` - an ambiguous slug "
    "returns `400 invalidSeries` naming the alternatives rather than guessing which "
    "country you meant.",
    "Restrict the response to one measure within this dataset. Case-insensitive. "
    "Carried here: `chip_sales_h100_equivalents`, `chip_sales_units`, "
    "`chip_sales_value`, `chip_stock_h100_equivalents`, `chip_stock_units`, "
    "`cluster_h100_equivalents`, `cluster_count`, `data_center_power`, "
    "`data_center_h100_equivalents`, `data_center_capital_cost`. Omit it to receive "
    "every measure. A slug is unique within a publisher rather than globally, so "
    "where several publishers in this dataset use the same one, pair it with `market`"
    " or `source` - an ambiguous slug returns `400 invalidSeries` naming the "
    "alternatives rather than guessing which country you meant.",
    "Restrict the response to one measure within this dataset. Case-insensitive. "
    "Carried here: `chokepoint_transits`, `chokepoint_transits_container`, "
    "`chokepoint_transits_dry_bulk`, `chokepoint_transits_tanker`, "
    "`chokepoint_transits_general_cargo`, `chokepoint_transits_roro`, "
    "`chokepoint_capacity`, `chokepoint_capacity_container`, "
    "`chokepoint_capacity_dry_bulk`, `chokepoint_capacity_tanker`, `port_calls`, "
    "`port_calls_container` (and 10 more - see the Alt Data catalog). Omit it to "
    "receive every measure. A slug is unique within a publisher rather than globally,"
    " so where several publishers in this dataset use the same one, pair it with "
    "`market` or `source` - an ambiguous slug returns `400 invalidSeries` naming the "
    "alternatives rather than guessing which country you meant.",
    "Restrict the response to one measure within this dataset. Case-insensitive. "
    "Carried here: `cochilco_copper_mine`, `cochilco_molybdenum_mine`, "
    "`coal_production_tons`, `employee_hours`, `average_employees`, `violations`, "
    "`ss_violations`, `fatalities`, `br_cfem_royalties_brl`, "
    "`br_cfem_iron_ore_royalties_brl`, `br_cfem_iron_ore_tonnes`, "
    "`br_cfem_gold_royalties_brl` (and 21 more - see the Alt Data catalog). Omit it "
    "to receive every measure. A slug is unique within a publisher rather than "
    "globally, so where several publishers in this dataset use the same one, pair it "
    "with `market` or `source` - an ambiguous slug returns `400 invalidSeries` naming"
    " the alternatives rather than guessing which country you meant.",
    "Restrict the response to one measure within this dataset. Case-insensitive. "
    "Carried here: `commercial_sales_mwh`, `commercial_customers`, "
    "`commercial_revenue_usd_thousand`, `commercial_price_cents_per_kwh`, "
    "`residential_sales_mwh`, `residential_customers`, "
    "`residential_price_cents_per_kwh`, `industrial_sales_mwh`, "
    "`industrial_price_cents_per_kwh`, `total_sales_mwh`, "
    "`total_revenue_usd_thousand`, `total_customers`. Omit it to receive every "
    "measure. A slug is unique within a publisher rather than globally, so where "
    "several publishers in this dataset use the same one, pair it with `market` or "
    "`source` - an ambiguous slug returns `400 invalidSeries` naming the alternatives"
    " rather than guessing which country you meant.",
    "Restrict the response to one measure within this dataset. Case-insensitive. "
    "Carried here: `complaints`, `complaints_crash_fire_injury`, `recall_campaigns`, "
    "`recall_units`, `investigations_opened`. Omit it to receive every measure. A "
    "slug is unique within a publisher rather than globally, so where several "
    "publishers in this dataset use the same one, pair it with `market` or `source` -"
    " an ambiguous slug returns `400 invalidSeries` naming the alternatives rather "
    "than guessing which country you meant.",
    "Restrict the response to one measure within this dataset. Case-insensitive. "
    "Carried here: `complaints`, `complaints_credit_card`, `complaints_mortgage`, "
    "`complaints_debt_collection`, `complaints_credit_reporting`, "
    "`complaints_vehicle_loan`, `complaints_student_loan`, "
    "`complaints_checking_savings`, `timely_response_rate`, `in_progress_share`. Omit"
    " it to receive every measure. A slug is unique within a publisher rather than "
    "globally, so where several publishers in this dataset use the same one, pair it "
    "with `market` or `source` - an ambiguous slug returns `400 invalidSeries` naming"
    " the alternatives rather than guessing which country you meant.",
    "Restrict the response to one measure within this dataset. Case-insensitive. "
    "Carried here: `complete_response_letters`, `warning_letters`, "
    "`first_generic_approvals`, `first_generic_brand_exposure`. Omit it to receive "
    "every measure. A slug is unique within a publisher rather than globally, so "
    "where several publishers in this dataset use the same one, pair it with `market`"
    " or `source` - an ambiguous slug returns `400 invalidSeries` naming the "
    "alternatives rather than guessing which country you meant.",
    "Restrict the response to one measure within this dataset. Case-insensitive. "
    "Carried here: `confirmed_flocks`, `commercial_flocks`, `backyard_flocks`, "
    "`birds_affected`, `birds_affected_layers`, `birds_affected_broilers`, "
    "`birds_affected_turkeys`, `backyard_flocks_monthly`, `commercial_flocks_weekly`,"
    " `backyard_flocks_weekly`, `dairy_herds_weekly`. Omit it to receive every "
    "measure. A slug is unique within a publisher rather than globally, so where "
    "several publishers in this dataset use the same one, pair it with `market` or "
    "`source` - an ambiguous slug returns `400 invalidSeries` naming the alternatives"
    " rather than guessing which country you meant.",
    "Restrict the response to one measure within this dataset. Case-insensitive. "
    "Carried here: `contract_obligations`, `contract_new_awards`, "
    "`defense_contract_obligations`, `grant_obligations`, `grant_new_awards`. Omit it"
    " to receive every measure. A slug is unique within a publisher rather than "
    "globally, so where several publishers in this dataset use the same one, pair it "
    "with `market` or `source` - an ambiguous slug returns `400 invalidSeries` naming"
    " the alternatives rather than guessing which country you meant.",
    "Restrict the response to one measure within this dataset. Case-insensitive. "
    "Carried here: `cpi_all_items`, `cpi_annual_rate`, `cpi_core`, "
    "`cpi_core_annual_rate`, `ppi_data_processing_hosting`, "
    "`ppi_hosting_it_infrastructure`, `ppi_computer_manufacturing`, "
    "`ppi_storage_device_manufacturing`, `ppi_semiconductor_manufacturing`, "
    "`ppi_integrated_circuits`, `ppi_electronic_components`, "
    "`ppi_computers_and_equipment` (and 13 more - see the Alt Data catalog). Omit it "
    "to receive every measure. A slug is unique within a publisher rather than "
    "globally, so where several publishers in this dataset use the same one, pair it "
    "with `market` or `source` - an ambiguous slug returns `400 invalidSeries` naming"
    " the alternatives rather than guessing which country you meant.",
    "Restrict the response to one measure within this dataset. Case-insensitive. "
    "Carried here: `customer_seg_assets`, `excess_seg_funds`, `adjusted_net_capital`,"
    " `excess_net_capital`, `part30_secured_funds`, `cleared_swap_collateral`. Omit "
    "it to receive every measure. A slug is unique within a publisher rather than "
    "globally, so where several publishers in this dataset use the same one, pair it "
    "with `market` or `source` - an ambiguous slug returns `400 invalidSeries` naming"
    " the alternatives rather than guessing which country you meant.",
    "Restrict the response to one measure within this dataset. Case-insensitive. "
    "Carried here: `device_510k_clearances`, `device_recalls`. Omit it to receive "
    "every measure. A slug is unique within a publisher rather than globally, so "
    "where several publishers in this dataset use the same one, pair it with `market`"
    " or `source` - an ambiguous slug returns `400 invalidSeries` naming the "
    "alternatives rather than guessing which country you meant.",
    "Restrict the response to one measure within this dataset. Case-insensitive. "
    "Carried here: `domestic_approvals`, `domestic_approvals_total`, "
    "`imported_approvals`, `imported_approvals_total`. Omit it to receive every "
    "measure. A slug is unique within a publisher rather than globally, so where "
    "several publishers in this dataset use the same one, pair it with `market` or "
    "`source` - an ambiguous slug returns `400 invalidSeries` naming the alternatives"
    " rather than guessing which country you meant.",
    "Restrict the response to one measure within this dataset. Case-insensitive. "
    "Carried here: `export_orders_total`, `export_orders_total_twd`, "
    "`export_orders_by_destination`, `export_orders_by_product`, "
    "`chip_equipment_exports`, `server_exports`, `large_transformer_exports`. Omit it"
    " to receive every measure. A slug is unique within a publisher rather than "
    "globally, so where several publishers in this dataset use the same one, pair it "
    "with `market` or `source` - an ambiguous slug returns `400 invalidSeries` naming"
    " the alternatives rather than guessing which country you meant.",
    "Restrict the response to one measure within this dataset. Case-insensitive. "
    "Carried here: `fed_funds_target_upper`, `fed_funds_target_lower`, "
    "`fed_funds_effective`, `boe_bank_rate`, `boc_overnight_target`. Omit it to "
    "receive every measure. A slug is unique within a publisher rather than globally,"
    " so where several publishers in this dataset use the same one, pair it with "
    "`market` or `source` - an ambiguous slug returns `400 invalidSeries` naming the "
    "alternatives rather than guessing which country you meant.",
    "Restrict the response to one measure within this dataset. Case-insensitive. "
    "Carried here: `finance_receivables_net`, `finance_receivables_gross`, "
    "`allowance_for_credit_losses`, `gross_charge_offs`, `recoveries`, "
    "`net_charge_offs`, `provision_for_credit_losses`, `receivables_purchased`, "
    "`leased_assets_net`, `leases_purchased`, `lease_residual_value`, "
    "`past_due_90_plus_accruing` (and 5 more - see the Alt Data catalog). Omit it to "
    "receive every measure. A slug is unique within a publisher rather than globally,"
    " so where several publishers in this dataset use the same one, pair it with "
    "`market` or `source` - an ambiguous slug returns `400 invalidSeries` naming the "
    "alternatives rather than guessing which country you meant.",
    "Restrict the response to one measure within this dataset. Case-insensitive. "
    "Carried here: `form_d_new_offerings`, `form_d_offering_amount`, "
    "`form_d_amount_sold`, `form_d_new_offerings_weekly`, "
    "`form_d_offering_amount_weekly`, `form_d_amount_sold_weekly`, "
    "`reg_a_new_offerings_weekly`, `reg_a_offering_amount_weekly`, "
    "`reg_cf_new_offerings_weekly`, `reg_cf_target_amount_weekly`, "
    "`reg_cf_maximum_amount_weekly`. Omit it to receive every measure. A slug is "
    "unique within a publisher rather than globally, so where several publishers in "
    "this dataset use the same one, pair it with `market` or `source` - an ambiguous "
    "slug returns `400 invalidSeries` naming the alternatives rather than guessing "
    "which country you meant.",
    "Restrict the response to one measure within this dataset. Case-insensitive. "
    "Carried here: `gauge`, `score_si_level`, `raw_si_level`, `score_si_change_20d`, "
    "`raw_si_change_20d`, `score_borrow_special`, `raw_borrow_special`, "
    "`score_put_call`, `raw_put_call`. Omit it to receive every measure. A slug is "
    "unique within a publisher rather than globally, so where several publishers in "
    "this dataset use the same one, pair it with `market` or `source` - an ambiguous "
    "slug returns `400 invalidSeries` naming the alternatives rather than guessing "
    "which country you meant.",
    "Restrict the response to one measure within this dataset. Case-insensitive. "
    "Carried here: `generic_median_change_pct`, `generic_price_increases`, "
    "`generic_price_decreases`, `generic_ndcs_priced`. Omit it to receive every "
    "measure. A slug is unique within a publisher rather than globally, so where "
    "several publishers in this dataset use the same one, pair it with `market` or "
    "`source` - an ambiguous slug returns `400 invalidSeries` naming the alternatives"
    " rather than guessing which country you meant.",
    "Restrict the response to one measure within this dataset. Case-insensitive. "
    "Carried here: `generic_price_index`, `generic_price_change_pct`, "
    "`generic_median_change_pct`, `generic_price_increases`, "
    "`generic_price_decreases`, `generic_ndcs_priced`, `brand_price_change_pct`. Omit"
    " it to receive every measure. A slug is unique within a publisher rather than "
    "globally, so where several publishers in this dataset use the same one, pair it "
    "with `market` or `source` - an ambiguous slug returns `400 invalidSeries` naming"
    " the alternatives rather than guessing which country you meant.",
    "Restrict the response to one measure within this dataset. Case-insensitive. "
    "Carried here: `gpu_on_demand_index`, `gpu_on_demand_low`, "
    "`gpu_on_demand_provider_count`, `gpu_on_demand_list_index`, `gpu_spot_index`, "
    "`gpu_on_demand_matched_index`, `constituent_price`, `constituent_list_price`, "
    "`gpu_on_demand_market_ratio`, `vcpu_on_demand_index`, `vcpu_on_demand_low`, "
    "`vcpu_on_demand_provider_count` (and 28 more - see the Alt Data catalog). Omit "
    "it to receive every measure. A slug is unique within a publisher rather than "
    "globally, so where several publishers in this dataset use the same one, pair it "
    "with `market` or `source` - an ambiguous slug returns `400 invalidSeries` naming"
    " the alternatives rather than guessing which country you meant.",
    "Restrict the response to one measure within this dataset. Case-insensitive. "
    "Carried here: `hdd_week`, `hdd_week_vs_normal`, `hdd_week_vs_last_year`, "
    "`hdd_month`, `hdd_month_vs_normal`, `hdd_month_vs_last_year`, `cdd_week`, "
    "`cdd_week_vs_normal`, `cdd_week_vs_last_year`, `cdd_month`, "
    "`cdd_month_vs_normal`, `cdd_month_vs_last_year`. Omit it to receive every "
    "measure. A slug is unique within a publisher rather than globally, so where "
    "several publishers in this dataset use the same one, pair it with `market` or "
    "`source` - an ambiguous slug returns `400 invalidSeries` naming the alternatives"
    " rather than guessing which country you meant.",
    "Restrict the response to one measure within this dataset. Case-insensitive. "
    "Carried here: `holders_total`, `holders_small`, `shares_small`, "
    "`shares_small_pct`, `holders_over_400_lots`, `shares_over_400_lots_pct`, "
    "`holders_over_1000_lots`, `shares_over_1000_lots_pct`. Omit it to receive every "
    "measure. A slug is unique within a publisher rather than globally, so where "
    "several publishers in this dataset use the same one, pair it with `market` or "
    "`source` - an ambiguous slug returns `400 invalidSeries` naming the alternatives"
    " rather than guessing which country you meant.",
    "Restrict the response to one measure within this dataset. Case-insensitive. "
    "Carried here: `hyperscaler_capital_expenditure`. Omit it to receive every "
    "measure. A slug is unique within a publisher rather than globally, so where "
    "several publishers in this dataset use the same one, pair it with `market` or "
    "`source` - an ambiguous slug returns `400 invalidSeries` naming the alternatives"
    " rather than guessing which country you meant.",
    "Restrict the response to one measure within this dataset. Case-insensitive. "
    "Carried here: `industrial_production_ea`, `industrial_production_eu`, "
    "`industrial_production_de`, `industrial_production_fr`, "
    "`industrial_production_it`, `industrial_production_es`, "
    "`industrial_production_nl`, `industrial_production_se`, "
    "`industrial_production_pl`, `gdp_monthly_index`, `retail_sales_volume`, "
    "`manufacturing_output`. Omit it to receive every measure. A slug is unique "
    "within a publisher rather than globally, so where several publishers in this "
    "dataset use the same one, pair it with `market` or `source` - an ambiguous slug "
    "returns `400 invalidSeries` naming the alternatives rather than guessing which "
    "country you meant.",
    "Restrict the response to one measure within this dataset. Case-insensitive. "
    "Carried here: `inverter_systems`, `inverter_capacity_kw_ac`, `module_systems`, "
    "`module_capacity_kw_dc`, `installer_systems`, `installer_solar_capacity_kw_dc`. "
    "Omit it to receive every measure. A slug is unique within a publisher rather "
    "than globally, so where several publishers in this dataset use the same one, "
    "pair it with `market` or `source` - an ambiguous slug returns `400 "
    "invalidSeries` naming the alternatives rather than guessing which country you "
    "meant.",
    "Restrict the response to one measure within this dataset. Case-insensitive. "
    "Carried here: `late_filing_annual`, `late_filing_quarterly`, "
    "`sec_comment_letter`, `comment_letter_response`, `delisting_exchange_removal`, "
    "`delisting_class_retired`, `delisting_issuer_withdrawal`, "
    "`form8k_auditor_change`, `form8k_non_reliance`, `form8k_listing_notice`, "
    "`form8k_obligation_acceleration`, `form8k_impairment` (and 2 more - see the Alt "
    "Data catalog). Omit it to receive every measure. A slug is unique within a "
    "publisher rather than globally, so where several publishers in this dataset use "
    "the same one, pair it with `market` or `source` - an ambiguous slug returns `400"
    " invalidSeries` naming the alternatives rather than guessing which country you "
    "meant.",
    "Restrict the response to one measure within this dataset. Case-insensitive. "
    "Carried here: `life_first_year_premium`, `life_first_year_premium_ytd`, "
    "`life_individual_regular_premium`, `life_new_policies`, `life_lives_covered`, "
    "`life_sum_assured`, `life_market_share_pct`, `nonlife_gross_direct_premium`, "
    "`nonlife_gross_direct_premium_ytd`, `nonlife_market_share_pct`. Omit it to "
    "receive every measure. A slug is unique within a publisher rather than globally,"
    " so where several publishers in this dataset use the same one, pair it with "
    "`market` or `source` - an ambiguous slug returns `400 invalidSeries` naming the "
    "alternatives rather than guessing which country you meant.",
    "Restrict the response to one measure within this dataset. Case-insensitive. "
    "Carried here: `listing_status`, `days_since_notice`, `deficient_bid_price`, "
    "`deficient_financial_standard`, `deficient_late_filing`, `deficient_other`, "
    "`days_halted`, `days_since_delisting_notice`, `listing_risk_events`, "
    "`noncompliant_deficiencies`, `notice_bid_price`, `notice_financial_standard` "
    "(and 9 more - see the Alt Data catalog). Omit it to receive every measure. A "
    "slug is unique within a publisher rather than globally, so where several "
    "publishers in this dataset use the same one, pair it with `market` or `source` -"
    " an ambiguous slug returns `400 invalidSeries` naming the alternatives rather "
    "than guessing which country you meant.",
    "Restrict the response to one measure within this dataset. Case-insensitive. "
    "Carried here: `loans_guaranteed`, `total_amount`, `purchase_loans`, "
    "`cash_out_loans`, `irrrl_loans`, `market_loans_guaranteed`, "
    "`market_total_amount`. Omit it to receive every measure. A slug is unique within"
    " a publisher rather than globally, so where several publishers in this dataset "
    "use the same one, pair it with `market` or `source` - an ambiguous slug returns "
    "`400 invalidSeries` naming the alternatives rather than guessing which country "
    "you meant.",
    "Restrict the response to one measure within this dataset. Case-insensitive. "
    "Carried here: `ma_beneficiaries`, `total_beneficiaries`, `ma_penetration_pct`. "
    "Omit it to receive every measure. A slug is unique within a publisher rather "
    "than globally, so where several publishers in this dataset use the same one, "
    "pair it with `market` or `source` - an ambiguous slug returns `400 "
    "invalidSeries` naming the alternatives rather than guessing which country you "
    "meant.",
    "Restrict the response to one measure within this dataset. Case-insensitive. "
    "Carried here: `mainland_visitor_arrivals`, `macau_gateway_arrivals`, "
    "`total_arrivals`, `visitor_arrivals_total`, `visitor_arrivals_china`, "
    "`visitor_arrivals_indonesia`, `visitor_arrivals_india`, "
    "`visitor_arrivals_malaysia`, `visitor_arrivals_australia`. Omit it to receive "
    "every measure. A slug is unique within a publisher rather than globally, so "
    "where several publishers in this dataset use the same one, pair it with `market`"
    " or `source` - an ambiguous slug returns `400 invalidSeries` naming the "
    "alternatives rather than guessing which country you meant.",
    "Restrict the response to one measure within this dataset. Case-insensitive. "
    "Carried here: `medicaid_prescriptions`, `medicaid_units`, "
    "`medicaid_reimbursed_usd`, `medicaid_total_prescriptions`. Omit it to receive "
    "every measure. A slug is unique within a publisher rather than globally, so "
    "where several publishers in this dataset use the same one, pair it with `market`"
    " or `source` - an ambiguous slug returns `400 invalidSeries` naming the "
    "alternatives rather than guessing which country you meant.",
    "Restrict the response to one measure within this dataset. Case-insensitive. "
    "Carried here: `monthly_revenue`, `monthly_revenue_yoy_pct`, "
    "`monthly_revenue_mom_pct`, `cumulative_revenue_ytd`. Omit it to receive every "
    "measure. A slug is unique within a publisher rather than globally, so where "
    "several publishers in this dataset use the same one, pair it with `market` or "
    "`source` - an ambiguous slug returns `400 invalidSeries` naming the alternatives"
    " rather than guessing which country you meant.",
    "Restrict the response to one measure within this dataset. Case-insensitive. "
    "Carried here: `nj_igaming_win`, `nj_online_sports_revenue`, "
    "`pa_online_sports_handle`, `pa_online_sports_revenue`, "
    "`pa_online_sports_promo_credits`, `pa_online_sports_taxable_revenue`, "
    "`pa_retail_sports_handle`, `pa_retail_sports_taxable_revenue`, "
    "`pa_igaming_slots_wagers`, `pa_igaming_slots_revenue`, "
    "`pa_igaming_tables_wagers`, `pa_igaming_tables_revenue` (and 9 more - see the "
    "Alt Data catalog). Omit it to receive every measure. A slug is unique within a "
    "publisher rather than globally, so where several publishers in this dataset use "
    "the same one, pair it with `market` or `source` - an ambiguous slug returns `400"
    " invalidSeries` naming the alternatives rather than guessing which country you "
    "meant.",
    "Restrict the response to one measure within this dataset. Case-insensitive. "
    "Carried here: `nj_slot_win`, `nj_table_game_win`, `nj_casino_win`, "
    "`nj_igaming_win`, `nj_online_sports_revenue`, `nj_retail_sports_revenue`, "
    "`nj_total_gaming_revenue`, `pa_online_sports_handle`, "
    "`pa_online_sports_revenue`, `pa_online_sports_promo_credits`, "
    "`pa_online_sports_taxable_revenue`, `pa_retail_sports_handle` (and 21 more - see"
    " the Alt Data catalog). Omit it to receive every measure. A slug is unique "
    "within a publisher rather than globally, so where several publishers in this "
    "dataset use the same one, pair it with `market` or `source` - an ambiguous slug "
    "returns `400 invalidSeries` naming the alternatives rather than guessing which "
    "country you meant.",
    "Restrict the response to one measure within this dataset. Case-insensitive. "
    "Carried here: `nonfarm_payrolls`, `unemployment_rate`, `participation_rate`, "
    "`average_hourly_earnings`, `job_openings`, `initial_claims_nsa`, "
    "`continued_claims_nsa`, `employment_rate`, `vacancies`, "
    "`weekly_earnings_growth`, `claimant_count`, `employment` (and 10 more - see the "
    "Alt Data catalog). Omit it to receive every measure. A slug is unique within a "
    "publisher rather than globally, so where several publishers in this dataset use "
    "the same one, pair it with `market` or `source` - an ambiguous slug returns `400"
    " invalidSeries` naming the alternatives rather than guessing which country you "
    "meant.",
    "Restrict the response to one measure within this dataset. Case-insensitive. "
    "Carried here: `offering_amount`, `offering_amount_sold`, `offering_investors`. "
    "Omit it to receive every measure. A slug is unique within a publisher rather "
    "than globally, so where several publishers in this dataset use the same one, "
    "pair it with `market` or `source` - an ambiguous slug returns `400 "
    "invalidSeries` naming the alternatives rather than guessing which country you "
    "meant.",
    "Restrict the response to one measure within this dataset. Case-insensitive. "
    "Carried here: `open_interest`, `noncommercial_long`, `noncommercial_short`, "
    "`commercial_long`, `commercial_short`, `producer_merchant_long`, "
    "`producer_merchant_short`, `swap_dealer_long`, `swap_dealer_short`, "
    "`managed_money_long`, `managed_money_short`, `dealer_long` (and 7 more - see the"
    " Alt Data catalog). Omit it to receive every measure. A slug is unique within a "
    "publisher rather than globally, so where several publishers in this dataset use "
    "the same one, pair it with `market` or `source` - an ambiguous slug returns `400"
    " invalidSeries` naming the alternatives rather than guessing which country you "
    "meant.",
    "Restrict the response to one measure within this dataset. Case-insensitive. "
    "Carried here: `orbital_launches`, `orbital_launch_successes`, "
    "`orbital_launch_failures`, `satellites_in_orbit`, `satellites_launched`, "
    "`satellites_reentered`, `scheduled_launches_next_30d`, `launches_trailing_12m`, "
    "`launch_success_rate_12m`, `scheduled_vs_trailing_pace`. Omit it to receive "
    "every measure. A slug is unique within a publisher rather than globally, so "
    "where several publishers in this dataset use the same one, pair it with `market`"
    " or `source` - an ambiguous slug returns `400 invalidSeries` naming the "
    "alternatives rather than guessing which country you meant.",
    "Restrict the response to one measure within this dataset. Case-insensitive. "
    "Carried here: `output_price`, `input_price`, `cached_input_price`, "
    "`context_window`, `list_output_price`, `list_input_price`, "
    "`list_cached_input_price`, `list_context_window`, "
    "`provider_median_output_price`, `provider_median_input_price`, "
    "`provider_lowest_output_price`, `provider_lowest_input_price` (and 1 more - see "
    "the Alt Data catalog). Omit it to receive every measure. A slug is unique within"
    " a publisher rather than globally, so where several publishers in this dataset "
    "use the same one, pair it with `market` or `source` - an ambiguous slug returns "
    "`400 invalidSeries` naming the alternatives rather than guessing which country "
    "you meant.",
    "Restrict the response to one measure within this dataset. Case-insensitive. "
    "Carried here: `passenger_journeys`, `mtr_line_group_journeys`, "
    "`passenger_journeys_total`. Omit it to receive every measure. A slug is unique "
    "within a publisher rather than globally, so where several publishers in this "
    "dataset use the same one, pair it with `market` or `source` - an ambiguous slug "
    "returns `400 invalidSeries` naming the alternatives rather than guessing which "
    "country you meant.",
    "Restrict the response to one measure within this dataset. Case-insensitive. "
    "Carried here: `plant_generation`, `owner_generation`, `unit_gross_load`, "
    "`unit_operating_hours`, `unit_heat_input`, `unit_co2`, `unit_so2`, `unit_nox`, "
    "`operator_gross_load`, `operator_co2`, `operator_gross_capacity_factor`, "
    "`generation` (and 1 more - see the Alt Data catalog). Omit it to receive every "
    "measure. A slug is unique within a publisher rather than globally, so where "
    "several publishers in this dataset use the same one, pair it with `market` or "
    "`source` - an ambiguous slug returns `400 invalidSeries` naming the alternatives"
    " rather than guessing which country you meant.",
    "Restrict the response to one measure within this dataset. Case-insensitive. "
    "Carried here: `provider_median_price_1000kwh`, `provider_lowest_price_1000kwh`, "
    "`provider_median_price_500kwh`, `provider_median_price_2000kwh`, "
    "`provider_median_fixed_12m_price_1000kwh`, `provider_renewable_share_pct`, "
    "`provider_plan_count`. Omit it to receive every measure. A slug is unique within"
    " a publisher rather than globally, so where several publishers in this dataset "
    "use the same one, pair it with `market` or `source` - an ambiguous slug returns "
    "`400 invalidSeries` naming the alternatives rather than guessing which country "
    "you meant.",
    "Restrict the response to one measure within this dataset. Case-insensitive. "
    "Carried here: `repurchase_value`, `repurchase_shares`, "
    "`remaining_authorization`, `monthly_shares_purchased`, `monthly_average_price`, "
    "`monthly_program_shares`, `monthly_remaining_authorization`, "
    "`monthly_remaining_authorization_shares`, `jp_buyback_authorizations`, "
    "`jp_buyback_status_reports`, `jp_buyback_completions`, "
    "`jp_treasury_cancellations` (and 19 more - see the Alt Data catalog). Omit it to"
    " receive every measure. A slug is unique within a publisher rather than "
    "globally, so where several publishers in this dataset use the same one, pair it "
    "with `market` or `source` - an ambiguous slug returns `400 invalidSeries` naming"
    " the alternatives rather than guessing which country you meant.",
    "Restrict the response to one measure within this dataset. Case-insensitive. "
    "Carried here: `residential_revenue_usd_thousand`, `residential_sales_mwh`, "
    "`residential_customers`, `commercial_revenue_usd_thousand`, "
    "`commercial_sales_mwh`, `commercial_customers`, "
    "`industrial_revenue_usd_thousand`, `industrial_sales_mwh`, "
    "`industrial_customers`, `total_revenue_usd_thousand`, `total_sales_mwh`, "
    "`total_customers`. Omit it to receive every measure. A slug is unique within a "
    "publisher rather than globally, so where several publishers in this dataset use "
    "the same one, pair it with `market` or `source` - an ambiguous slug returns `400"
    " invalidSeries` naming the alternatives rather than guessing which country you "
    "meant.",
    "Restrict the response to one measure within this dataset. Case-insensitive. "
    "Carried here: `retail_connections`, `retail_connections_total`, "
    "`retail_connection_share`, `retail_supply`, `retail_supply_total`. Omit it to "
    "receive every measure. A slug is unique within a publisher rather than globally,"
    " so where several publishers in this dataset use the same one, pair it with "
    "`market` or `source` - an ambiguous slug returns `400 invalidSeries` naming the "
    "alternatives rather than guessing which country you meant.",
    "Restrict the response to one measure within this dataset. Case-insensitive. "
    "Carried here: `shelf_open`, `atm_prospectus_on_file`, "
    "`shelf_registration_filed`, `automatic_shelf_filed`, "
    "`resale_registration_filed`, `shelf_declared_effective`, "
    "`shelf_max_offering_amount`, `prospectus_supplement_filed`, "
    "`atm_prospectus_filed`, `atm_prospectus_suspended`, `atm_agreement_8k`, "
    "`atm_program_amount` (and 1 more - see the Alt Data catalog). Omit it to receive"
    " every measure. A slug is unique within a publisher rather than globally, so "
    "where several publishers in this dataset use the same one, pair it with `market`"
    " or `source` - an ambiguous slug returns `400 invalidSeries` naming the "
    "alternatives rather than guessing which country you meant.",
    "Restrict the response to one measure within this dataset. Case-insensitive. "
    "Carried here: `state_systems`, `state_solar_capacity_kw_dc`, "
    "`state_storage_systems`, `state_storage_capacity_kwh`. Omit it to receive every "
    "measure. A slug is unique within a publisher rather than globally, so where "
    "several publishers in this dataset use the same one, pair it with `market` or "
    "`source` - an ambiguous slug returns `400 invalidSeries` naming the alternatives"
    " rather than guessing which country you meant.",
    "Restrict the response to one measure within this dataset. Case-insensitive. "
    "Carried here: `state_total_receipts`, `state_liquor_receipts`, "
    "`state_wine_receipts`, `state_beer_receipts`, `state_reporting_locations`, "
    "`state_same_location_receipts_growth_pct`, `state_same_location_count`. Omit it "
    "to receive every measure. A slug is unique within a publisher rather than "
    "globally, so where several publishers in this dataset use the same one, pair it "
    "with `market` or `source` - an ambiguous slug returns `400 invalidSeries` naming"
    " the alternatives rather than guessing which country you meant.",
    "Restrict the response to one measure within this dataset. Case-insensitive. "
    "Carried here: `tga_closing_balance`, `withheld_taxes`, `withheld_taxes_20d`, "
    "`total_deposits`, `total_withdrawals`. Omit it to receive every measure. A slug "
    "is unique within a publisher rather than globally, so where several publishers "
    "in this dataset use the same one, pair it with `market` or `source` - an "
    "ambiguous slug returns `400 invalidSeries` naming the alternatives rather than "
    "guessing which country you meant.",
    "Restrict the response to one measure within this dataset. Case-insensitive. "
    "Carried here: `token_price_index`, `blended_median_price`, `constituent_count`, "
    "`output_price`, `input_price`, `cached_input_price`, `context_window`, "
    "`provider_median_output_price`, `provider_median_input_price`, "
    "`provider_lowest_output_price`, `provider_lowest_input_price`, "
    "`provider_model_count` (and 9 more - see the Alt Data catalog). Omit it to "
    "receive every measure. A slug is unique within a publisher rather than globally,"
    " so where several publishers in this dataset use the same one, pair it with "
    "`market` or `source` - an ambiguous slug returns `400 invalidSeries` naming the "
    "alternatives rather than guessing which country you meant.",
    "Restrict the response to one measure within this dataset. Case-insensitive. "
    "Carried here: `total_assets`, `total_deposits`, `net_loans_and_leases`, "
    "`net_income`, `return_on_assets`, `return_on_equity`, "
    "`housing_loans_owner_occupied`, `housing_loans_investor`, `credit_card_loans`, "
    "`total_resident_loans`, `household_deposits`, `total_resident_assets` (and 11 "
    "more - see the Alt Data catalog). Omit it to receive every measure. A slug is "
    "unique within a publisher rather than globally, so where several publishers in "
    "this dataset use the same one, pair it with `market` or `source` - an ambiguous "
    "slug returns `400 invalidSeries` naming the alternatives rather than guessing "
    "which country you meant.",
    "Restrict the response to one measure within this dataset. Case-insensitive. "
    "Carried here: `total_private`, `residential`, `new_single_family`, "
    "`new_multifamily`, `nonresidential`, `lodging`, `office`, `office_general`, "
    "`data_center`, `commercial`, `warehouse`, `health_care` (and 13 more - see the "
    "Alt Data catalog). Omit it to receive every measure. A slug is unique within a "
    "publisher rather than globally, so where several publishers in this dataset use "
    "the same one, pair it with `market` or `source` - an ambiguous slug returns `400"
    " invalidSeries` naming the alternatives rather than guessing which country you "
    "meant.",
    "Restrict the response to one measure within this dataset. Case-insensitive. "
    "Carried here: `total_receipts`, `reporting_locations`, `receipts_per_location`, "
    "`same_location_receipts_growth_pct`, `same_location_count`, `taxpayer_entities`,"
    " `liquor_receipts`, `wine_receipts`, `beer_receipts`. Omit it to receive every "
    "measure. A slug is unique within a publisher rather than globally, so where "
    "several publishers in this dataset use the same one, pair it with `market` or "
    "`source` - an ambiguous slug returns `400 invalidSeries` naming the alternatives"
    " rather than guessing which country you meant.",
    "Restrict the response to one measure within this dataset. Case-insensitive. "
    "Carried here: `total_tokens`, `model_tokens`, `author_tokens`. Omit it to "
    "receive every measure. A slug is unique within a publisher rather than globally,"
    " so where several publishers in this dataset use the same one, pair it with "
    "`market` or `source` - an ambiguous slug returns `400 invalidSeries` naming the "
    "alternatives rather than guessing which country you meant.",
    "Restrict the response to one measure within this dataset. Case-insensitive. "
    "Carried here: `trial_overall_status`, `trial_primary_completion_days`, "
    "`trial_enrolment_count`, `trial_phase`, `active_trials`, "
    "`active_trials_phase_3`, `active_trials_late_stage`. Omit it to receive every "
    "measure. A slug is unique within a publisher rather than globally, so where "
    "several publishers in this dataset use the same one, pair it with `market` or "
    "`source` - an ambiguous slug returns `400 invalidSeries` naming the alternatives"
    " rather than guessing which country you meant.",
    "Restrict the response to one measure within this dataset. Case-insensitive. "
    "Carried here: `trips`, `trip_miles`, `trip_hours`, `base_fares`, "
    "`gross_bookings_proxy`, `driver_pay`, `tips`, `average_fare`, "
    "`driver_pay_pct_of_fares`, `dispatched_trips`, `dispatched_shared_trips`, "
    "`dispatched_vehicles` (and 3 more - see the Alt Data catalog). Omit it to "
    "receive every measure. A slug is unique within a publisher rather than globally,"
    " so where several publishers in this dataset use the same one, pair it with "
    "`market` or `source` - an ambiguous slug returns `400 invalidSeries` naming the "
    "alternatives rather than guessing which country you meant.",
    "Restrict the response to one measure within this dataset. Case-insensitive. "
    "Carried here: `unit_power_pct`. Omit it to receive every measure. A slug is "
    "unique within a publisher rather than globally, so where several publishers in "
    "this dataset use the same one, pair it with `market` or `source` - an ambiguous "
    "slug returns `400 invalidSeries` naming the alternatives rather than guessing "
    "which country you meant.",
    "Restrict the response to one measure within this dataset. Case-insensitive. "
    "Carried here: `vehicle_sales_ca_total`, `vehicle_sales_ca_cars`, "
    "`vehicle_sales_ca_trucks`, `vehicle_sales_ca_zev`, `fleet_electric`, "
    "`fleet_plugin_hybrid`, `fleet_hybrid`, `fleet_all_fuels`, `fleet_plugin_all`, "
    "`fleet_electric_annual`, `fleet_plugin_hybrid_annual`, `fleet_hybrid_annual` "
    "(and 43 more - see the Alt Data catalog). Omit it to receive every measure. A "
    "slug is unique within a publisher rather than globally, so where several "
    "publishers in this dataset use the same one, pair it with `market` or `source` -"
    " an ambiguous slug returns `400 invalidSeries` naming the alternatives rather "
    "than guessing which country you meant.",
    "Restrict the response to one measure within this dataset. Case-insensitive. "
    "Carried here: `warn_employees_affected`, `warn_notice_count`. Omit it to receive"
    " every measure. A slug is unique within a publisher rather than globally, so "
    "where several publishers in this dataset use the same one, pair it with `market`"
    " or `source` - an ambiguous slug returns `400 invalidSeries` naming the "
    "alternatives rather than guessing which country you meant.",
    "Restrict the response to one measure within this dataset. Case-insensitive. "
    "Carried here: `warn_state_employees_affected`, `warn_state_notice_count`. Omit "
    "it to receive every measure. A slug is unique within a publisher rather than "
    "globally, so where several publishers in this dataset use the same one, pair it "
    "with `market` or `source` - an ambiguous slug returns `400 invalidSeries` naming"
    " the alternatives rather than guessing which country you meant.",
    "Restrict the response to one publisher. Case-insensitive. Feeding this endpoint:"
    " `acea_registrations`, `au_registrations`, `be_registrations`, `ca_zev_sales`, "
    "`cepik_registrations`, `ch_registrations`, `cso_registrations`, "
    "`cz_registrations`, `dft_registrations`, `dgt_registrations`, "
    "`ee_registrations`, `eea_registrations`, `gr_registrations`, `hk_registrations`,"
    " `inegi_vehicle_sales`, `jada_registrations`, `kba_registrations`, "
    "`lu_registrations`, `lv_registrations`, `mit_registrations`, `my_registrations`,"
    " `nz_registrations`, `rdw_registrations`, `sg_registrations`, "
    "`statistik_austria_registrations`, `traficom_registrations`, `ua_registrations`,"
    " `us_oem_sales`, `us_state_registrations`, `atlas_ev_registrations`, "
    "`vahan_registrations`, `krx_auto_sales`, `bse_auto_sales`, "
    "`us_state_ev_fleet_make`. Most useful as the disambiguator for a series slug "
    "more than one publisher uses. An unrecognized value returns `400 invalidSource` "
    "naming the accepted set.",
    "Restrict the response to one publisher. Case-insensitive. Feeding this endpoint:"
    " `av_safety_reports`, `ortex_robotaxi_safety`. Most useful as the disambiguator "
    "for a series slug more than one publisher uses. An unrecognized value returns "
    "`400 invalidSource` naming the accepted set.",
    "Restrict the response to one publisher. Case-insensitive. Feeding this endpoint:"
    " `bls_labour`, `bls_computing_prices`, `ons_macro`, `statcan_labour`, "
    "`eurostat_macro`. Most useful as the disambiguator for a series slug more than "
    "one publisher uses. An unrecognized value returns `400 invalidSource` naming the"
    " accepted set.",
    "Restrict the response to one publisher. Case-insensitive. Feeding this endpoint:"
    " `bls_labour`, `dol_claims`, `ons_macro`, `statcan_labour`, `eurostat_macro`. "
    "Most useful as the disambiguator for a series slug more than one publisher uses."
    " An unrecognized value returns `400 invalidSource` naming the accepted set.",
    "Restrict the response to one publisher. Case-insensitive. Feeding this endpoint:"
    " `bsee_gom_production`, `sodir_field_production`. Most useful as the "
    "disambiguator for a series slug more than one publisher uses. An unrecognized "
    "value returns `400 invalidSource` naming the accepted set.",
    "Restrict the response to one publisher. Case-insensitive. Feeding this endpoint:"
    " `bts_airport_traffic`, `mlit_japan_air`, `eastern_europe_air_traffic`. Most "
    "useful as the disambiguator for a series slug more than one publisher uses. An "
    "unrecognized value returns `400 invalidSource` naming the accepted set.",
    "Restrict the response to one publisher. Case-insensitive. Feeding this endpoint:"
    " `california_dgstats_state`. Most useful as the disambiguator for a series slug "
    "more than one publisher uses. An unrecognized value returns `400 invalidSource` "
    "naming the accepted set.",
    "Restrict the response to one publisher. Case-insensitive. Feeding this endpoint:"
    " `california_dgstats`. Most useful as the disambiguator for a series slug more "
    "than one publisher uses. An unrecognized value returns `400 invalidSource` "
    "naming the accepted set.",
    "Restrict the response to one publisher. Case-insensitive. Feeding this endpoint:"
    " `captive_finance_filings`. Most useful as the disambiguator for a series slug "
    "more than one publisher uses. An unrecognized value returns `400 invalidSource` "
    "naming the accepted set.",
    "Restrict the response to one publisher. Case-insensitive. Feeding this endpoint:"
    " `census_construction_spending`. Most useful as the disambiguator for a series "
    "slug more than one publisher uses. An unrecognized value returns `400 "
    "invalidSource` naming the accepted set.",
    "Restrict the response to one publisher. Case-insensitive. Feeding this endpoint:"
    " `central_bank_rates`. Most useful as the disambiguator for a series slug more "
    "than one publisher uses. An unrecognized value returns `400 invalidSource` "
    "naming the accepted set.",
    "Restrict the response to one publisher. Case-insensitive. Feeding this endpoint:"
    " `cfpb_complaints`. Most useful as the disambiguator for a series slug more than"
    " one publisher uses. An unrecognized value returns `400 invalidSource` naming "
    "the accepted set.",
    "Restrict the response to one publisher. Case-insensitive. Feeding this endpoint:"
    " `cftc_cot`. Most useful as the disambiguator for a series slug more than one "
    "publisher uses. An unrecognized value returns `400 invalidSource` naming the "
    "accepted set.",
    "Restrict the response to one publisher. Case-insensitive. Feeding this endpoint:"
    " `cftc_fcm_monthly`. Most useful as the disambiguator for a series slug more "
    "than one publisher uses. An unrecognized value returns `400 invalidSource` "
    "naming the accepted set.",
    "Restrict the response to one publisher. Case-insensitive. Feeding this endpoint:"
    " `clinicaltrials_status`. Most useful as the disambiguator for a series slug "
    "more than one publisher uses. An unrecognized value returns `400 invalidSource` "
    "naming the accepted set.",
    "Restrict the response to one publisher. Case-insensitive. Feeding this endpoint:"
    " `cms_medicare_enrollment`. Most useful as the disambiguator for a series slug "
    "more than one publisher uses. An unrecognized value returns `400 invalidSource` "
    "naming the accepted set.",
    "Restrict the response to one publisher. Case-insensitive. Feeding this endpoint:"
    " `cms_nadac_index`. Most useful as the disambiguator for a series slug more than"
    " one publisher uses. An unrecognized value returns `400 invalidSource` naming "
    "the accepted set.",
    "Restrict the response to one publisher. Case-insensitive. Feeding this endpoint:"
    " `cms_nadac`. Most useful as the disambiguator for a series slug more than one "
    "publisher uses. An unrecognized value returns `400 invalidSource` naming the "
    "accepted set.",
    "Restrict the response to one publisher. Case-insensitive. Feeding this endpoint:"
    " `cochilco_copper`, `msha_mines`, `anm_cfem_royalties`. Most useful as the "
    "disambiguator for a series slug more than one publisher uses. An unrecognized "
    "value returns `400 invalidSource` naming the accepted set.",
    "Restrict the response to one publisher. Case-insensitive. Feeding this endpoint:"
    " `cvm_ipe_filings`. Most useful as the disambiguator for a series slug more than"
    " one publisher uses. An unrecognized value returns `400 invalidSource` naming "
    "the accepted set.",
    "Restrict the response to one publisher. Case-insensitive. Feeding this endpoint:"
    " `dod_contract_announcements`, `dsca_arms_sales`, `ortex_defense_award_flow`. "
    "Most useful as the disambiguator for a series slug more than one publisher uses."
    " An unrecognized value returns `400 invalidSource` naming the accepted set.",
    "Restrict the response to one publisher. Case-insensitive. Feeding this endpoint:"
    " `edgar_abs_trustee`. Most useful as the disambiguator for a series slug more "
    "than one publisher uses. An unrecognized value returns `400 invalidSource` "
    "naming the accepted set.",
    "Restrict the response to one publisher. Case-insensitive. Feeding this endpoint:"
    " `edgar_dilution_filings`. Most useful as the disambiguator for a series slug "
    "more than one publisher uses. An unrecognized value returns `400 invalidSource` "
    "naming the accepted set.",
    "Restrict the response to one publisher. Case-insensitive. Feeding this endpoint:"
    " `edgar_filing_events`. Most useful as the disambiguator for a series slug more "
    "than one publisher uses. An unrecognized value returns `400 invalidSource` "
    "naming the accepted set.",
    "Restrict the response to one publisher. Case-insensitive. Feeding this endpoint:"
    " `edgar_form_d_issuers`. Most useful as the disambiguator for a series slug more"
    " than one publisher uses. An unrecognized value returns `400 invalidSource` "
    "naming the accepted set.",
    "Restrict the response to one publisher. Case-insensitive. Feeding this endpoint:"
    " `edgar_form_d`. Most useful as the disambiguator for a series slug more than "
    "one publisher uses. An unrecognized value returns `400 invalidSource` naming the"
    " accepted set.",
    "Restrict the response to one publisher. Case-insensitive. Feeding this endpoint:"
    " `eia_861m_state`. Most useful as the disambiguator for a series slug more than "
    "one publisher uses. An unrecognized value returns `400 invalidSource` naming the"
    " accepted set.",
    "Restrict the response to one publisher. Case-insensitive. Feeding this endpoint:"
    " `eia_861m`. Most useful as the disambiguator for a series slug more than one "
    "publisher uses. An unrecognized value returns `400 invalidSource` naming the "
    "accepted set.",
    "Restrict the response to one publisher. Case-insensitive. Feeding this endpoint:"
    " `epoch_ai_compute_by_company`. Most useful as the disambiguator for a series "
    "slug more than one publisher uses. An unrecognized value returns `400 "
    "invalidSource` naming the accepted set.",
    "Restrict the response to one publisher. Case-insensitive. Feeding this endpoint:"
    " `epoch_ai_compute`. Most useful as the disambiguator for a series slug more "
    "than one publisher uses. An unrecognized value returns `400 invalidSource` "
    "naming the accepted set.",
    "Restrict the response to one publisher. Case-insensitive. Feeding this endpoint:"
    " `eurostat_macro`, `ons_macro`. Most useful as the disambiguator for a series "
    "slug more than one publisher uses. An unrecognized value returns `400 "
    "invalidSource` naming the accepted set.",
    "Restrict the response to one publisher. Case-insensitive. Feeding this endpoint:"
    " `fda_regulatory_events`. Most useful as the disambiguator for a series slug "
    "more than one publisher uses. An unrecognized value returns `400 invalidSource` "
    "naming the accepted set.",
    "Restrict the response to one publisher. Case-insensitive. Feeding this endpoint:"
    " `fdic_call_reports`, `apra_adi_monthly`, `osfi_banks_monthly`, "
    "`bank_enforcement_actions`. Most useful as the disambiguator for a series slug "
    "more than one publisher uses. An unrecognized value returns `400 invalidSource` "
    "naming the accepted set.",
    "Restrict the response to one publisher. Case-insensitive. Feeding this endpoint:"
    " `fiscaldata_dts`. Most useful as the disambiguator for a series slug more than "
    "one publisher uses. An unrecognized value returns `400 invalidSource` naming the"
    " accepted set.",
    "Restrict the response to one publisher. Case-insensitive. Feeding this endpoint:"
    " `fmcsa_carriers`. Most useful as the disambiguator for a series slug more than "
    "one publisher uses. An unrecognized value returns `400 invalidSource` naming the"
    " accepted set.",
    "Restrict the response to one publisher. Case-insensitive. Feeding this endpoint:"
    " `form4_insider_clusters`. Most useful as the disambiguator for a series slug "
    "more than one publisher uses. An unrecognized value returns `400 invalidSource` "
    "naming the accepted set.",
    "Restrict the response to one publisher. Case-insensitive. Feeding this endpoint:"
    " `hk_immd_arrivals`, `singstat_arrivals`. Most useful as the disambiguator for a"
    " series slug more than one publisher uses. An unrecognized value returns `400 "
    "invalidSource` naming the accepted set.",
    "Restrict the response to one publisher. Case-insensitive. Feeding this endpoint:"
    " `hk_td_passenger_journeys`. Most useful as the disambiguator for a series slug "
    "more than one publisher uses. An unrecognized value returns `400 invalidSource` "
    "naming the accepted set.",
    "Restrict the response to one publisher. Case-insensitive. Feeding this endpoint:"
    " `imf_portwatch`, `ortex_chokepoint_index`. Most useful as the disambiguator for"
    " a series slug more than one publisher uses. An unrecognized value returns `400 "
    "invalidSource` naming the accepted set.",
    "Restrict the response to one publisher. Case-insensitive. Feeding this endpoint:"
    " `irdai_premiums`. Most useful as the disambiguator for a series slug more than "
    "one publisher uses. An unrecognized value returns `400 invalidSource` naming the"
    " accepted set.",
    "Restrict the response to one publisher. Case-insensitive. Feeding this endpoint:"
    " `llm_token_prices_by_company`. Most useful as the disambiguator for a series "
    "slug more than one publisher uses. An unrecognized value returns `400 "
    "invalidSource` naming the accepted set.",
    "Restrict the response to one publisher. Case-insensitive. Feeding this endpoint:"
    " `medicaid_drug_utilisation`. Most useful as the disambiguator for a series slug"
    " more than one publisher uses. An unrecognized value returns `400 invalidSource`"
    " naming the accepted set.",
    "Restrict the response to one publisher. Case-insensitive. Feeding this endpoint:"
    " `nhtsa_complaints`. Most useful as the disambiguator for a series slug more "
    "than one publisher uses. An unrecognized value returns `400 invalidSource` "
    "naming the accepted set.",
    "Restrict the response to one publisher. Case-insensitive. Feeding this endpoint:"
    " `noaa_degree_days`. Most useful as the disambiguator for a series slug more "
    "than one publisher uses. An unrecognized value returns `400 invalidSource` "
    "naming the accepted set.",
    "Restrict the response to one publisher. Case-insensitive. Feeding this endpoint:"
    " `nppa_game_licences`. Most useful as the disambiguator for a series slug more "
    "than one publisher uses. An unrecognized value returns `400 invalidSource` "
    "naming the accepted set.",
    "Restrict the response to one publisher. Case-insensitive. Feeding this endpoint:"
    " `nrc_reactor_status`. Most useful as the disambiguator for a series slug more "
    "than one publisher uses. An unrecognized value returns `400 invalidSource` "
    "naming the accepted set.",
    "Restrict the response to one publisher. Case-insensitive. Feeding this endpoint:"
    " `nyc_tlc_rideshare`, `ortex_nyc_rideshare_share`. Most useful as the "
    "disambiguator for a series slug more than one publisher uses. An unrecognized "
    "value returns `400 invalidSource` naming the accepted set.",
    "Restrict the response to one publisher. Case-insensitive. Feeding this endpoint:"
    " `nz_emi_retail_share`, `meti_electricity`. Most useful as the disambiguator for"
    " a series slug more than one publisher uses. An unrecognized value returns `400 "
    "invalidSource` naming the accepted set.",
    "Restrict the response to one publisher. Case-insensitive. Feeding this endpoint:"
    " `ons_brazil_generation`, `epa_campd_generation`, `meti_electricity`. Most "
    "useful as the disambiguator for a series slug more than one publisher uses. An "
    "unrecognized value returns `400 invalidSource` naming the accepted set.",
    "Restrict the response to one publisher. Case-insensitive. Feeding this endpoint:"
    " `openfda_devices`. Most useful as the disambiguator for a series slug more than"
    " one publisher uses. An unrecognized value returns `400 invalidSource` naming "
    "the accepted set.",
    "Restrict the response to one publisher. Case-insensitive. Feeding this endpoint:"
    " `openrouter_token_volume_by_company`. Most useful as the disambiguator for a "
    "series slug more than one publisher uses. An unrecognized value returns `400 "
    "invalidSource` naming the accepted set.",
    "Restrict the response to one publisher. Case-insensitive. Feeding this endpoint:"
    " `openrouter_token_volume`. Most useful as the disambiguator for a series slug "
    "more than one publisher uses. An unrecognized value returns `400 invalidSource` "
    "naming the accepted set.",
    "Restrict the response to one publisher. Case-insensitive. Feeding this endpoint:"
    " `ortex_gpu_price_index`, `ortex_cpu_price_index`, `ortex_arm_cpu_price_index`, "
    "`ortex_compute_price_index`, `cloud_compute_prices`, `gpu_price_history`, "
    "`gpu_rental_prices`, `memory_spot_prices`, `wsts_semiconductor_billings`. Most "
    "useful as the disambiguator for a series slug more than one publisher uses. An "
    "unrecognized value returns `400 invalidSource` naming the accepted set.",
    "Restrict the response to one publisher. Case-insensitive. Feeding this endpoint:"
    " `ortex_listing_risk`, `exchange_noncompliance`, `nasdaq_trade_halts`. Most "
    "useful as the disambiguator for a series slug more than one publisher uses. An "
    "unrecognized value returns `400 invalidSource` naming the accepted set.",
    "Restrict the response to one publisher. Case-insensitive. Feeding this endpoint:"
    " `ortex_llm_token_price_index`, `llm_token_prices`. Most useful as the "
    "disambiguator for a series slug more than one publisher uses. An unrecognized "
    "value returns `400 invalidSource` naming the accepted set.",
    "Restrict the response to one publisher. Case-insensitive. Feeding this endpoint:"
    " `ortex_positioning_gauge`. Most useful as the disambiguator for a series slug "
    "more than one publisher uses. An unrecognized value returns `400 invalidSource` "
    "naming the accepted set.",
    "Restrict the response to one publisher. Case-insensitive. Feeding this endpoint:"
    " `ortex_texas_chain_alcohol_sales`, `texas_mixed_beverage`. Most useful as the "
    "disambiguator for a series slug more than one publisher uses. An unrecognized "
    "value returns `400 invalidSource` naming the accepted set.",
    "Restrict the response to one publisher. Case-insensitive. Feeding this endpoint:"
    " `sec_buybacks`, `sec_buyback_monthly`, `tdnet_buybacks`, `sec_tender_offers`, "
    "`dart_treasury_shares`. Most useful as the disambiguator for a series slug more "
    "than one publisher uses. An unrecognized value returns `400 invalidSource` "
    "naming the accepted set.",
    "Restrict the response to one publisher. Case-insensitive. Feeding this endpoint:"
    " `space_launches`, `space_launch_schedule`, `ortex_launch_cadence`. Most useful "
    "as the disambiguator for a series slug more than one publisher uses. An "
    "unrecognized value returns `400 invalidSource` naming the accepted set.",
    "Restrict the response to one publisher. Case-insensitive. Feeding this endpoint:"
    " `statcan_vehicle_sales`, `us_state_fuel_registrations`, "
    "`fhwa_mv1_registrations`, `eu_registration_totals`, `us_state_ev_fleet`, "
    "`afdc_state_fuel_fleet`. Most useful as the disambiguator for a series slug more"
    " than one publisher uses. An unrecognized value returns `400 invalidSource` "
    "naming the accepted set.",
    "Restrict the response to one publisher. Case-insensitive. Feeding this endpoint:"
    " `taiwan_export_orders`, `comext_equipment_exports`. Most useful as the "
    "disambiguator for a series slug more than one publisher uses. An unrecognized "
    "value returns `400 invalidSource` naming the accepted set.",
    "Restrict the response to one publisher. Case-insensitive. Feeding this endpoint:"
    " `taiwan_monthly_revenue`. Most useful as the disambiguator for a series slug "
    "more than one publisher uses. An unrecognized value returns `400 invalidSource` "
    "naming the accepted set.",
    "Restrict the response to one publisher. Case-insensitive. Feeding this endpoint:"
    " `tdcc_holders`. Most useful as the disambiguator for a series slug more than "
    "one publisher uses. An unrecognized value returns `400 invalidSource` naming the"
    " accepted set.",
    "Restrict the response to one publisher. Case-insensitive. Feeding this endpoint:"
    " `texas_mixed_beverage_state`. Most useful as the disambiguator for a series "
    "slug more than one publisher uses. An unrecognized value returns `400 "
    "invalidSource` naming the accepted set.",
    "Restrict the response to one publisher. Case-insensitive. Feeding this endpoint:"
    " `texas_power_to_choose_area`, `ortex_texas_retail_power_index`. Most useful as "
    "the disambiguator for a series slug more than one publisher uses. An "
    "unrecognized value returns `400 invalidSource` naming the accepted set.",
    "Restrict the response to one publisher. Case-insensitive. Feeding this endpoint:"
    " `texas_power_to_choose`. Most useful as the disambiguator for a series slug "
    "more than one publisher uses. An unrecognized value returns `400 invalidSource` "
    "naming the accepted set.",
    "Restrict the response to one publisher. Case-insensitive. Feeding this endpoint:"
    " `trai_subscriptions`, `cnmc_telecom`. Most useful as the disambiguator for a "
    "series slug more than one publisher uses. An unrecognized value returns `400 "
    "invalidSource` naming the accepted set.",
    "Restrict the response to one publisher. Case-insensitive. Feeding this endpoint:"
    " `twse_broker_trial_balances`. Most useful as the disambiguator for a series "
    "slug more than one publisher uses. An unrecognized value returns `400 "
    "invalidSource` naming the accepted set.",
    "Restrict the response to one publisher. Case-insensitive. Feeding this endpoint:"
    " `uk_caa_aviation`, `aena_traffic`, `dgac_air_traffic`, `dhmi_airport_traffic`, "
    "`eurostat_air_passengers`, `eurostat_air_movements`, `nsi_airport_movements`, "
    "`bts_air_traffic`, `bts_db1b`, `statcan_air_traffic`, `afac_mexico_air`, "
    "`anac_brazil_air`, `dgca_india_air`, `bitre_australia_air`, `taiwan_caa_air`, "
    "`peru_mtc_air`, `korea_airportal_air`. Most useful as the disambiguator for a "
    "series slug more than one publisher uses. An unrecognized value returns `400 "
    "invalidSource` naming the accepted set.",
    "Restrict the response to one publisher. Case-insensitive. Feeding this endpoint:"
    " `us_state_gaming_market`, `macau_dicj_ggr`. Most useful as the disambiguator "
    "for a series slug more than one publisher uses. An unrecognized value returns "
    "`400 invalidSource` naming the accepted set.",
    "Restrict the response to one publisher. Case-insensitive. Feeding this endpoint:"
    " `us_state_gaming`. Most useful as the disambiguator for a series slug more than"
    " one publisher uses. An unrecognized value returns `400 invalidSource` naming "
    "the accepted set.",
    "Restrict the response to one publisher. Case-insensitive. Feeding this endpoint:"
    " `usaspending_awards`. Most useful as the disambiguator for a series slug more "
    "than one publisher uses. An unrecognized value returns `400 invalidSource` "
    "naming the accepted set.",
    "Restrict the response to one publisher. Case-insensitive. Feeding this endpoint:"
    " `usda_hpai_detections`. Most useful as the disambiguator for a series slug more"
    " than one publisher uses. An unrecognized value returns `400 invalidSource` "
    "naming the accepted set.",
    "Restrict the response to one publisher. Case-insensitive. Feeding this endpoint:"
    " `va_lender_volume`. Most useful as the disambiguator for a series slug more "
    "than one publisher uses. An unrecognized value returns `400 invalidSource` "
    "naming the accepted set.",
    "Restrict the response to one publisher. Case-insensitive. Feeding this endpoint:"
    " `warn_notices_state`. Most useful as the disambiguator for a series slug more "
    "than one publisher uses. An unrecognized value returns `400 invalidSource` "
    "naming the accepted set.",
    "Restrict the response to one publisher. Case-insensitive. Feeding this endpoint:"
    " `warn_notices`. Most useful as the disambiguator for a series slug more than "
    "one publisher uses. An unrecognized value returns `400 invalidSource` naming the"
    " accepted set.",
    "Restrict the response to one publisher. Case-insensitive. Feeding this endpoint:"
    " `xbrl_capex_hyperscalers`. Most useful as the disambiguator for a series slug "
    "more than one publisher uses. An unrecognized value returns `400 invalidSource` "
    "naming the accepted set.",
    "Restrict the response to one publisher. Case-insensitive. Feeding this endpoint:"
    " `xbrl_capex`. Most useful as the disambiguator for a series slug more than one "
    "publisher uses. An unrecognized value returns `400 invalidSource` naming the "
    "accepted set.",
    "Return one row per constituent of one of your own universes, matched case-"
    "insensitively by name. Supply exactly one of 'index' or 'universe' - sending "
    "both, or neither, returns 400 invalidSelection. A name you do not own, or that "
    "does not exist, returns 404 universeNotFound. On a Quant key, a universe holding"
    " more than 250 constituents returns 409 universeSizeExceeded; nothing in it is "
    "changed. Manage your universes at /api/v11/universes/.",
    "Return only bonds denominated in this ISO 4217 currency (case-insensitive).",
    "Return only bonds in this lifecycle state: active, matured, called, defaulted, "
    "inactive. Omit it for every state. Any other value returns 400 invalidSelection.",
    "Return only content at this internal priority level. The value is not published "
    "on the row itself, so check the `request` block of the response to confirm the "
    "filter ORTEX applied.",
    "Return only content carrying this theme (a row's `theme` value, such as "
    "`overall` or `short_interest`). Applies to digests and market commentary. These "
    "are Market Intelligence's own themes, not the business themes of "
    "`reference/themes/catalog/`. Named `content_theme` so it can't be mistaken for "
    "the Alt Data catalog's `theme` filter, which takes business theme names.",
    "Return only content of this type. The set of types grows over time, so this is "
    "an open vocabulary rather than a fixed list - an unrecognized value returns an "
    "empty result rather than an error.",
    "Return only pulses of this sub-type. Applies to `content_type=pulse` rows.",
    "Return only rows whose own timestamp is **after** this instant, for incremental "
    "pulls: `updatedAt` on snapshot endpoints, `publishedAt` on content feeds. ISO "
    "8601; a value with no timezone offset is read as UTC. Feed back the largest such"
    " timestamp you have already stored. On a snapshot endpoint, when `since` is "
    "supplied and `date` is not, the response spans every date rather than the "
    "default day, so a restated figure for an earlier date reaches you. A value that "
    "is not a timestamp returns 400 invalidSince.",
    "Return only the bonds of the company with this ORTEX company id (the ortexCid on"
    " our equity endpoints): bonds it issued itself and bonds issued by subsidiaries "
    "that GLEIF consolidates into it (parentOrtexCid).",
    "Return the single content row with this identifier. Replaces v1's "
    "`/market_intelligence/content/{id}` route - the response is the standard "
    "envelope with one row in `data`, and an unknown identifier is an empty result, "
    "not a 404.",
    "Returns the most recent snapshot on or before this date (format `yyyy-mm-dd`; "
    "defaults to the latest available). On a stock path, a ticker resolves to the "
    "listing that held it on this date, so a renamed or reused ticker names the "
    "company it named then.",
    "Rows per page. Above the key's maximum the API answers 400. When the walk starts"
    " at the first page the client lowers a larger value to that maximum, once it has"
    " read it from whoami; with a ``page`` after the first it sends the value as "
    "given, because lowering it would return different rows. The following pages are "
    "reached through the response, or one at a time with ``page``.",
    "SEC transaction code. P = open-market purchase, S = open-market sale, A = "
    "grant/award, M = option exercise, F = tax withholding, G = gift.",
    "Schedule type. Amendments carry the /A suffix. A 13G-to-13D conversion is "
    "13G>13D; rows show it as 13G→13D, and either spelling is accepted. Case-"
    'insensitive, and a leading "Schedule " is accepted (Schedule 13D matches 13D).',
    "Serve each value from the date it could first have been known, for backtesting "
    "without look-ahead. Historic quarterly values are dated at the period end but "
    "were published later; with true, each one starts at the first report the company"
    " filed for a period covering that date (or 180 days after it where no such "
    "report is on record), and a value superseded before it became known is left out."
    " Values captured on the day they were published keep their date. Default false. "
    "Any other value returns 400 invalidPointInTime.",
    "Set to true to return the complete option chain with no strike window applied (overrides 'num_strikes').",
    "Set to true to return the complete option chain with no strike window applied "
    "(overrides 'num_strikes'). Charged proportionally to the number of strikes "
    "returned.",
    "The 13F report period: a calendar quarter end (YYYY-03-31, YYYY-06-30, "
    "YYYY-09-30 or YYYY-12-31). Defaults to the latest quarter whose 45-day filing "
    "deadline has passed. A quarter still inside its filing window returns the "
    "reports filed so far; a future quarter end returns an empty result.",
    "The ORTEX index identifier used by this endpoint. Return one row per constituent"
    " of this market index, as of the requested date. Pick one from the examples, or "
    "type another ORTEX index identifier; the full list, with each index's name, "
    "country and constituent count, is GET /api/v11/reference/indices/list/. Matching"
    " ignores case, so `us500` and `US500` are the same index. Supply exactly one of "
    "'index' or 'universe' - sending both, or neither, returns 400 invalidSelection. "
    "An unrecognized index identifier returns 404 indexNotFound. Membership is point-"
    "in-time: a date before the index's membership history starts returns an empty "
    "page with emptyReason requestedRangeOutsideAvailableData, never today's "
    "constituents. Examples: ``ASIA``, ``DE40``, ``DK25``, ``EU50``, ``EU600``, "
    "``EUROPE``, ``FI25``, ``FR40``, ``JP225``, ``LATINAMERICA``, ``NORTHAMERICA``, "
    "``SH50``, ``STOXX600``, ``UK100``, ``US100``, ``US1000``, ``US2000``, ``US30``, "
    "``US3000``, ``US500``, ``WORLD``.",
    "The ORTEX index identifier, e.g. `UK100` or `UK250`. Matching ignores case. Only"
    " indices listed by GET "
    "/api/v11/enterprise/reference/indices/membership_coverage/ have a membership "
    "history; any other identifier returns 404 indexNotFound. An index your key is "
    "not entitled to returns 403 addOnRequired.",
    "The ORTEX index identifier, e.g. `UK100` or `UK250`. Matching ignores case. Only"
    " indices listed by GET "
    "/api/v11/enterprise/reference/indices/membership_coverage/ have a membership "
    "history; any other identifier returns 404 indexNotFound. An index your key is "
    "not entitled to returns 403 addOnRequired. Omit it for every index your key is "
    "entitled to; the others are left out rather than refused.",
    "The classification dimension to return: one of asset_class, geography, sector, "
    "size or strategy. Omit it for every group at once (each row names its group). A "
    "value outside the list returns 400 invalidGroup.",
    "The expiry date of the option chain to return. Format: YYYY-MM-DD.",
    "The filer's SEC CIK, as returned by the activist filings feed. Takes precedence over filer_name.",
    "The filer's chamber (case-insensitive exact match). 'Executive' covers "
    "executive-branch officials (OGE 278-T filings); 'Judicial' covers federal judges"
    " and justices.",
    "The filer's political party (case-insensitive exact match). Executive-branch and judicial filers carry no party.",
    "The horizon the forecasts were frozen at: first (the first forecast of the "
    "event), d90, d30, d7 or d1 (calendar days before the expected declaration date)."
    " Defaults to d30, the horizon the headline scorecard quotes. Any other value "
    "returns 400 invalidHorizon.",
    "The insider's SEC CIK, as returned by the insider transactions feed. Takes precedence over insider_name.",
    "The instant to take the snapshot as of, ISO 8601 (a value with no timezone "
    "offset is read as UTC). Each row carries the intraday short interest in effect "
    "at that instant. Defaults to now. A value that is not a timestamp returns 400 "
    "invalidAt.",
    "The option-data field to return, for every expiry and strike.",
    "The page to fetch, counted from 1: a value below 1 raises ``ValueError``, and "
    "``True`` or ``False`` ``TypeError``, before any request is sent. The API's "
    "default is the first page. ``pages()``, ``all()`` and ``iter_rows()`` on the "
    "response continue from the page fetched. Which rows a page holds depends on "
    "``page_size``, so pass the same ``page_size`` with every ``page``: after a first"
    " page the client lowered, that is the lowered value. The TEST trial key always "
    "serves the first page.",
    "The publisher of the requested series. Only needed when a series slug is "
    "published by more than one source, which returns `400 invalidSeries` naming the "
    "alternatives. Every series' source is reported by the Alt Data catalog endpoint.",
    "The reporting period to return: a fiscal year as `YYYY` (e.g. `2023`) or a "
    "fiscal quarter as `YYYYQx` (e.g. `2024Q3`, x = 1-4; the `Q` may be lower case). "
    "A period beyond the company's latest reported one returns analyst estimates "
    "instead of actuals - see `estimatedValues` in the response.\n"
    "**Or ask for the latest reported figures** instead of naming a period, with "
    "either of two case-insensitive selectors:\n"
    "- `LASTY` - the most recent fiscal **year** with reported figures.\n"
    "- `LASTQ` - the most recent fiscal **quarter** with reported figures.\n"
    "Both resolve to actuals, never estimates (`estimatedValues: false`). The period "
    "they resolved to is reported back in `resolved.period`, while `request.period` "
    "echoes the selector you sent - so a stored request stays reproducible while you "
    "can still see which period answered it. A company with no reported figures at "
    "all returns an empty `200` with `meta.emptyReason`, not an error.",
    "The series to return. List every available slug with the Alt Data catalog "
    "endpoint. Passing an unknown slug returns `400 invalidSeries`.",
    "The single date to return data for (defaults to the latest available). Format: YYYY-MM-DD.",
    "The ticker on that venue, or the value in that scheme. An ISIN, sid, cid or "
    "share-class FIGI answers for the main listing only; reference/listings lists the"
    " others. See Identifying an instrument.",
    "Transaction type as disclosed (case-insensitive exact match).",
    "Universe name (unique per user, case-insensitive, no spaces).",
    "Universe name - unique per user (case-insensitive), no spaces, max 60 characters.",
    "Where to find the instrument: a venue (exchange symbol, MIC or ISO-2 country) or"
    " an identifier scheme (`tid`, `sid`, `cid`, `isin`, `figi`). See Identifying an "
    "instrument.",
    "Whether prices are adjusted for dividends before the volatility is measured, "
    "giving total-return volatility. Defaults to false, which is what every "
    "volatility vendor quotes and the basis that lines up with implied volatility, "
    "because options are struck on price rather than total return. Affects only "
    "windows containing an ex-dividend date.",
    "Whether prices are adjusted for share splits before the volatility is measured. "
    "Defaults to true, and should normally stay there: on an unadjusted series a 1:10"
    " split is a -90% one-day return, which inside a 5-day window prints a volatility"
    " in the hundreds of percent for a week. Pass false only if you specifically want"
    " volatility as the prices actually traded.",
    "Whether share counts - and, on the closing-prices endpoints, prices and volumes "
    "- are adjusted to today's terms (default) or returned as-was on the data date. "
    "Pass false for unadjusted (as-was) values.",
    "Whether volume is the total traded across every listing of the security (true) "
    "or on the requested listing only (false, the default). Prices always come from "
    "the requested listing.",
    "Which date from_date and to_date filter on: effective (default), the first "
    "trading day the change applies, or announced, the day it was announced. A change"
    " with no known announcement date falls outside every announced window. Any other"
    " value returns 400 invalidSelection.",
    "Which instruments to return: a region name or a two-character ISO-2 country "
    'code. Defaults to "US". Unlike the other enterprise endpoints, "ALL" is not '
    "available here: it returns 400 invalidRegion, as does an unrecognized value.",
    "Which instruments to return: a region name, a two-character ISO-2 country code, "
    'or "ALL" for the whole covered universe. Defaults to "US". An unrecognized value'
    " returns 400 invalidRegion.",
    "Which peer set to return. business: the companies' closest listed business "
    "peers, the competitors named in their own annual reports and comparable "
    "businesses, ranked by how close the businesses are. price_correlation: companies"
    " in the same industry group, ranked by how closely their share prices have moved"
    " with the stock (named gics until 2026-11-10, which is still accepted). market: "
    "peers correlated within theme and size universes derived from the company's "
    "reported business segments; it is not offered in every environment. Omitted, "
    "business is served where the stock has business peers and price_correlation "
    "otherwise; resolved.source and each row's peerSource say which. A set asked for "
    "by name is served as asked and never swapped. Any other value, or market where "
    "it is not enabled, returns 400 invalidSource.",
    "Which periods to return. 'annual' is the company's own fiscal years (FY26, FY27,"
    " ...), 'quarterly' its fiscal quarters, and 'calendar_year' the vendor's "
    "calendarised years so companies with different year ends compare like for like. "
    "Omit for all three; every row says which it is.",
    "Which revision of each forecast to return. latest (the default): the current "
    "one, corrections included. first: each forecast as ORTEX first published it, "
    "before any correction. A live forecast is frozen at the European open of its "
    "date (08:00 London); a later change is a correction, served with revision 1 or "
    "more and its correctedAt. For a point-in-time backtest use first and keep rows "
    "whose calculatedAt is before the open. Any other value is rejected with 400 "
    "invalidVintage.",
    "With point_in_time=true, a minimum number of days between the date a historic "
    "value is about and the date it is served from, on top of its filing date. A "
    "whole number from 0 to 365; default 0. Values captured on the day they were "
    "published are not lagged. Returns 400 invalidMinLagDays when out of range, or "
    "when point_in_time is not true.",
    "true returns every stated position on or before date rather than only the latest one per insider. Default false.",
)

OPERATIONS: tuple[OperationRecord, ...] = (
    (
        "bulk_activist_filer_history_retrieve",
        "GET",
        "/api/v11/bulk/activist/filer_history/",
        "retail",
        "Activist Filer History.",
        "The full 13D/G filing history of one reporting person, newest first, across "
        "every company they have filed on.\n"
        "\n"
        "Address the filer by their SEC CIK (exact - as returned by the activist filings "
        "feed) or by name, in which case the most active filer whose name contains the "
        "query is selected.",
        (
            ("filer_cik", "query", False, "str", "string", False, None, None, 265),
            ("filer_name", "query", False, "str", "string", False, None, None, 13),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("trader", "quant", "developer"),
        (),
        True,
        True,
        ("bulk", "activist"),
        "filer_history",
    ),
    (
        "bulk_activist_filings_retrieve",
        "GET",
        "/api/v11/bulk/activist/filings/",
        "retail",
        "Activist Filings.",
        "Live SEC Schedule 13D and 13G ownership filings - activist stakes, 5% owners, "
        "amendments and exits - read directly from EDGAR by ORTEX, typically within "
        "minutes of the filing hitting the SEC.\n"
        "\n"
        "Each row carries the subject company, the reporting filer with an ORTEX-hosted "
        "image URL, the percent of class held and its change versus the filer's prior "
        "filing, and a link to the filing on sec.gov.",
        (
            ("from_date", "query", False, "DateLike", "date", False, None, None, 23),
            ("to_date", "query", False, "DateLike", "date", False, None, None, 34),
            ("filing_type", "query", False, "str", "string", False, None, None, 255),
            ("filer_name", "query", False, "str", "string", False, None, None, 12),
            ("filer_kind", "query", False, "str", "string", False, None, None, 0),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("trader", "quant", "developer"),
        (),
        True,
        True,
        ("bulk", "activist"),
        "filings",
    ),
    (
        "bulk_availability_retrieve",
        "GET",
        "/api/v11/bulk/short/availability/",
        "retail",
        "Availability.",
        "Unlock a detailed view of short availability. This endpoint provides rich and "
        "actionable insights into how many shares are still available to borrow for short"
        " selling (shares already on loan are excluded), helping assess market liquidity "
        "and borrowing pressure.\n"
        "\n"
        "This API returns data for multiple stocks - every constituent of a market index,"
        " or of one of your own universes - for the specified date.",
        (
            ("index", "query", False, "str", "string", False, None, None, 260),
            ("universe", "query", False, "str", "string", False, None, None, 242),
            ("date", "query", False, "DateLike", "date", False, None, None, 276),
            ("split_adjusted", "query", False, "bool", "boolean", False, None, True, 284),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("quant", "developer"),
        (),
        True,
        True,
        ("bulk", "short"),
        "availability",
    ),
    (
        "bulk_average_volume_retrieve",
        "GET",
        "/api/v11/bulk/volume/average/",
        "retail",
        "Average Volume.",
        "Average traded volume for a whole stock set on a single date: for every "
        "constituent of the requested index or universe, the volume traded on that date "
        "and the trailing average daily volume over two short windows.\n"
        "\n"
        "This API returns data for multiple stocks - every constituent of a market index,"
        " or of one of your own universes - for the specified date.\n"
        "\n"
        "The windows count trading sessions, not calendar days. A 5-day average is the "
        "mean of the last five sessions the instrument actually traded, so a week "
        "containing a market holiday still averages five real sessions rather than four "
        "sessions and a gap. This is the convention volume vendors quote average daily "
        "volume on, and it is what makes the figure comparable across markets whose "
        "holiday calendars differ.\n"
        "\n"
        "A weekend, a market holiday, or a date ahead of the latest fill resolves back to"
        " the most recent date that carries data, so a request never returns an empty "
        "response merely because the market was shut.",
        (
            ("index", "query", False, "str", "string", False, None, None, 260),
            ("universe", "query", False, "str", "string", False, None, None, 242),
            ("date", "query", False, "DateLike", "date", False, None, None, 276),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("quant", "developer"),
        (),
        True,
        True,
        ("bulk", "volume"),
        "average",
    ),
    (
        "bulk_closing_prices_retrieve",
        "GET",
        "/api/v11/bulk/reference/closing_prices/",
        "retail",
        "Closing Prices.",
        "Open, high, low, close and volume for a group of stocks on a single date.\n"
        "\n"
        "This API returns data for multiple stocks - every constituent of a market index,"
        " or of one of your own universes - for the specified date.\n"
        "\n"
        "Each stock reports its last trading day on or before the requested date (today "
        "when date is omitted), looking back up to a week, and the row's date says which "
        "day that was: a stock that did not trade on the date (a local holiday, a halt) "
        "is still present, and visibly so. Prices and volume are restated into today's "
        "terms, as on the other bulk endpoints, and volume is each listing's own.",
        (
            ("index", "query", False, "str", "string", False, None, None, 260),
            ("universe", "query", False, "str", "string", False, None, None, 242),
            ("date", "query", False, "DateLike", "date", False, None, None, 276),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("quant", "developer"),
        (),
        True,
        True,
        ("bulk", "reference"),
        "closing_prices",
    ),
    (
        "bulk_constituents_retrieve",
        "GET",
        "/api/v11/bulk/reference/constituents/",
        "retail",
        "Constituents.",
        "The listings in a stock set on a single date: every constituent of a market "
        "index, or of one of your own universes.\n"
        "\n"
        "This API returns data for multiple stocks - every constituent of a market index,"
        " or of one of your own universes - for the specified date.\n"
        "\n"
        "Use it to read back what a bulk request covers before you make it, or to keep "
        "your own copy of an index's membership. The indices you can name are listed at "
        "/api/v11/reference/indices/list/.",
        (
            ("index", "query", False, "str", "string", False, None, None, 260),
            ("universe", "query", False, "str", "string", False, None, None, 242),
            ("date", "query", False, "DateLike", "date", False, None, None, 276),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("quant", "developer"),
        (),
        True,
        True,
        ("bulk", "reference"),
        "constituents",
    ),
    (
        "bulk_ctb_retrieve",
        "GET",
        "/api/v11/bulk/short/ctb/",
        "retail",
        "Cost To Borrow.",
        "Unlock a detailed view of the cost to borrow securities. This endpoint provides "
        "rich and actionable insights into the security lending fees associated with "
        "short selling and offers you a clear perspective on market behavior.\n"
        "\n"
        "This API returns data for multiple stocks - every constituent of a market index,"
        " or of one of your own universes - for the specified date.\n"
        "\n"
        "Either rate (``costToBorrowAll``, ``costToBorrowNew``) can be ``null`` on a date"
        " the other is available for.",
        (
            ("index", "query", False, "str", "string", False, None, None, 260),
            ("universe", "query", False, "str", "string", False, None, None, 242),
            ("date", "query", False, "DateLike", "date", False, None, None, 276),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("quant", "developer"),
        (),
        True,
        True,
        ("bulk", "short"),
        "ctb",
    ),
    (
        "bulk_dtc_retrieve",
        "GET",
        "/api/v11/bulk/short/dtc/",
        "retail",
        "Days to Cover.",
        "Access a key metric used to evaluate short interest pressure on a security. Days"
        " to Cover (DTC) provides an estimate of how many trading days it would take, "
        "based on average daily volume, for all short positions to be covered (i.e., "
        "bought back).\n"
        "\n"
        "This API returns data for multiple stocks - every constituent of a market index,"
        " or of one of your own universes - for the specified date.",
        (
            ("index", "query", False, "str", "string", False, None, None, 260),
            ("universe", "query", False, "str", "string", False, None, None, 242),
            ("date", "query", False, "DateLike", "date", False, None, None, 276),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("quant", "developer"),
        (),
        True,
        True,
        ("bulk", "short"),
        "dtc",
    ),
    (
        "bulk_esma_positions_retrieve",
        "GET",
        "/api/v11/bulk/short/esma_positions/",
        "retail",
        "ESMA Positions.",
        "This API returns data for multiple stocks - every constituent of a market index,"
        " or of one of your own universes - for the specified date.\n"
        "\n"
        "Every publicly disclosed short position open on the date in the selected "
        "listings, one row per holder per listing.\n"
        "\n"
        "Under the European short-selling regime, a holder whose net short position in a "
        "company reaches 0.5% of its issued share capital must disclose it publicly, and "
        "disclose again at every 0.1% step until it falls back below 0.5%. These are "
        "those public disclosures, one row per holder per position - disclosed figures, "
        "not a model, and not the ORTEX short-interest estimate.\n"
        "\n"
        "Positions below the 0.5% threshold are never disclosed, so the sum of these "
        "positions is a floor on the short interest in a stock, not the total.\n"
        "\n"
        "Since 13 July 2026 the UK regulator publishes a single aggregated net short "
        "position per issuer instead of per-holder positions; UK listings therefore show "
        'one "All Holders (Aggregate)" position.',
        (
            ("index", "query", False, "str", "string", False, None, None, 260),
            ("universe", "query", False, "str", "string", False, None, None, 242),
            ("date", "query", False, "DateLike", "date", False, None, None, 276),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("quant", "developer"),
        (),
        True,
        True,
        ("bulk", "short"),
        "esma_positions",
    ),
    (
        "bulk_estimates_analyst_actions_retrieve",
        "GET",
        "/api/v11/bulk/estimates/analyst_actions/",
        "retail",
        "Analyst Actions.",
        "Individual analyst actions published by contributing brokers on US-listed "
        "stocks: upgrades, downgrades, initiations of coverage, reiterations and price-"
        "target changes, from the ORTEX analyst archive (history from February 2012).\n"
        "\n"
        "Each row is one action: when it was reported, the broker and analyst, the "
        "action, the rating before and after it (in the broker's own wording and as a buy"
        " / hold / sell bucket), and the price target before and after it with its "
        "currency.",
        (
            ("from_date", "query", False, "DateLike", "date", False, None, None, 25),
            ("to_date", "query", False, "DateLike", "date", False, None, None, 36),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("trader", "quant", "developer"),
        (),
        True,
        True,
        ("bulk", "estimates"),
        "analyst_actions",
    ),
    (
        "bulk_estimates_consensus_retrieve",
        "GET",
        "/api/v11/bulk/estimates/consensus/",
        "retail",
        "Consensus Estimates.",
        "Analyst consensus estimates for a whole stock set on a single date: for every "
        "constituent of the requested index or universe, the consensus EPS, revenue and "
        "EBITDA for each open forecast period as it stood on that date.\n"
        "\n"
        "This API returns data for multiple stocks - every constituent of a market index,"
        " or of one of your own universes - for the specified date.\n"
        "\n"
        "A response holds several rows per date, one per open forecast period - up to "
        "four fiscal years, eight fiscal quarters and four calendar years ahead, and any "
        "period that has ended but is not yet reported. Every row states its period on "
        "both the fiscal and the calendar basis, because the two disagree for most "
        "companies: the quarter ending 31 December 2026 is Apple's fiscal FY27 Q1 and "
        "Microsoft's fiscal FY27 Q2. Use the calendar columns to compare across companies"
        " and the fiscal ones to line up against a company's own reporting; the period "
        "end date is the unambiguous key either way.\n"
        "\n"
        "A weekend, a holiday or a date ahead of the latest snapshot resolves back to the"
        " most recent date that carries data.",
        (
            ("index", "query", False, "str", "string", False, None, None, 260),
            ("universe", "query", False, "str", "string", False, None, None, 242),
            ("date", "query", False, "DateLike", "date", False, None, None, 276),
            (
                "period_type",
                "query",
                False,
                "Literal['annual', 'calendar_year', 'quarterly']",
                "string",
                False,
                (
                    "annual",
                    "calendar_year",
                    "quarterly",
                ),
                None,
                290,
            ),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("quant", "developer"),
        (),
        True,
        True,
        ("bulk", "estimates"),
        "consensus",
    ),
    (
        "bulk_estimates_reported_results_retrieve",
        "GET",
        "/api/v11/bulk/estimates/reported_results/",
        "retail",
        "Reported Results.",
        "Reported results for a whole stock set on a single report date: for every "
        "constituent of the requested index or universe that published results that day, "
        "one row for each fiscal period reported, with its reported EPS, revenue and "
        "EBITDA and the time of publication.\n"
        "\n"
        "This API returns data for multiple stocks - every constituent of a market index,"
        " or of one of your own universes - for the specified date.\n"
        "\n"
        "The figures are on the same basis as the Consensus Estimates endpoint (EPS "
        "normalized, not GAAP, and adjusted for later share splits), so a reported figure"
        " and the consensus for its period can be compared directly to measure an "
        "earnings surprise.",
        (
            ("index", "query", False, "str", "string", False, None, None, 260),
            ("universe", "query", False, "str", "string", False, None, None, 242),
            ("date", "query", False, "DateLike", "date", False, None, None, 276),
            (
                "period_type",
                "query",
                False,
                "Literal['annual', 'calendar_year', 'quarterly']",
                "string",
                False,
                (
                    "annual",
                    "calendar_year",
                    "quarterly",
                ),
                None,
                290,
            ),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("quant", "developer"),
        (),
        True,
        True,
        ("bulk", "estimates"),
        "reported_results",
    ),
    (
        "bulk_etf_implied_demand_retrieve",
        "GET",
        "/api/v11/bulk/etf/implied_demand/",
        "retail",
        "ETF implied demand.",
        "Flow-implied passive demand: the buying or selling of a stock that ETF creations"
        " and redemptions implied on each date. When an ETF creates units it buys its "
        "basket and when it redeems it sells it, so each fund's daily flow (NAV times the"
        " change in units, in USD) times the stock's weight in that fund, summed over "
        "every ETF holding the stock, is the passive demand for it that day, in USD, in "
        "shares, and as a share of average daily volume and of shares outstanding.\n"
        "\n"
        "This endpoint returns one row per constituent of the requested index or universe"
        " that had ETF flows on the date. A date with no stored figures (a weekend, a "
        "holiday, a date ahead of the latest run) resolves back to the most recent date "
        "that has them.\n"
        "\n"
        "This API returns data for multiple stocks - every constituent of a market index,"
        " or of one of your own universes - for the specified date.",
        (
            ("index", "query", False, "str", "string", False, None, None, 260),
            ("universe", "query", False, "str", "string", False, None, None, 242),
            ("date", "query", False, "DateLike", "date", False, None, None, 276),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("quant", "developer"),
        (),
        True,
        True,
        ("bulk", "etf"),
        "implied_demand",
    ),
    (
        "bulk_free_float_retrieve",
        "GET",
        "/api/v11/bulk/reference/free_float/",
        "retail",
        "Free Float.",
        "Shares outstanding and free float for a group of stocks on a single date.\n"
        "\n"
        "This API returns data for multiple stocks - every constituent of a market index,"
        " or of one of your own universes - for the specified date.\n"
        "\n"
        "One row is returned per stock, carrying its identifiers alongside the share "
        "counts in force on the requested date (today's when date is omitted). Counts are"
        " restated into today's capital structure, as on the short-interest bulk "
        "endpoints.",
        (
            ("index", "query", False, "str", "string", False, None, None, 260),
            ("universe", "query", False, "str", "string", False, None, None, 242),
            ("date", "query", False, "DateLike", "date", False, None, None, 276),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("quant", "developer"),
        (),
        True,
        True,
        ("bulk", "reference"),
        "free_float",
    ),
    (
        "bulk_historic_volatility_retrieve",
        "GET",
        "/api/v11/bulk/volatility/historic/",
        "retail",
        "Historic Volatility.",
        "Historic volatility for a group of stocks on a single date.\n"
        "\n"
        "This API returns data for multiple stocks - every constituent of a market index,"
        " or of one of your own universes - for the specified date.\n"
        "\n"
        "One row is returned per stock, carrying its identifiers alongside its six "
        "volatility windows as of the latest stored reading on or before the requested "
        "date (today when date is omitted); the row's date is that reading's date.\n"
        "\n"
        "Track how much a stock has actually been moving, day by day. Historic volatility"
        " - also called realized volatility - is the annualized standard deviation of "
        "daily logarithmic returns over a trailing window of trading days, quoted in "
        "percent.\n"
        "\n"
        "Six windows are returned on every row, from 5 trading days out to 90. The short "
        "windows react within days of a move and are the ones to compare against short-"
        "dated implied volatility; the long windows say whether that reading is unusual "
        "for the stock. Because a 5-day window holds only five returns it is expected to "
        "be spiky - that responsiveness is the point of it, not noise in the data.",
        (
            ("index", "query", False, "str", "string", False, None, None, 260),
            ("universe", "query", False, "str", "string", False, None, None, 242),
            ("date", "query", False, "DateLike", "date", False, None, None, 276),
            ("adjust_for_split", "query", False, "bool", "boolean", False, None, True, 283),
            ("adjust_for_dividend", "query", False, "bool", "boolean", False, None, False, 282),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("quant", "developer"),
        (),
        True,
        True,
        ("bulk", "volatility"),
        "historic",
    ),
    (
        "bulk_implied_volatility_retrieve",
        "GET",
        "/api/v11/bulk/volatility/implied/",
        "retail",
        "Implied Volatility.",
        "Implied volatility and skew for a group of stocks on a single date.\n"
        "\n"
        "This API returns data for multiple stocks - every constituent of a market index,"
        " or of one of your own universes - for the specified date.\n"
        "\n"
        "One row is returned per US-listed stock with listed options, carrying its "
        "identifiers alongside its readings as of the latest processed trading day on or "
        "before the requested date (today when date is omitted); the row's date is that "
        "trading day.\n"
        "\n"
        "Track what the options market expects a stock to do. Implied volatility is the "
        "volatility that, put into an option pricing model, reproduces the market price "
        "of the stock's listed options. It is annualized and quoted in percent, so it "
        "compares directly with historic (realized) volatility.\n"
        "\n"
        "Every row carries at-the-money implied volatility at three constant maturities "
        "(30, 60 and 90 calendar days) and four readings of the 30-day smile: the "
        "25-delta put and call volatilities, their difference (the 25-delta skew), and "
        "the volatility at strikes of 90% and 110% of the stock price.",
        (
            ("index", "query", False, "str", "string", False, None, None, 260),
            ("universe", "query", False, "str", "string", False, None, None, 242),
            ("date", "query", False, "DateLike", "date", False, None, None, 276),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("quant", "developer"),
        ("options",),
        True,
        True,
        ("bulk", "volatility"),
        "implied",
    ),
    (
        "bulk_insiders_form144_retrieve",
        "GET",
        "/api/v11/bulk/insiders/form144/",
        "retail",
        "Form 144 Proposed Sales.",
        "SEC Form 144 notices of proposed sales by insiders and other affiliates, newest "
        "filing first.\n"
        "\n"
        "Each row is one notice: the issuer, the seller and their relationship to it, the"
        " number of shares to be sold with their market value and share of the class "
        "outstanding, the approximate sale date, the broker, the seller's sales in the "
        "past three months and a link to the filing on sec.gov.",
        (
            ("from_date", "query", False, "DateLike", "date", False, None, None, 22),
            ("to_date", "query", False, "DateLike", "date", False, None, None, 33),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("trader", "quant", "developer"),
        (),
        True,
        True,
        ("bulk", "insiders"),
        "form144",
    ),
    (
        "bulk_insiders_global_transactions_retrieve",
        "GET",
        "/api/v11/bulk/insiders/global_transactions/",
        "retail",
        "Global Insider Transactions.",
        "Insider transactions from official registers and exchanges in 35+ markets "
        "outside the United States and Canada, read by ORTEX directly from each venue "
        "(Finansinspektionen, BaFin, the FCA's NSM, the AMF, Open DART, HKEX, NSE, IDX, "
        "the CMF and the rest) and normalized onto one shape.\n"
        "\n"
        "Each row is one notification or execution line as the venue published it. The US"
        " Form 3/4/5 stream is served by the transactions endpoint and Canada's SEDI is "
        "separate; this feed covers everything else.\n"
        "\n"
        "It also carries ORTEX's 2iQ insider history: about two decades of vendor-"
        "compiled insider dealings in these markets and in some no venue feed covers "
        "(Japan, Saudi Arabia, Egypt, Mexico and others, plus Canada before SEDI). That "
        "history ends in September 2026. Its rows carry source_code 2iq_<country>; where "
        "a venue's own filing of the same trade exists, only the venue's row is served.",
        (
            ("country", "query", False, "str", "string", False, None, None, 47),
            ("from_date", "query", False, "DateLike", "date", False, None, None, 21),
            ("to_date", "query", False, "DateLike", "date", False, None, None, 30),
            ("insider_name", "query", False, "str", "string", False, None, None, 41),
            ("transaction_type", "query", False, "str", "string", False, None, None, 49),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("trader", "quant", "developer"),
        (),
        True,
        True,
        ("bulk", "insiders"),
        "global_transactions",
    ),
    (
        "bulk_insiders_holdings_retrieve",
        "GET",
        "/api/v11/bulk/insiders/holdings/",
        "retail",
        "Insider Holdings.",
        "Insider positions - what a director, officer or major holder holds in an issuer "
        "on a date - from the same official venues as the global transactions feed.\n"
        "\n"
        "A position is a level, not a trade. It comes from a venue that publishes the "
        "position itself (Taiwan's month-end register), from a transaction notice that "
        "states the holding after the trade (Singapore, Indonesia, Korea, New Zealand), "
        "or from a roll-forward; the basis field says which. By default each insider's "
        "latest position on or before date is returned.",
        (
            ("country", "query", False, "str", "string", False, None, None, 47),
            ("date", "query", False, "DateLike", "date", False, None, None, 252),
            ("insider_name", "query", False, "str", "string", False, None, None, 41),
            ("history", "query", False, "bool", "boolean", False, None, None, 293),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("trader", "quant", "developer"),
        (),
        True,
        True,
        ("bulk", "insiders"),
        "holdings",
    ),
    (
        "bulk_insiders_insider_history_retrieve",
        "GET",
        "/api/v11/bulk/insiders/insider_history/",
        "retail",
        "Insider History.",
        "The full transaction history of one insider, newest first, across every company "
        "they are an insider of.\n"
        "\n"
        "Address the insider by their SEC CIK (exact - as returned by the insider "
        "transactions feed) or by name, in which case the most active matching insider is"
        " selected. EDGAR names read SURNAME FIRSTNAME (e.g. HUANG JEN HSUN).",
        (
            ("insider_cik", "query", False, "str", "string", False, None, None, 269),
            ("insider_name", "query", False, "str", "string", False, None, None, 42),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("trader", "quant", "developer"),
        (),
        True,
        True,
        ("bulk", "insiders"),
        "insider_history",
    ),
    (
        "bulk_insiders_transactions_retrieve",
        "GET",
        "/api/v11/bulk/insiders/transactions/",
        "retail",
        "Insider Transactions.",
        "US insider transactions read directly from SEC Form 3, 4 and 5 filings by ORTEX,"
        " typically within minutes of the filing hitting EDGAR.\n"
        "\n"
        "Each row is one reported transaction line, carrying the issuer, the insider with"
        " their roles, the SEC transaction code, shares, price and computed USD value, "
        "post-transaction holdings, the 10b5-1 plan flag, and a link to the filing on "
        "sec.gov.",
        (
            ("from_date", "query", False, "DateLike", "date", False, None, None, 22),
            ("to_date", "query", False, "DateLike", "date", False, None, None, 33),
            ("transaction_code", "query", False, "str", "string", False, None, None, 254),
            ("insider_name", "query", False, "str", "string", False, None, None, 41),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("trader", "quant", "developer"),
        (),
        True,
        True,
        ("bulk", "insiders"),
        "transactions",
    ),
    (
        "bulk_market_cap_retrieve",
        "GET",
        "/api/v11/bulk/reference/market_cap/",
        "retail",
        "Market Cap.",
        "Market capitalization for a group of stocks on a single date.\n"
        "\n"
        "This API returns data for multiple stocks - every constituent of a market index,"
        " or of one of your own universes - for the specified date.\n"
        "\n"
        "One row is returned per stock, carrying its identifiers alongside its latest "
        "market cap on or before the requested date (the latest available when date is "
        "omitted), in the local trading currency and in US dollars.\n"
        "\n"
        "Market cap needs no split adjustment. A split multiplies the share count and "
        "divides the price by the same factor, so the value they multiply out to is "
        "unchanged and a figure from before a split is already comparable with a current "
        "one.",
        (
            ("index", "query", False, "str", "string", False, None, None, 260),
            ("universe", "query", False, "str", "string", False, None, None, 242),
            ("date", "query", False, "DateLike", "date", False, None, None, 276),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("quant", "developer"),
        (),
        True,
        True,
        ("bulk", "reference"),
        "market_cap",
    ),
    (
        "bulk_market_intelligence_content_retrieve",
        "GET",
        "/api/v11/bulk/market_intelligence/content/",
        "retail",
        "Content.",
        "ORTEX Market Intelligence content - pulses, weekly digests, trader notes, "
        "earnings previews, convergence reports and market commentary - as one paginated "
        "feed, newest first.\n"
        "\n"
        "Every row carries the same shape whatever its type, so a client learns one "
        "format and filters down to what it wants.",
        (
            ("since", "query", False, "DateTimeLike", "datetime", False, None, None, 249),
            ("id", "query", False, "int", "integer", False, None, None, 251),
            ("content_type", "query", False, "str", "string", False, None, None, 247),
            ("pulse_type", "query", False, "str", "string", False, None, None, 248),
            ("content_theme", "query", False, "str", "string", False, None, None, 246),
            ("severity", "query", False, "str", "string", False, None, None, 245),
            ("topics", "query", False, "str", "string", False, None, None, 9),
            ("q", "query", False, "str", "string", False, None, None, 14),
            ("include", "query", False, "str", "string", False, None, None, 8),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("trader", "quant", "developer"),
        (),
        False,
        False,
        ("bulk", "market_intelligence"),
        "content",
    ),
    (
        "bulk_official_short_interest_retrieve",
        "GET",
        "/api/v11/bulk/short/official_short_interest/",
        "retail",
        "Official Short Interest.",
        "This API returns data for multiple stocks - every constituent of a market index,"
        " or of one of your own universes - for the specified date.\n"
        "\n"
        "The official short-interest figure in force on the date for every constituent, "
        "across every reporting market at once.\n"
        "\n"
        "Official short interest is the short position reported by the exchange or "
        "regulator for a settlement date - FINRA in the United States, and the equivalent"
        " official feeds for Canada, Australia and Hong Kong. It is a disclosed figure, "
        "not a model.\n"
        "\n"
        "It is not the ORTEX short-interest estimate served by the Short Interest "
        "endpoint. The estimate is daily and current; the official figure is published "
        "only on the market's reporting schedule (twice a month in the United States and "
        "Canada) and reaches the public roughly a week or more after the settlement date "
        "it describes. The two routinely differ, and a gap between them is information, "
        "not an error.",
        (
            ("index", "query", False, "str", "string", False, None, None, 260),
            ("universe", "query", False, "str", "string", False, None, None, 242),
            ("date", "query", False, "DateLike", "date", False, None, None, 276),
            ("split_adjusted", "query", False, "bool", "boolean", False, None, True, 284),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("quant", "developer"),
        (),
        True,
        True,
        ("bulk", "short"),
        "official_short_interest",
    ),
    (
        "bulk_pcr_ts_retrieve",
        "GET",
        "/api/v11/bulk/options/pcr_ts/",
        "retail",
        "Put/Call Ratio Timeseries.",
        "Daily put/call ratios for a group of stocks on a single date.\n"
        "\n"
        "This API returns data for multiple stocks - every constituent of a market index,"
        " or of one of your own universes - for the specified date.\n"
        "\n"
        "One row is returned per optionable US-listed stock in the selection, carrying "
        "its identifiers alongside its most recent reading on or before the requested "
        "date (today when date is omitted), looking back at most ten days; the row's date"
        " is that reading's date. Coverage is US-listed options only: a selection with no"
        " US listings is a 400 invalidSelection, and constituents with no listed options "
        "in the lookback do not appear.",
        (
            ("index", "query", False, "str", "string", False, None, None, 260),
            ("universe", "query", False, "str", "string", False, None, None, 242),
            ("date", "query", False, "DateLike", "date", False, None, None, 276),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("quant", "developer"),
        ("options",),
        True,
        True,
        ("bulk", "options"),
        "pcr_ts",
    ),
    (
        "bulk_short_ftd_retrieve",
        "GET",
        "/api/v11/bulk/short/ftd/",
        "retail",
        "Fails to Deliver.",
        "Fails to deliver (FTDs) are shares sold that the seller did not deliver to the "
        "buyer by the settlement date. The SEC publishes them for US-listed securities "
        "twice a month, roughly two weeks after each half-month closes, back to 2004. "
        "Persistent or rising fails can point to settlement stress, hard-to-borrow stock "
        "or aggressive short selling.\n"
        "\n"
        "This API returns data for multiple stocks - every constituent of a market index,"
        " or of one of your own universes - for the specified date.\n"
        "\n"
        "A snapshot reports the latest settlement date that was published on or before "
        "the requested date (today if omitted), and every row's date says which "
        "settlement date that is. Shares and price are split-adjusted to today's terms by"
        " default; pass split_adjusted=false for them as reported.\n"
        "\n"
        "Inside the period the SEC files cover, a trading day with no reported fails is "
        "returned as zero, because the files list every security with reportable fails. "
        "Outside that period nothing is returned. Before 16 September 2008 the SEC "
        "reported only fails of 10,000 shares or more, so a zero before then means below "
        "that threshold.\n"
        "\n"
        "US listings only: an index or universe that mixes US and non-US listings returns"
        " its US listings, and one with no US listings is rejected with a message saying "
        "so.",
        (
            ("index", "query", False, "str", "string", False, None, None, 260),
            ("universe", "query", False, "str", "string", False, None, None, 242),
            ("date", "query", False, "DateLike", "date", False, None, None, 276),
            ("split_adjusted", "query", False, "bool", "boolean", False, None, True, 284),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("quant", "developer"),
        (),
        False,
        False,
        ("bulk", "short"),
        "ftd",
    ),
    (
        "bulk_short_interest_retrieve",
        "GET",
        "/api/v11/bulk/short/short_interest/",
        "retail",
        "Short Interest.",
        "API to retrieve short interest for a group of stocks on a single date.\n"
        "\n"
        "This API returns data for multiple stocks - every constituent of a market index,"
        " or of one of your own universes - for the specified date.\n"
        "\n"
        "One row is returned per stock, carrying its identifiers alongside the short-"
        "interest measures - the raw number of shares estimated to be shorted, the short-"
        "interest percentage of free float, and the USD value of the estimated short "
        "position. The ORTEX Short Score has its own bulk endpoint.",
        (
            ("index", "query", False, "str", "string", False, None, None, 260),
            ("universe", "query", False, "str", "string", False, None, None, 242),
            ("date", "query", False, "DateLike", "date", False, None, None, 276),
            ("split_adjusted", "query", False, "bool", "boolean", False, None, True, 284),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("quant", "developer"),
        (),
        True,
        True,
        ("bulk", "short"),
        "short_interest",
    ),
    (
        "bulk_short_score_retrieve",
        "GET",
        "/api/v11/bulk/short/short_score/",
        "retail",
        "Short Score.",
        "Unlock a detailed view of the short score for securities. This endpoint provides"
        " ORTEX's proprietary composite score (0-100), offering rich and actionable "
        "insights into relative short-selling pressure and a clear perspective on market "
        "dynamics and investor positioning.\n"
        "\n"
        "This API returns data for multiple stocks - every constituent of a market index,"
        " or of one of your own universes - for the specified date.",
        (
            ("index", "query", False, "str", "string", False, None, None, 260),
            ("universe", "query", False, "str", "string", False, None, None, 242),
            ("date", "query", False, "DateLike", "date", False, None, None, 276),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("quant", "developer"),
        (),
        True,
        True,
        ("bulk", "short"),
        "short_score",
    ),
    (
        "bulk_short_threshold_list_retrieve",
        "GET",
        "/api/v11/bulk/short/threshold_list/",
        "retail",
        "Reg SHO Threshold List.",
        "A security goes on a Reg SHO threshold list when fails to deliver in it stay "
        "large (at least 10,000 shares and 0.5% of shares outstanding) for five "
        "consecutive settlement days. US venues publish their lists every trading "
        "evening. A long stay on the list signals persistent settlement stress, and after"
        " 13 consecutive settlement days Reg SHO requires brokers to close out the fails."
        "\n"
        "\n"
        "This API returns data for multiple stocks - every constituent of a market index,"
        " or of one of your own universes - for the specified date.\n"
        "\n"
        "A snapshot reports the latest list dated on or before the requested date (today "
        "if omitted), and every row's date says which list that is.\n"
        "\n"
        "Consecutive days counts the list dates in a row, up to and including this one, "
        "that the listing was on the list, including days before your window. It is zero "
        "when the listing is off the list.\n"
        "\n"
        "US listings only: an index or universe that mixes US and non-US listings returns"
        " its US listings, and one with no US listings is rejected with a message saying "
        "so.",
        (
            ("index", "query", False, "str", "string", False, None, None, 260),
            ("universe", "query", False, "str", "string", False, None, None, 242),
            ("date", "query", False, "DateLike", "date", False, None, None, 276),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("quant", "developer"),
        (),
        False,
        False,
        ("bulk", "short"),
        "threshold_list",
    ),
    (
        "bulk_stock_scores_retrieve",
        "GET",
        "/api/v11/bulk/scores/stock_scores/",
        "retail",
        "Stock Scores.",
        "ORTEX Stock Scores for a group of stocks on a single date.\n"
        "\n"
        "This API returns data for multiple stocks - every constituent of a market index,"
        " or of one of your own universes - for the specified date.\n"
        "\n"
        "One row is returned per stock, carrying its identifiers alongside the five "
        "scores from the computation in effect on the requested date (today's when date "
        "is omitted); the row's date is that computation's date. Scores describe a "
        "company, so two listings of one company carry the same values.\n"
        "\n"
        "ORTEX Stock Scores condense a wide set of fundamental and market indicators into"
        " five scores from 0 to 100, so you can see at a glance how a stock stands on "
        "quality, value, momentum and growth, and overall. Each score is built from "
        "factor percentiles (a stock's rank on each underlying metric against the rest of"
        " the covered universe), weighted within its family and normalized so that 100 is"
        " the best.\n"
        "\n"
        "Scores are computed each weekday, around 14:00 UTC. Each row carries the most "
        "recent computation on or before its date, so values hold steady until the next "
        "computation lands. Because a computation dated D is published during D's US "
        "session, a backtest should treat the scores dated D as usable from about 14:00 "
        "UTC on D, not from D's open.\n"
        "\n"
        "By default the scores use ORTEX's standard weight set. Pass weights to score "
        "with your own: a comma-separated list of metric:weight pairs (for example "
        "quality:50,momentum:65,roa:100); metric names are case-sensitive and lower case."
        " Any component metric you leave out is weighted 0, so a custom weight set scores"
        " only on what you name; a family key (quality, growth, momentum, value) you "
        "leave out keeps its standard weight. At least one component must be weighted "
        "above 0: family keys scale a family and cannot be used alone.",
        (
            ("index", "query", False, "str", "string", False, None, None, 260),
            ("universe", "query", False, "str", "string", False, None, None, 242),
            ("date", "query", False, "DateLike", "date", False, None, None, 276),
            ("weights", "query", False, "str", "string", False, None, None, 10),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("quant", "developer"),
        (),
        True,
        True,
        ("bulk", "scores"),
        "stock_scores",
    ),
    (
        "enterprise_activist_filer_history_retrieve",
        "GET",
        "/api/v11/enterprise/bulk/activist/filer_history/",
        "enterprise",
        "Activist Filer History.",
        "The full 13D/G filing history of one reporting person, newest first, across "
        "every company they have filed on.\n"
        "\n"
        "Address the filer by their SEC CIK (exact - as returned by the activist filings "
        "feed) or by name, in which case the most active filer whose name contains the "
        "query is selected.\n"
        "\n"
        "Built for enterprise consumers: the response is uncharged (no credits). Every "
        "row carries the public ORTEX ids of the subject company's listing, for joining "
        "onto every other ORTEX dataset.",
        (
            ("filer_cik", "query", False, "str", "string", False, None, None, 265),
            ("filer_name", "query", False, "str", "string", False, None, None, 13),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "bulk", "activist"),
        "filer_history",
    ),
    (
        "enterprise_activist_filings_retrieve",
        "GET",
        "/api/v11/enterprise/bulk/activist/filings/",
        "enterprise",
        "Activist filings.",
        "Region-wide SEC Schedule 13D and 13G ownership filings over a filed-date window "
        "- the same rows as the activist filings feed, restricted to the subject "
        "companies listed in the requested region.\n"
        "\n"
        "Built for enterprise consumers: the response is uncharged (no credits), and "
        "every row carries the full instrument-identity block for the subject company's "
        "listing, so it can be joined straight onto your own security master.",
        (
            ("from_date", "query", True, "DateLike", "date", False, None, None, 38),
            ("region", "query", False, "str", "string", False, None, "US", 288),
            ("to_date", "query", False, "DateLike", "date", False, None, None, 27),
            ("filing_type", "query", False, "str", "string", False, None, None, 255),
            ("filer_kind", "query", False, "str", "string", False, None, None, 0),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "bulk", "activist"),
        "filings",
    ),
    (
        "enterprise_average_volume_retrieve",
        "GET",
        "/api/v11/enterprise/bulk/volume/average/",
        "enterprise",
        "Average Volume.",
        "Region-wide average traded volume for a single date. One request returns the "
        "trailing average daily volume for every covered instrument in the requested "
        "region, over two short windows, alongside the volume the instrument traded on "
        "the snapshot date itself.\n"
        "\n"
        "Built for enterprise consumers: a single call replaces a per-ticker fan-out, the"
        " response is uncharged (no credits), and every row carries the full instrument-"
        "identity block so it can be joined straight onto your own security master.\n"
        "\n"
        "The windows count trading sessions, not calendar days. A 5-day average is the "
        "mean of the last five sessions the instrument actually traded, so a week "
        "containing a market holiday still averages five real sessions rather than four "
        "sessions and a gap. This is the convention volume vendors quote average daily "
        "volume on, and it is what makes the figure comparable across markets whose "
        "holiday calendars differ.",
        (
            ("region", "query", False, "str", "string", False, None, "US", 288),
            ("date", "query", False, "DateLike", "date", False, None, None, 276),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "bulk", "volume"),
        "average",
    ),
    (
        "enterprise_bonds_retrieve",
        "GET",
        "/api/v11/enterprise/bulk/bonds/reference/",
        "enterprise",
        "Bonds.",
        "The ORTEX bond master: one row per bond, tied to its issuer and, where ORTEX "
        "covers the issuer's shares, to the same ortexCid our equity endpoints use. Each "
        "row carries the bond's terms, its current credit ratings, Eurosystem collateral "
        "eligibility, and two borrowing indicators ORTEX derives for it: the share of the"
        " issue on loan and whether the bond is special.\n"
        "\n"
        "Terms are resolved from several sources, strongest first: the bond's own "
        "offering document (read by rules and by a model, and stored only where the "
        "quoted text is in the document and the two readings agree), national official "
        "databases, ESMA FIRDS, the issuer's offering announcement, and the security "
        "record. fieldSources names the source of every resolved term, so you can see why"
        " a value is what it is.\n"
        "\n"
        "The borrowing indicators are ORTEX estimates, as of lendingAsOf. A bond on loan "
        "is not the same as a short position: much bond borrowing finances dealer "
        "inventory. isSpecial marks the bonds that are both among the most expensive to "
        "borrow that day and in short supply, the combination research finds informative."
        "\n"
        "\n"
        "Built for enterprise consumers: page through a region once, then pull "
        "incrementally with since, feeding back the largest updatedAt you hold. CSV "
        "downloads return every matching row in one file, so they require ortex_cid or "
        "since; use the bulk files for a full-universe copy. The response is uncharged "
        "(no credits).",
        (
            ("region", "query", False, "str", "string", False, None, "US", 288),
            ("since", "query", False, "DateTimeLike", "datetime", False, None, None, 249),
            ("ortex_cid", "query", False, "int", "integer", False, None, None, 250),
            ("currency", "query", False, "str", "string", False, None, None, 243),
            ("status", "query", False, "str", "string", False, None, None, 244),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "bulk", "bonds"),
        "reference",
    ),
    (
        "enterprise_bulk_altdata_ai_compute_capacity_published_retrieve",
        "GET",
        "/api/v11/enterprise/bulk/altdata/ai_compute_capacity_published/",
        "enterprise",
        "AI compute capacity: GPU clusters, chip sales and data centers: releases.",
        "AI compute capacity: GPU clusters, chip sales and data centers, as a feed: every"
        " reading in the AI Compute Capacity dataset published in a date window, for "
        "every covered company in a region. Each row is one reading of one series for one"
        " entity a company is reported under (named in ``entityRef``), with its ORTEX "
        "company id beside it.\n"
        "\n"
        "Built for enterprise consumers who keep their own copy: uncharged, windowed on "
        "the publication date so an incremental pull is complete, and joinable onto the "
        "rest of ORTEX on ``ortexCid``.",
        (
            ("from_date", "query", True, "DateLike", "date", False, None, None, 38),
            ("region", "query", False, "str", "string", False, None, "US", 288),
            ("market", "query", False, "str", "string", False, None, None, 71),
            ("to_date", "query", False, "DateLike", "date", False, None, None, 27),
            ("series", "query", False, "str", "string", False, None, None, 102),
            ("source", "query", False, "str", "string", False, None, None, 192),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "bulk", "altdata"),
        "ai_compute_capacity_published",
    ),
    (
        "enterprise_bulk_altdata_ai_compute_capacity_retrieve",
        "GET",
        "/api/v11/enterprise/bulk/altdata/ai_compute_capacity/",
        "enterprise",
        "AI compute capacity: GPU clusters, chip sales and data centers: snapshot.",
        "AI compute capacity: GPU clusters, chip sales and data centers, for every "
        "covered company in a region, as it was known on one date. One request replaces a"
        " per-ticker fan-out over the AI Compute Capacity dataset: each row is one "
        "company's latest published reading of one series for one entity it is reported "
        "under (a marque, a trial, a plant - named in ``entityRef``), with its ORTEX "
        "company id beside it. A company reported under several entities has one row per "
        "entity.\n"
        "\n"
        "Built for enterprise consumers: uncharged, and every row joins onto the rest of "
        "ORTEX on ``ortexCid``.",
        (
            ("region", "query", False, "str", "string", False, None, "US", 288),
            ("market", "query", False, "str", "string", False, None, None, 71),
            ("date", "query", False, "DateLike", "date", False, None, None, 276),
            ("series", "query", False, "str", "string", False, None, None, 102),
            ("source", "query", False, "str", "string", False, None, None, 192),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "bulk", "altdata"),
        "ai_compute_capacity",
    ),
    (
        "enterprise_bulk_altdata_air_traffic_published_retrieve",
        "GET",
        "/api/v11/enterprise/bulk/altdata/air_traffic_published/",
        "enterprise",
        "Airline and airport traffic: releases.",
        "Airline and airport traffic, as a feed: every reading in the Air Traffic dataset"
        " published in a date window, for every covered company in a region. Each row is "
        "one reading of one series for one entity a company is reported under (named in "
        "``entityRef``), with its ORTEX company id beside it.\n"
        "\n"
        "Built for enterprise consumers who keep their own copy: uncharged, windowed on "
        "the publication date so an incremental pull is complete, and joinable onto the "
        "rest of ORTEX on ``ortexCid``.",
        (
            ("from_date", "query", True, "DateLike", "date", False, None, None, 38),
            ("region", "query", False, "str", "string", False, None, "US", 288),
            ("market", "query", False, "str", "string", False, None, None, 60),
            ("to_date", "query", False, "DateLike", "date", False, None, None, 27),
            ("series", "query", False, "str", "string", False, None, None, 88),
            ("source", "query", False, "str", "string", False, None, None, 232),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "bulk", "altdata"),
        "air_traffic_published",
    ),
    (
        "enterprise_bulk_altdata_air_traffic_retrieve",
        "GET",
        "/api/v11/enterprise/bulk/altdata/air_traffic/",
        "enterprise",
        "Airline and airport traffic: snapshot.",
        "Airline and airport traffic, for every covered company in a region, as it was "
        "known on one date. One request replaces a per-ticker fan-out over the Air "
        "Traffic dataset: each row is one company's latest published reading of one "
        "series for one entity it is reported under (a marque, a trial, a plant - named "
        "in ``entityRef``), with its ORTEX company id beside it. A company reported under"
        " several entities has one row per entity.\n"
        "\n"
        "Built for enterprise consumers: uncharged, and every row joins onto the rest of "
        "ORTEX on ``ortexCid``.",
        (
            ("region", "query", False, "str", "string", False, None, "US", 288),
            ("market", "query", False, "str", "string", False, None, None, 60),
            ("date", "query", False, "DateLike", "date", False, None, None, 276),
            ("series", "query", False, "str", "string", False, None, None, 88),
            ("source", "query", False, "str", "string", False, None, None, 232),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "bulk", "altdata"),
        "air_traffic",
    ),
    (
        "enterprise_bulk_altdata_alcohol_sales_published_retrieve",
        "GET",
        "/api/v11/enterprise/bulk/altdata/alcohol_sales_published/",
        "enterprise",
        "Restaurant and bar alcohol sales: releases.",
        "Restaurant and bar alcohol sales, as a feed: every reading in the Alcohol Sales "
        "dataset published in a date window, for every covered company in a region. Each "
        "row is one reading of one series for one entity a company is reported under "
        "(named in ``entityRef``), with its ORTEX company id beside it.\n"
        "\n"
        "Built for enterprise consumers who keep their own copy: uncharged, windowed on "
        "the publication date so an incremental pull is complete, and joinable onto the "
        "rest of ORTEX on ``ortexCid``.",
        (
            ("from_date", "query", True, "DateLike", "date", False, None, None, 38),
            ("region", "query", False, "str", "string", False, None, "US", 288),
            ("market", "query", False, "str", "string", False, None, None, 84),
            ("to_date", "query", False, "DateLike", "date", False, None, None, 27),
            ("series", "query", False, "str", "string", False, None, None, 156),
            ("source", "query", False, "str", "string", False, None, None, 220),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "bulk", "altdata"),
        "alcohol_sales_published",
    ),
    (
        "enterprise_bulk_altdata_alcohol_sales_retrieve",
        "GET",
        "/api/v11/enterprise/bulk/altdata/alcohol_sales/",
        "enterprise",
        "Restaurant and bar alcohol sales: snapshot.",
        "Restaurant and bar alcohol sales, for every covered company in a region, as it "
        "was known on one date. One request replaces a per-ticker fan-out over the "
        "Alcohol Sales dataset: each row is one company's latest published reading of one"
        " series for one entity it is reported under (a marque, a trial, a plant - named "
        "in ``entityRef``), with its ORTEX company id beside it. A company reported under"
        " several entities has one row per entity.\n"
        "\n"
        "Built for enterprise consumers: uncharged, and every row joins onto the rest of "
        "ORTEX on ``ortexCid``.",
        (
            ("region", "query", False, "str", "string", False, None, "US", 288),
            ("market", "query", False, "str", "string", False, None, None, 84),
            ("date", "query", False, "DateLike", "date", False, None, None, 276),
            ("series", "query", False, "str", "string", False, None, None, 156),
            ("source", "query", False, "str", "string", False, None, None, 220),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "bulk", "altdata"),
        "alcohol_sales",
    ),
    (
        "enterprise_bulk_altdata_autonomous_vehicles_published_retrieve",
        "GET",
        "/api/v11/enterprise/bulk/altdata/autonomous_vehicles_published/",
        "enterprise",
        "Autonomous-vehicle crash reports and driverless trips by company: releases.",
        "Autonomous-vehicle crash reports and driverless trips by company, as a feed: "
        "every reading in the Autonomous Vehicles dataset published in a date window, for"
        " every covered company in a region. Each row is one reading of one series for "
        "one entity a company is reported under (named in ``entityRef``), with its ORTEX "
        "company id beside it.\n"
        "\n"
        "Built for enterprise consumers who keep their own copy: uncharged, windowed on "
        "the publication date so an incremental pull is complete, and joinable onto the "
        "rest of ORTEX on ``ortexCid``.",
        (
            ("from_date", "query", True, "DateLike", "date", False, None, None, 38),
            ("region", "query", False, "str", "string", False, None, "US", 288),
            ("market", "query", False, "str", "string", False, None, None, 85),
            ("to_date", "query", False, "DateLike", "date", False, None, None, 27),
            ("series", "query", False, "str", "string", False, None, None, 87),
            ("source", "query", False, "str", "string", False, None, None, 165),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "bulk", "altdata"),
        "autonomous_vehicles_published",
    ),
    (
        "enterprise_bulk_altdata_autonomous_vehicles_retrieve",
        "GET",
        "/api/v11/enterprise/bulk/altdata/autonomous_vehicles/",
        "enterprise",
        "Autonomous-vehicle crash reports and driverless trips by company: snapshot.",
        "Autonomous-vehicle crash reports and driverless trips by company, for every "
        "covered company in a region, as it was known on one date. One request replaces a"
        " per-ticker fan-out over the Autonomous Vehicles dataset: each row is one "
        "company's latest published reading of one series for one entity it is reported "
        "under (a marque, a trial, a plant - named in ``entityRef``), with its ORTEX "
        "company id beside it. A company reported under several entities has one row per "
        "entity.\n"
        "\n"
        "Built for enterprise consumers: uncharged, and every row joins onto the rest of "
        "ORTEX on ``ortexCid``.",
        (
            ("region", "query", False, "str", "string", False, None, "US", 288),
            ("market", "query", False, "str", "string", False, None, None, 85),
            ("date", "query", False, "DateLike", "date", False, None, None, 276),
            ("series", "query", False, "str", "string", False, None, None, 87),
            ("source", "query", False, "str", "string", False, None, None, 165),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "bulk", "altdata"),
        "autonomous_vehicles",
    ),
    (
        "enterprise_bulk_altdata_bank_fundamentals_published_retrieve",
        "GET",
        "/api/v11/enterprise/bulk/altdata/bank_fundamentals_published/",
        "enterprise",
        "Bank balance sheets, fundamentals and enforcement actions: releases.",
        "Bank balance sheets, fundamentals and enforcement actions, as a feed: every "
        "reading in the Bank Fundamentals dataset published in a date window, for every "
        "covered company in a region. Each row is one reading of one series for one "
        "entity a company is reported under (named in ``entityRef``), with its ORTEX "
        "company id beside it.\n"
        "\n"
        "Built for enterprise consumers who keep their own copy: uncharged, windowed on "
        "the publication date so an incremental pull is complete, and joinable onto the "
        "rest of ORTEX on ``ortexCid``.",
        (
            ("from_date", "query", True, "DateLike", "date", False, None, None, 38),
            ("region", "query", False, "str", "string", False, None, "US", 288),
            ("market", "query", False, "str", "string", False, None, None, 61),
            ("to_date", "query", False, "DateLike", "date", False, None, None, 27),
            ("series", "query", False, "str", "string", False, None, None, 154),
            ("source", "query", False, "str", "string", False, None, None, 196),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "bulk", "altdata"),
        "bank_fundamentals_published",
    ),
    (
        "enterprise_bulk_altdata_bank_fundamentals_retrieve",
        "GET",
        "/api/v11/enterprise/bulk/altdata/bank_fundamentals/",
        "enterprise",
        "Bank balance sheets, fundamentals and enforcement actions: snapshot.",
        "Bank balance sheets, fundamentals and enforcement actions, for every covered "
        "company in a region, as it was known on one date. One request replaces a per-"
        "ticker fan-out over the Bank Fundamentals dataset: each row is one company's "
        "latest published reading of one series for one entity it is reported under (a "
        "marque, a trial, a plant - named in ``entityRef``), with its ORTEX company id "
        "beside it. A company reported under several entities has one row per entity.\n"
        "\n"
        "Built for enterprise consumers: uncharged, and every row joins onto the rest of "
        "ORTEX on ``ortexCid``.",
        (
            ("region", "query", False, "str", "string", False, None, "US", 288),
            ("market", "query", False, "str", "string", False, None, None, 61),
            ("date", "query", False, "DateLike", "date", False, None, None, 276),
            ("series", "query", False, "str", "string", False, None, None, 154),
            ("source", "query", False, "str", "string", False, None, None, 196),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "bulk", "altdata"),
        "bank_fundamentals",
    ),
    (
        "enterprise_bulk_altdata_capital_expenditure_published_retrieve",
        "GET",
        "/api/v11/enterprise/bulk/altdata/capital_expenditure_published/",
        "enterprise",
        "Capital expenditure of AI build-out companies: releases.",
        "Capital expenditure of AI build-out companies, as a feed: every reading in the "
        "Capital Expenditure dataset published in a date window, for every covered "
        "company in a region. Each row is one reading of one series for one entity a "
        "company is reported under (named in ``entityRef``), with its ORTEX company id "
        "beside it.\n"
        "\n"
        "Built for enterprise consumers who keep their own copy: uncharged, windowed on "
        "the publication date so an incremental pull is complete, and joinable onto the "
        "rest of ORTEX on ``ortexCid``.",
        (
            ("from_date", "query", True, "DateLike", "date", False, None, None, 38),
            ("region", "query", False, "str", "string", False, None, "US", 288),
            ("market", "query", False, "str", "string", False, None, None, 86),
            ("to_date", "query", False, "DateLike", "date", False, None, None, 27),
            ("series", "query", False, "str", "string", False, None, None, 98),
            ("source", "query", False, "str", "string", False, None, None, 241),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "bulk", "altdata"),
        "capital_expenditure_published",
    ),
    (
        "enterprise_bulk_altdata_capital_expenditure_retrieve",
        "GET",
        "/api/v11/enterprise/bulk/altdata/capital_expenditure/",
        "enterprise",
        "Capital expenditure of AI build-out companies: snapshot.",
        "Capital expenditure of AI build-out companies, for every covered company in a "
        "region, as it was known on one date. One request replaces a per-ticker fan-out "
        "over the Capital Expenditure dataset: each row is one company's latest published"
        " reading of one series for one entity it is reported under (a marque, a trial, a"
        " plant - named in ``entityRef``), with its ORTEX company id beside it. A company"
        " reported under several entities has one row per entity.\n"
        "\n"
        "Built for enterprise consumers: uncharged, and every row joins onto the rest of "
        "ORTEX on ``ortexCid``.",
        (
            ("region", "query", False, "str", "string", False, None, "US", 288),
            ("market", "query", False, "str", "string", False, None, None, 86),
            ("date", "query", False, "DateLike", "date", False, None, None, 276),
            ("series", "query", False, "str", "string", False, None, None, 98),
            ("source", "query", False, "str", "string", False, None, None, 241),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "bulk", "altdata"),
        "capital_expenditure",
    ),
    (
        "enterprise_bulk_altdata_captive_finance_published_retrieve",
        "GET",
        "/api/v11/enterprise/bulk/altdata/captive_finance_published/",
        "enterprise",
        "Captive finance loan books: releases.",
        "Captive finance loan books, as a feed: every reading in the Captive Finance "
        "dataset published in a date window, for every covered company in a region. Each "
        "row is one reading of one series for one entity a company is reported under "
        "(named in ``entityRef``), with its ORTEX company id beside it.\n"
        "\n"
        "Built for enterprise consumers who keep their own copy: uncharged, windowed on "
        "the publication date so an incremental pull is complete, and joinable onto the "
        "rest of ORTEX on ``ortexCid``.",
        (
            ("from_date", "query", True, "DateLike", "date", False, None, None, 38),
            ("region", "query", False, "str", "string", False, None, "US", 288),
            ("market", "query", False, "str", "string", False, None, None, 86),
            ("to_date", "query", False, "DateLike", "date", False, None, None, 27),
            ("series", "query", False, "str", "string", False, None, None, 117),
            ("source", "query", False, "str", "string", False, None, None, 172),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "bulk", "altdata"),
        "captive_finance_published",
    ),
    (
        "enterprise_bulk_altdata_captive_finance_retrieve",
        "GET",
        "/api/v11/enterprise/bulk/altdata/captive_finance/",
        "enterprise",
        "Captive finance loan books: snapshot.",
        "Captive finance loan books, for every covered company in a region, as it was "
        "known on one date. One request replaces a per-ticker fan-out over the Captive "
        "Finance dataset: each row is one company's latest published reading of one "
        "series for one entity it is reported under (a marque, a trial, a plant - named "
        "in ``entityRef``), with its ORTEX company id beside it. A company reported under"
        " several entities has one row per entity.\n"
        "\n"
        "Built for enterprise consumers: uncharged, and every row joins onto the rest of "
        "ORTEX on ``ortexCid``.",
        (
            ("region", "query", False, "str", "string", False, None, "US", 288),
            ("market", "query", False, "str", "string", False, None, None, 86),
            ("date", "query", False, "DateLike", "date", False, None, None, 276),
            ("series", "query", False, "str", "string", False, None, None, 117),
            ("source", "query", False, "str", "string", False, None, None, 172),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "bulk", "altdata"),
        "captive_finance",
    ),
    (
        "enterprise_bulk_altdata_clinical_trials_published_retrieve",
        "GET",
        "/api/v11/enterprise/bulk/altdata/clinical_trials_published/",
        "enterprise",
        "Clinical trial progress: releases.",
        "Clinical trial progress, as a feed: every reading in the Clinical Trials dataset"
        " published in a date window, for every covered company in a region. Each row is "
        "one reading of one series for one entity a company is reported under (named in "
        "``entityRef``), with its ORTEX company id beside it.\n"
        "\n"
        "Built for enterprise consumers who keep their own copy: uncharged, windowed on "
        "the publication date so an incremental pull is complete, and joinable onto the "
        "rest of ORTEX on ``ortexCid``.",
        (
            ("from_date", "query", True, "DateLike", "date", False, None, None, 38),
            ("region", "query", False, "str", "string", False, None, "US", 288),
            ("market", "query", False, "str", "string", False, None, None, 71),
            ("to_date", "query", False, "DateLike", "date", False, None, None, 27),
            ("series", "query", False, "str", "string", False, None, None, 158),
            ("source", "query", False, "str", "string", False, None, None, 178),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "bulk", "altdata"),
        "clinical_trials_published",
    ),
    (
        "enterprise_bulk_altdata_clinical_trials_retrieve",
        "GET",
        "/api/v11/enterprise/bulk/altdata/clinical_trials/",
        "enterprise",
        "Clinical trial progress: snapshot.",
        "Clinical trial progress, for every covered company in a region, as it was known "
        "on one date. One request replaces a per-ticker fan-out over the Clinical Trials "
        "dataset: each row is one company's latest published reading of one series for "
        "one entity it is reported under (a marque, a trial, a plant - named in "
        "``entityRef``), with its ORTEX company id beside it. A company reported under "
        "several entities has one row per entity.\n"
        "\n"
        "Built for enterprise consumers: uncharged, and every row joins onto the rest of "
        "ORTEX on ``ortexCid``.",
        (
            ("region", "query", False, "str", "string", False, None, "US", 288),
            ("market", "query", False, "str", "string", False, None, None, 71),
            ("date", "query", False, "DateLike", "date", False, None, None, 276),
            ("series", "query", False, "str", "string", False, None, None, 158),
            ("source", "query", False, "str", "string", False, None, None, 178),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "bulk", "altdata"),
        "clinical_trials",
    ),
    (
        "enterprise_bulk_altdata_consumer_complaints_published_retrieve",
        "GET",
        "/api/v11/enterprise/bulk/altdata/consumer_complaints_published/",
        "enterprise",
        "Consumer financial complaints: releases.",
        "Consumer financial complaints, as a feed: every reading in the Consumer "
        "Complaints dataset published in a date window, for every covered company in a "
        "region. Each row is one reading of one series for one entity a company is "
        "reported under (named in ``entityRef``), with its ORTEX company id beside it.\n"
        "\n"
        "Built for enterprise consumers who keep their own copy: uncharged, windowed on "
        "the publication date so an incremental pull is complete, and joinable onto the "
        "rest of ORTEX on ``ortexCid``.",
        (
            ("from_date", "query", True, "DateLike", "date", False, None, None, 38),
            ("region", "query", False, "str", "string", False, None, "US", 288),
            ("market", "query", False, "str", "string", False, None, None, 86),
            ("to_date", "query", False, "DateLike", "date", False, None, None, 27),
            ("series", "query", False, "str", "string", False, None, None, 107),
            ("source", "query", False, "str", "string", False, None, None, 175),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "bulk", "altdata"),
        "consumer_complaints_published",
    ),
    (
        "enterprise_bulk_altdata_consumer_complaints_retrieve",
        "GET",
        "/api/v11/enterprise/bulk/altdata/consumer_complaints/",
        "enterprise",
        "Consumer financial complaints: snapshot.",
        "Consumer financial complaints, for every covered company in a region, as it was "
        "known on one date. One request replaces a per-ticker fan-out over the Consumer "
        "Complaints dataset: each row is one company's latest published reading of one "
        "series for one entity it is reported under (a marque, a trial, a plant - named "
        "in ``entityRef``), with its ORTEX company id beside it. A company reported under"
        " several entities has one row per entity.\n"
        "\n"
        "Built for enterprise consumers: uncharged, and every row joins onto the rest of "
        "ORTEX on ``ortexCid``.",
        (
            ("region", "query", False, "str", "string", False, None, "US", 288),
            ("market", "query", False, "str", "string", False, None, None, 86),
            ("date", "query", False, "DateLike", "date", False, None, None, 276),
            ("series", "query", False, "str", "string", False, None, None, 107),
            ("source", "query", False, "str", "string", False, None, None, 175),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "bulk", "altdata"),
        "consumer_complaints",
    ),
    (
        "enterprise_bulk_altdata_consumer_credit_published_retrieve",
        "GET",
        "/api/v11/enterprise/bulk/altdata/consumer_credit_published/",
        "enterprise",
        "Consumer credit performance: releases.",
        "Consumer credit performance, as a feed: every reading in the Consumer Credit "
        "dataset published in a date window, for every covered company in a region. Each "
        "row is one reading of one series for one entity a company is reported under "
        "(named in ``entityRef``), with its ORTEX company id beside it.\n"
        "\n"
        "Built for enterprise consumers who keep their own copy: uncharged, windowed on "
        "the publication date so an incremental pull is complete, and joinable onto the "
        "rest of ORTEX on ``ortexCid``.",
        (
            ("from_date", "query", True, "DateLike", "date", False, None, None, 38),
            ("region", "query", False, "str", "string", False, None, "US", 288),
            ("market", "query", False, "str", "string", False, None, None, 86),
            ("to_date", "query", False, "DateLike", "date", False, None, None, 27),
            ("series", "query", False, "str", "string", False, None, None, 101),
            ("source", "query", False, "str", "string", False, None, None, 185),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "bulk", "altdata"),
        "consumer_credit_published",
    ),
    (
        "enterprise_bulk_altdata_consumer_credit_retrieve",
        "GET",
        "/api/v11/enterprise/bulk/altdata/consumer_credit/",
        "enterprise",
        "Consumer credit performance: snapshot.",
        "Consumer credit performance, for every covered company in a region, as it was "
        "known on one date. One request replaces a per-ticker fan-out over the Consumer "
        "Credit dataset: each row is one company's latest published reading of one series"
        " for one entity it is reported under (a marque, a trial, a plant - named in "
        "``entityRef``), with its ORTEX company id beside it. A company reported under "
        "several entities has one row per entity.\n"
        "\n"
        "Built for enterprise consumers: uncharged, and every row joins onto the rest of "
        "ORTEX on ``ortexCid``.",
        (
            ("region", "query", False, "str", "string", False, None, "US", 288),
            ("market", "query", False, "str", "string", False, None, None, 86),
            ("date", "query", False, "DateLike", "date", False, None, None, 276),
            ("series", "query", False, "str", "string", False, None, None, 101),
            ("source", "query", False, "str", "string", False, None, None, 185),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "bulk", "altdata"),
        "consumer_credit",
    ),
    (
        "enterprise_bulk_altdata_defense_awards_published_retrieve",
        "GET",
        "/api/v11/enterprise/bulk/altdata/defense_awards_published/",
        "enterprise",
        "US defense contract announcements and arms sale notifications: releases.",
        "US defense contract announcements and arms sale notifications, as a feed: every "
        "reading in the Defense Awards dataset published in a date window, for every "
        "covered company in a region. Each row is one reading of one series for one "
        "entity a company is reported under (named in ``entityRef``), with its ORTEX "
        "company id beside it.\n"
        "\n"
        "Built for enterprise consumers who keep their own copy: uncharged, windowed on "
        "the publication date so an incremental pull is complete, and joinable onto the "
        "rest of ORTEX on ``ortexCid``.",
        (
            ("from_date", "query", True, "DateLike", "date", False, None, None, 38),
            ("region", "query", False, "str", "string", False, None, "US", 288),
            ("market", "query", False, "str", "string", False, None, None, 86),
            ("to_date", "query", False, "DateLike", "date", False, None, None, 27),
            ("series", "query", False, "str", "string", False, None, None, 90),
            ("source", "query", False, "str", "string", False, None, None, 184),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "bulk", "altdata"),
        "defense_awards_published",
    ),
    (
        "enterprise_bulk_altdata_defense_awards_retrieve",
        "GET",
        "/api/v11/enterprise/bulk/altdata/defense_awards/",
        "enterprise",
        "US defense contract announcements and arms sale notifications: snapshot.",
        "US defense contract announcements and arms sale notifications, for every covered"
        " company in a region, as it was known on one date. One request replaces a per-"
        "ticker fan-out over the Defense Awards dataset: each row is one company's latest"
        " published reading of one series for one entity it is reported under (a marque, "
        "a trial, a plant - named in ``entityRef``), with its ORTEX company id beside it."
        " A company reported under several entities has one row per entity.\n"
        "\n"
        "Built for enterprise consumers: uncharged, and every row joins onto the rest of "
        "ORTEX on ``ortexCid``.",
        (
            ("region", "query", False, "str", "string", False, None, "US", 288),
            ("market", "query", False, "str", "string", False, None, None, 86),
            ("date", "query", False, "DateLike", "date", False, None, None, 276),
            ("series", "query", False, "str", "string", False, None, None, 90),
            ("source", "query", False, "str", "string", False, None, None, 184),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "bulk", "altdata"),
        "defense_awards",
    ),
    (
        "enterprise_bulk_altdata_dilution_filings_published_retrieve",
        "GET",
        "/api/v11/enterprise/bulk/altdata/dilution_filings_published/",
        "enterprise",
        "Shelf registrations, prospectus supplements and at-the-market programs: releases.",
        "Shelf registrations, prospectus supplements and at-the-market programs, as a "
        "feed: every reading in the Dilution Filings dataset published in a date window, "
        "for every covered company in a region. Each row is one reading of one series for"
        " one entity a company is reported under (named in ``entityRef``), with its ORTEX"
        " company id beside it.\n"
        "\n"
        "Built for enterprise consumers who keep their own copy: uncharged, windowed on "
        "the publication date so an incremental pull is complete, and joinable onto the "
        "rest of ORTEX on ``ortexCid``.",
        (
            ("from_date", "query", True, "DateLike", "date", False, None, None, 38),
            ("region", "query", False, "str", "string", False, None, "US", 288),
            ("market", "query", False, "str", "string", False, None, None, 86),
            ("to_date", "query", False, "DateLike", "date", False, None, None, 27),
            ("series", "query", False, "str", "string", False, None, None, 149),
            ("source", "query", False, "str", "string", False, None, None, 186),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "bulk", "altdata"),
        "dilution_filings_published",
    ),
    (
        "enterprise_bulk_altdata_dilution_filings_retrieve",
        "GET",
        "/api/v11/enterprise/bulk/altdata/dilution_filings/",
        "enterprise",
        "Shelf registrations, prospectus supplements and at-the-market programs: snapshot.",
        "Shelf registrations, prospectus supplements and at-the-market programs, for "
        "every covered company in a region, as it was known on one date. One request "
        "replaces a per-ticker fan-out over the Dilution Filings dataset: each row is one"
        " company's latest published reading of one series for one entity it is reported "
        "under (a marque, a trial, a plant - named in ``entityRef``), with its ORTEX "
        "company id beside it. A company reported under several entities has one row per "
        "entity.\n"
        "\n"
        "Built for enterprise consumers: uncharged, and every row joins onto the rest of "
        "ORTEX on ``ortexCid``.",
        (
            ("region", "query", False, "str", "string", False, None, "US", 288),
            ("market", "query", False, "str", "string", False, None, None, 86),
            ("date", "query", False, "DateLike", "date", False, None, None, 276),
            ("series", "query", False, "str", "string", False, None, None, 149),
            ("source", "query", False, "str", "string", False, None, None, 186),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "bulk", "altdata"),
        "dilution_filings",
    ),
    (
        "enterprise_bulk_altdata_drug_prices_published_retrieve",
        "GET",
        "/api/v11/enterprise/bulk/altdata/drug_prices_published/",
        "enterprise",
        "US drug acquisition prices by manufacturer, and the generic price index: releases.",
        "US drug acquisition prices by manufacturer, and the generic price index, as a "
        "feed: every reading in the Drug Prices dataset published in a date window, for "
        "every covered company in a region. Each row is one reading of one series for one"
        " entity a company is reported under (named in ``entityRef``), with its ORTEX "
        "company id beside it.\n"
        "\n"
        "Built for enterprise consumers who keep their own copy: uncharged, windowed on "
        "the publication date so an incremental pull is complete, and joinable onto the "
        "rest of ORTEX on ``ortexCid``.",
        (
            ("from_date", "query", True, "DateLike", "date", False, None, None, 38),
            ("region", "query", False, "str", "string", False, None, "US", 288),
            ("market", "query", False, "str", "string", False, None, None, 86),
            ("to_date", "query", False, "DateLike", "date", False, None, None, 27),
            ("series", "query", False, "str", "string", False, None, None, 120),
            ("source", "query", False, "str", "string", False, None, None, 181),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "bulk", "altdata"),
        "drug_prices_published",
    ),
    (
        "enterprise_bulk_altdata_drug_prices_retrieve",
        "GET",
        "/api/v11/enterprise/bulk/altdata/drug_prices/",
        "enterprise",
        "US drug acquisition prices by manufacturer, and the generic price index: snapshot.",
        "US drug acquisition prices by manufacturer, and the generic price index, for "
        "every covered company in a region, as it was known on one date. One request "
        "replaces a per-ticker fan-out over the Drug Prices dataset: each row is one "
        "company's latest published reading of one series for one entity it is reported "
        "under (a marque, a trial, a plant - named in ``entityRef``), with its ORTEX "
        "company id beside it. A company reported under several entities has one row per "
        "entity.\n"
        "\n"
        "Built for enterprise consumers: uncharged, and every row joins onto the rest of "
        "ORTEX on ``ortexCid``.",
        (
            ("region", "query", False, "str", "string", False, None, "US", 288),
            ("market", "query", False, "str", "string", False, None, None, 86),
            ("date", "query", False, "DateLike", "date", False, None, None, 276),
            ("series", "query", False, "str", "string", False, None, None, 120),
            ("source", "query", False, "str", "string", False, None, None, 181),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "bulk", "altdata"),
        "drug_prices",
    ),
    (
        "enterprise_bulk_altdata_electricity_retail_share_published_retrieve",
        "GET",
        "/api/v11/enterprise/bulk/altdata/electricity_retail_share_published/",
        "enterprise",
        "Electricity retail connections and market share by retailer: releases.",
        "Electricity retail connections and market share by retailer, as a feed: every "
        "reading in the Electricity Retail Share dataset published in a date window, for "
        "every covered company in a region. Each row is one reading of one series for one"
        " entity a company is reported under (named in ``entityRef``), with its ORTEX "
        "company id beside it.\n"
        "\n"
        "Built for enterprise consumers who keep their own copy: uncharged, windowed on "
        "the publication date so an incremental pull is complete, and joinable onto the "
        "rest of ORTEX on ``ortexCid``.",
        (
            ("from_date", "query", True, "DateLike", "date", False, None, None, 38),
            ("region", "query", False, "str", "string", False, None, "US", 288),
            ("market", "query", False, "str", "string", False, None, None, 76),
            ("to_date", "query", False, "DateLike", "date", False, None, None, 27),
            ("series", "query", False, "str", "string", False, None, None, 148),
            ("source", "query", False, "str", "string", False, None, None, 211),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "bulk", "altdata"),
        "electricity_retail_share_published",
    ),
    (
        "enterprise_bulk_altdata_electricity_retail_share_retrieve",
        "GET",
        "/api/v11/enterprise/bulk/altdata/electricity_retail_share/",
        "enterprise",
        "Electricity retail connections and market share by retailer: snapshot.",
        "Electricity retail connections and market share by retailer, for every covered "
        "company in a region, as it was known on one date. One request replaces a per-"
        "ticker fan-out over the Electricity Retail Share dataset: each row is one "
        "company's latest published reading of one series for one entity it is reported "
        "under (a marque, a trial, a plant - named in ``entityRef``), with its ORTEX "
        "company id beside it. A company reported under several entities has one row per "
        "entity.\n"
        "\n"
        "Built for enterprise consumers: uncharged, and every row joins onto the rest of "
        "ORTEX on ``ortexCid``.",
        (
            ("region", "query", False, "str", "string", False, None, "US", 288),
            ("market", "query", False, "str", "string", False, None, None, 76),
            ("date", "query", False, "DateLike", "date", False, None, None, 276),
            ("series", "query", False, "str", "string", False, None, None, 148),
            ("source", "query", False, "str", "string", False, None, None, 211),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "bulk", "altdata"),
        "electricity_retail_share",
    ),
    (
        "enterprise_bulk_altdata_electricity_sales_published_retrieve",
        "GET",
        "/api/v11/enterprise/bulk/altdata/electricity_sales_published/",
        "enterprise",
        "Retail electricity sales, revenue and customers: releases.",
        "Retail electricity sales, revenue and customers, as a feed: every reading in the"
        " Electricity Sales dataset published in a date window, for every covered company"
        " in a region. Each row is one reading of one series for one entity a company is "
        "reported under (named in ``entityRef``), with its ORTEX company id beside it.\n"
        "\n"
        "Built for enterprise consumers who keep their own copy: uncharged, windowed on "
        "the publication date so an incremental pull is complete, and joinable onto the "
        "rest of ORTEX on ``ortexCid``.",
        (
            ("from_date", "query", True, "DateLike", "date", False, None, None, 38),
            ("region", "query", False, "str", "string", False, None, "US", 288),
            ("market", "query", False, "str", "string", False, None, None, 86),
            ("to_date", "query", False, "DateLike", "date", False, None, None, 27),
            ("series", "query", False, "str", "string", False, None, None, 147),
            ("source", "query", False, "str", "string", False, None, None, 191),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "bulk", "altdata"),
        "electricity_sales_published",
    ),
    (
        "enterprise_bulk_altdata_electricity_sales_retrieve",
        "GET",
        "/api/v11/enterprise/bulk/altdata/electricity_sales/",
        "enterprise",
        "Retail electricity sales, revenue and customers: snapshot.",
        "Retail electricity sales, revenue and customers, for every covered company in a "
        "region, as it was known on one date. One request replaces a per-ticker fan-out "
        "over the Electricity Sales dataset: each row is one company's latest published "
        "reading of one series for one entity it is reported under (a marque, a trial, a "
        "plant - named in ``entityRef``), with its ORTEX company id beside it. A company "
        "reported under several entities has one row per entity.\n"
        "\n"
        "Built for enterprise consumers: uncharged, and every row joins onto the rest of "
        "ORTEX on ``ortexCid``.",
        (
            ("region", "query", False, "str", "string", False, None, "US", 288),
            ("market", "query", False, "str", "string", False, None, None, 86),
            ("date", "query", False, "DateLike", "date", False, None, None, 276),
            ("series", "query", False, "str", "string", False, None, None, 147),
            ("source", "query", False, "str", "string", False, None, None, 191),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "bulk", "altdata"),
        "electricity_sales",
    ),
    (
        "enterprise_bulk_altdata_fda_regulatory_events_published_retrieve",
        "GET",
        "/api/v11/enterprise/bulk/altdata/fda_regulatory_events_published/",
        "enterprise",
        "FDA complete response letters, warning letters and first generics: releases.",
        "FDA complete response letters, warning letters and first generics, as a feed: "
        "every reading in the FDA Regulatory Events dataset published in a date window, "
        "for every covered company in a region. Each row is one reading of one series for"
        " one entity a company is reported under (named in ``entityRef``), with its ORTEX"
        " company id beside it.\n"
        "\n"
        "Built for enterprise consumers who keep their own copy: uncharged, windowed on "
        "the publication date so an incremental pull is complete, and joinable onto the "
        "rest of ORTEX on ``ortexCid``.",
        (
            ("from_date", "query", True, "DateLike", "date", False, None, None, 38),
            ("region", "query", False, "str", "string", False, None, "US", 288),
            ("market", "query", False, "str", "string", False, None, None, 86),
            ("to_date", "query", False, "DateLike", "date", False, None, None, 27),
            ("series", "query", False, "str", "string", False, None, None, 108),
            ("source", "query", False, "str", "string", False, None, None, 195),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "bulk", "altdata"),
        "fda_regulatory_events_published",
    ),
    (
        "enterprise_bulk_altdata_fda_regulatory_events_retrieve",
        "GET",
        "/api/v11/enterprise/bulk/altdata/fda_regulatory_events/",
        "enterprise",
        "FDA complete response letters, warning letters and first generics: snapshot.",
        "FDA complete response letters, warning letters and first generics, for every "
        "covered company in a region, as it was known on one date. One request replaces a"
        " per-ticker fan-out over the FDA Regulatory Events dataset: each row is one "
        "company's latest published reading of one series for one entity it is reported "
        "under (a marque, a trial, a plant - named in ``entityRef``), with its ORTEX "
        "company id beside it. A company reported under several entities has one row per "
        "entity.\n"
        "\n"
        "Built for enterprise consumers: uncharged, and every row joins onto the rest of "
        "ORTEX on ``ortexCid``.",
        (
            ("region", "query", False, "str", "string", False, None, "US", 288),
            ("market", "query", False, "str", "string", False, None, None, 86),
            ("date", "query", False, "DateLike", "date", False, None, None, 276),
            ("series", "query", False, "str", "string", False, None, None, 108),
            ("source", "query", False, "str", "string", False, None, None, 195),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "bulk", "altdata"),
        "fda_regulatory_events",
    ),
    (
        "enterprise_bulk_altdata_federal_awards_published_retrieve",
        "GET",
        "/api/v11/enterprise/bulk/altdata/federal_awards_published/",
        "enterprise",
        "US federal contract and grant awards: releases.",
        "US federal contract and grant awards, as a feed: every reading in the Federal "
        "Awards dataset published in a date window, for every covered company in a "
        "region. Each row is one reading of one series for one entity a company is "
        "reported under (named in ``entityRef``), with its ORTEX company id beside it.\n"
        "\n"
        "Built for enterprise consumers who keep their own copy: uncharged, windowed on "
        "the publication date so an incremental pull is complete, and joinable onto the "
        "rest of ORTEX on ``ortexCid``.",
        (
            ("from_date", "query", True, "DateLike", "date", False, None, None, 38),
            ("region", "query", False, "str", "string", False, None, "US", 288),
            ("market", "query", False, "str", "string", False, None, None, 86),
            ("to_date", "query", False, "DateLike", "date", False, None, None, 27),
            ("series", "query", False, "str", "string", False, None, None, 110),
            ("source", "query", False, "str", "string", False, None, None, 235),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "bulk", "altdata"),
        "federal_awards_published",
    ),
    (
        "enterprise_bulk_altdata_federal_awards_retrieve",
        "GET",
        "/api/v11/enterprise/bulk/altdata/federal_awards/",
        "enterprise",
        "US federal contract and grant awards: snapshot.",
        "US federal contract and grant awards, for every covered company in a region, as "
        "it was known on one date. One request replaces a per-ticker fan-out over the "
        "Federal Awards dataset: each row is one company's latest published reading of "
        "one series for one entity it is reported under (a marque, a trial, a plant - "
        "named in ``entityRef``), with its ORTEX company id beside it. A company reported"
        " under several entities has one row per entity.\n"
        "\n"
        "Built for enterprise consumers: uncharged, and every row joins onto the rest of "
        "ORTEX on ``ortexCid``.",
        (
            ("region", "query", False, "str", "string", False, None, "US", 288),
            ("market", "query", False, "str", "string", False, None, None, 86),
            ("date", "query", False, "DateLike", "date", False, None, None, 276),
            ("series", "query", False, "str", "string", False, None, None, 110),
            ("source", "query", False, "str", "string", False, None, None, 235),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "bulk", "altdata"),
        "federal_awards",
    ),
    (
        "enterprise_bulk_altdata_filing_red_flags_published_retrieve",
        "GET",
        "/api/v11/enterprise/bulk/altdata/filing_red_flags_published/",
        "enterprise",
        "Late filings, SEC comment letters, delistings and red-flag 8-Ks: releases.",
        "Late filings, SEC comment letters, delistings and red-flag 8-Ks, as a feed: "
        "every reading in the Filing Red Flags dataset published in a date window, for "
        "every covered company in a region. Each row is one reading of one series for one"
        " entity a company is reported under (named in ``entityRef``), with its ORTEX "
        "company id beside it.\n"
        "\n"
        "Built for enterprise consumers who keep their own copy: uncharged, windowed on "
        "the publication date so an incremental pull is complete, and joinable onto the "
        "rest of ORTEX on ``ortexCid``.",
        (
            ("from_date", "query", True, "DateLike", "date", False, None, None, 38),
            ("region", "query", False, "str", "string", False, None, "US", 288),
            ("market", "query", False, "str", "string", False, None, None, 86),
            ("to_date", "query", False, "DateLike", "date", False, None, None, 27),
            ("series", "query", False, "str", "string", False, None, None, 128),
            ("source", "query", False, "str", "string", False, None, None, 187),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "bulk", "altdata"),
        "filing_red_flags_published",
    ),
    (
        "enterprise_bulk_altdata_filing_red_flags_retrieve",
        "GET",
        "/api/v11/enterprise/bulk/altdata/filing_red_flags/",
        "enterprise",
        "Late filings, SEC comment letters, delistings and red-flag 8-Ks: snapshot.",
        "Late filings, SEC comment letters, delistings and red-flag 8-Ks, for every "
        "covered company in a region, as it was known on one date. One request replaces a"
        " per-ticker fan-out over the Filing Red Flags dataset: each row is one company's"
        " latest published reading of one series for one entity it is reported under (a "
        "marque, a trial, a plant - named in ``entityRef``), with its ORTEX company id "
        "beside it. A company reported under several entities has one row per entity.\n"
        "\n"
        "Built for enterprise consumers: uncharged, and every row joins onto the rest of "
        "ORTEX on ``ortexCid``.",
        (
            ("region", "query", False, "str", "string", False, None, "US", 288),
            ("market", "query", False, "str", "string", False, None, None, 86),
            ("date", "query", False, "DateLike", "date", False, None, None, 276),
            ("series", "query", False, "str", "string", False, None, None, 128),
            ("source", "query", False, "str", "string", False, None, None, 187),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "bulk", "altdata"),
        "filing_red_flags",
    ),
    (
        "enterprise_bulk_altdata_futures_broker_financials_published_retrieve",
        "GET",
        "/api/v11/enterprise/bulk/altdata/futures_broker_financials_published/",
        "enterprise",
        "Futures broker capital and customer funds: releases.",
        "Futures broker capital and customer funds, as a feed: every reading in the "
        "Futures Broker Financials dataset published in a date window, for every covered "
        "company in a region. Each row is one reading of one series for one entity a "
        "company is reported under (named in ``entityRef``), with its ORTEX company id "
        "beside it.\n"
        "\n"
        "Built for enterprise consumers who keep their own copy: uncharged, windowed on "
        "the publication date so an incremental pull is complete, and joinable onto the "
        "rest of ORTEX on ``ortexCid``.",
        (
            ("from_date", "query", True, "DateLike", "date", False, None, None, 38),
            ("region", "query", False, "str", "string", False, None, "US", 288),
            ("market", "query", False, "str", "string", False, None, None, 86),
            ("to_date", "query", False, "DateLike", "date", False, None, None, 27),
            ("series", "query", False, "str", "string", False, None, None, 112),
            ("source", "query", False, "str", "string", False, None, None, 177),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "bulk", "altdata"),
        "futures_broker_financials_published",
    ),
    (
        "enterprise_bulk_altdata_futures_broker_financials_retrieve",
        "GET",
        "/api/v11/enterprise/bulk/altdata/futures_broker_financials/",
        "enterprise",
        "Futures broker capital and customer funds: snapshot.",
        "Futures broker capital and customer funds, for every covered company in a "
        "region, as it was known on one date. One request replaces a per-ticker fan-out "
        "over the Futures Broker Financials dataset: each row is one company's latest "
        "published reading of one series for one entity it is reported under (a marque, a"
        " trial, a plant - named in ``entityRef``), with its ORTEX company id beside it. "
        "A company reported under several entities has one row per entity.\n"
        "\n"
        "Built for enterprise consumers: uncharged, and every row joins onto the rest of "
        "ORTEX on ``ortexCid``.",
        (
            ("region", "query", False, "str", "string", False, None, "US", 288),
            ("market", "query", False, "str", "string", False, None, None, 86),
            ("date", "query", False, "DateLike", "date", False, None, None, 276),
            ("series", "query", False, "str", "string", False, None, None, 112),
            ("source", "query", False, "str", "string", False, None, None, 177),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "bulk", "altdata"),
        "futures_broker_financials",
    ),
    (
        "enterprise_bulk_altdata_game_licenses_published_retrieve",
        "GET",
        "/api/v11/enterprise/bulk/altdata/game_licenses_published/",
        "enterprise",
        "Online game license approvals by operator: releases.",
        "Online game license approvals by operator, as a feed: every reading in the Game "
        "Licenses dataset published in a date window, for every covered company in a "
        "region. Each row is one reading of one series for one entity a company is "
        "reported under (named in ``entityRef``), with its ORTEX company id beside it.\n"
        "\n"
        "Built for enterprise consumers who keep their own copy: uncharged, windowed on "
        "the publication date so an incremental pull is complete, and joinable onto the "
        "rest of ORTEX on ``ortexCid``.",
        (
            ("from_date", "query", True, "DateLike", "date", False, None, None, 38),
            ("region", "query", False, "str", "string", False, None, "US", 288),
            ("market", "query", False, "str", "string", False, None, None, 68),
            ("to_date", "query", False, "DateLike", "date", False, None, None, 27),
            ("series", "query", False, "str", "string", False, None, None, 114),
            ("source", "query", False, "str", "string", False, None, None, 208),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "bulk", "altdata"),
        "game_licenses_published",
    ),
    (
        "enterprise_bulk_altdata_game_licenses_retrieve",
        "GET",
        "/api/v11/enterprise/bulk/altdata/game_licenses/",
        "enterprise",
        "Online game license approvals by operator: snapshot.",
        "Online game license approvals by operator, for every covered company in a "
        "region, as it was known on one date. One request replaces a per-ticker fan-out "
        "over the Game Licenses dataset: each row is one company's latest published "
        "reading of one series for one entity it is reported under (a marque, a trial, a "
        "plant - named in ``entityRef``), with its ORTEX company id beside it. A company "
        "reported under several entities has one row per entity.\n"
        "\n"
        "Built for enterprise consumers: uncharged, and every row joins onto the rest of "
        "ORTEX on ``ortexCid``.",
        (
            ("region", "query", False, "str", "string", False, None, "US", 288),
            ("market", "query", False, "str", "string", False, None, None, 68),
            ("date", "query", False, "DateLike", "date", False, None, None, 276),
            ("series", "query", False, "str", "string", False, None, None, 114),
            ("source", "query", False, "str", "string", False, None, None, 208),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "bulk", "altdata"),
        "game_licenses",
    ),
    (
        "enterprise_bulk_altdata_gaming_revenue_published_retrieve",
        "GET",
        "/api/v11/enterprise/bulk/altdata/gaming_revenue_published/",
        "enterprise",
        "Gaming revenue and sports betting handle: releases.",
        "Gaming revenue and sports betting handle, as a feed: every reading in the Gaming"
        " Revenue dataset published in a date window, for every covered company in a "
        "region. Each row is one reading of one series for one entity a company is "
        "reported under (named in ``entityRef``), with its ORTEX company id beside it.\n"
        "\n"
        "Built for enterprise consumers who keep their own copy: uncharged, windowed on "
        "the publication date so an incremental pull is complete, and joinable onto the "
        "rest of ORTEX on ``ortexCid``.",
        (
            ("from_date", "query", True, "DateLike", "date", False, None, None, 38),
            ("region", "query", False, "str", "string", False, None, "US", 288),
            ("market", "query", False, "str", "string", False, None, None, 82),
            ("to_date", "query", False, "DateLike", "date", False, None, None, 27),
            ("series", "query", False, "str", "string", False, None, None, 136),
            ("source", "query", False, "str", "string", False, None, None, 234),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "bulk", "altdata"),
        "gaming_revenue_published",
    ),
    (
        "enterprise_bulk_altdata_gaming_revenue_retrieve",
        "GET",
        "/api/v11/enterprise/bulk/altdata/gaming_revenue/",
        "enterprise",
        "Gaming revenue and sports betting handle: snapshot.",
        "Gaming revenue and sports betting handle, for every covered company in a region,"
        " as it was known on one date. One request replaces a per-ticker fan-out over the"
        " Gaming Revenue dataset: each row is one company's latest published reading of "
        "one series for one entity it is reported under (a marque, a trial, a plant - "
        "named in ``entityRef``), with its ORTEX company id beside it. A company reported"
        " under several entities has one row per entity.\n"
        "\n"
        "Built for enterprise consumers: uncharged, and every row joins onto the rest of "
        "ORTEX on ``ortexCid``.",
        (
            ("region", "query", False, "str", "string", False, None, "US", 288),
            ("market", "query", False, "str", "string", False, None, None, 82),
            ("date", "query", False, "DateLike", "date", False, None, None, 276),
            ("series", "query", False, "str", "string", False, None, None, 136),
            ("source", "query", False, "str", "string", False, None, None, 234),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "bulk", "altdata"),
        "gaming_revenue",
    ),
    (
        "enterprise_bulk_altdata_holder_distribution_published_retrieve",
        "GET",
        "/api/v11/enterprise/bulk/altdata/holder_distribution_published/",
        "enterprise",
        "Shareholder counts by holding size: releases.",
        "Shareholder counts by holding size, as a feed: every reading in the Holder "
        "Distribution dataset published in a date window, for every covered company in a "
        "region. Each row is one reading of one series for one entity a company is "
        "reported under (named in ``entityRef``), with its ORTEX company id beside it.\n"
        "\n"
        "Built for enterprise consumers who keep their own copy: uncharged, windowed on "
        "the publication date so an incremental pull is complete, and joinable onto the "
        "rest of ORTEX on ``ortexCid``.",
        (
            ("from_date", "query", True, "DateLike", "date", False, None, None, 38),
            ("region", "query", False, "str", "string", False, None, "US", 288),
            ("market", "query", False, "str", "string", False, None, None, 80),
            ("to_date", "query", False, "DateLike", "date", False, None, None, 27),
            ("series", "query", False, "str", "string", False, None, None, 124),
            ("source", "query", False, "str", "string", False, None, None, 226),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "bulk", "altdata"),
        "holder_distribution_published",
    ),
    (
        "enterprise_bulk_altdata_holder_distribution_retrieve",
        "GET",
        "/api/v11/enterprise/bulk/altdata/holder_distribution/",
        "enterprise",
        "Shareholder counts by holding size: snapshot.",
        "Shareholder counts by holding size, for every covered company in a region, as it"
        " was known on one date. One request replaces a per-ticker fan-out over the "
        "Holder Distribution dataset: each row is one company's latest published reading "
        "of one series for one entity it is reported under (a marque, a trial, a plant - "
        "named in ``entityRef``), with its ORTEX company id beside it. A company reported"
        " under several entities has one row per entity.\n"
        "\n"
        "Built for enterprise consumers: uncharged, and every row joins onto the rest of "
        "ORTEX on ``ortexCid``.",
        (
            ("region", "query", False, "str", "string", False, None, "US", 288),
            ("market", "query", False, "str", "string", False, None, None, 80),
            ("date", "query", False, "DateLike", "date", False, None, None, 276),
            ("series", "query", False, "str", "string", False, None, None, 124),
            ("source", "query", False, "str", "string", False, None, None, 226),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "bulk", "altdata"),
        "holder_distribution",
    ),
    (
        "enterprise_bulk_altdata_insider_clusters_published_retrieve",
        "GET",
        "/api/v11/enterprise/bulk/altdata/insider_clusters_published/",
        "enterprise",
        "Insider buying and selling clusters: releases.",
        "Insider buying and selling clusters, as a feed: every reading in the Insider "
        "Clusters dataset published in a date window, for every covered company in a "
        "region. Each row is one reading of one series for one entity a company is "
        "reported under (named in ``entityRef``), with its ORTEX company id beside it.\n"
        "\n"
        "Built for enterprise consumers who keep their own copy: uncharged, windowed on "
        "the publication date so an incremental pull is complete, and joinable onto the "
        "rest of ORTEX on ``ortexCid``.",
        (
            ("from_date", "query", True, "DateLike", "date", False, None, None, 38),
            ("region", "query", False, "str", "string", False, None, "US", 288),
            ("market", "query", False, "str", "string", False, None, None, 86),
            ("to_date", "query", False, "DateLike", "date", False, None, None, 27),
            ("series", "query", False, "str", "string", False, None, None, 97),
            ("source", "query", False, "str", "string", False, None, None, 199),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "bulk", "altdata"),
        "insider_clusters_published",
    ),
    (
        "enterprise_bulk_altdata_insider_clusters_retrieve",
        "GET",
        "/api/v11/enterprise/bulk/altdata/insider_clusters/",
        "enterprise",
        "Insider buying and selling clusters: snapshot.",
        "Insider buying and selling clusters, for every covered company in a region, as "
        "it was known on one date. One request replaces a per-ticker fan-out over the "
        "Insider Clusters dataset: each row is one company's latest published reading of "
        "one series for one entity it is reported under (a marque, a trial, a plant - "
        "named in ``entityRef``), with its ORTEX company id beside it. A company reported"
        " under several entities has one row per entity.\n"
        "\n"
        "Built for enterprise consumers: uncharged, and every row joins onto the rest of "
        "ORTEX on ``ortexCid``.",
        (
            ("region", "query", False, "str", "string", False, None, "US", 288),
            ("market", "query", False, "str", "string", False, None, None, 86),
            ("date", "query", False, "DateLike", "date", False, None, None, 276),
            ("series", "query", False, "str", "string", False, None, None, 97),
            ("source", "query", False, "str", "string", False, None, None, 199),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "bulk", "altdata"),
        "insider_clusters",
    ),
    (
        "enterprise_bulk_altdata_insurance_premiums_published_retrieve",
        "GET",
        "/api/v11/enterprise/bulk/altdata/insurance_premiums_published/",
        "enterprise",
        "Insurance premiums by insurer: releases.",
        "Insurance premiums by insurer, as a feed: every reading in the Insurance "
        "Premiums dataset published in a date window, for every covered company in a "
        "region. Each row is one reading of one series for one entity a company is "
        "reported under (named in ``entityRef``), with its ORTEX company id beside it.\n"
        "\n"
        "Built for enterprise consumers who keep their own copy: uncharged, windowed on "
        "the publication date so an incremental pull is complete, and joinable onto the "
        "rest of ORTEX on ``ortexCid``.",
        (
            ("from_date", "query", True, "DateLike", "date", False, None, None, 38),
            ("region", "query", False, "str", "string", False, None, "US", 288),
            ("market", "query", False, "str", "string", False, None, None, 74),
            ("to_date", "query", False, "DateLike", "date", False, None, None, 27),
            ("series", "query", False, "str", "string", False, None, None, 129),
            ("source", "query", False, "str", "string", False, None, None, 203),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "bulk", "altdata"),
        "insurance_premiums_published",
    ),
    (
        "enterprise_bulk_altdata_insurance_premiums_retrieve",
        "GET",
        "/api/v11/enterprise/bulk/altdata/insurance_premiums/",
        "enterprise",
        "Insurance premiums by insurer: snapshot.",
        "Insurance premiums by insurer, for every covered company in a region, as it was "
        "known on one date. One request replaces a per-ticker fan-out over the Insurance "
        "Premiums dataset: each row is one company's latest published reading of one "
        "series for one entity it is reported under (a marque, a trial, a plant - named "
        "in ``entityRef``), with its ORTEX company id beside it. A company reported under"
        " several entities has one row per entity.\n"
        "\n"
        "Built for enterprise consumers: uncharged, and every row joins onto the rest of "
        "ORTEX on ``ortexCid``.",
        (
            ("region", "query", False, "str", "string", False, None, "US", 288),
            ("market", "query", False, "str", "string", False, None, None, 74),
            ("date", "query", False, "DateLike", "date", False, None, None, 276),
            ("series", "query", False, "str", "string", False, None, None, 129),
            ("source", "query", False, "str", "string", False, None, None, 203),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "bulk", "altdata"),
        "insurance_premiums",
    ),
    (
        "enterprise_bulk_altdata_layoff_notices_published_retrieve",
        "GET",
        "/api/v11/enterprise/bulk/altdata/layoff_notices_published/",
        "enterprise",
        "WARN Act layoff and plant-closure notices: releases.",
        "WARN Act layoff and plant-closure notices, as a feed: every reading in the "
        "Layoff Notices dataset published in a date window, for every covered company in "
        "a region. Each row is one reading of one series for one entity a company is "
        "reported under (named in ``entityRef``), with its ORTEX company id beside it.\n"
        "\n"
        "Built for enterprise consumers who keep their own copy: uncharged, windowed on "
        "the publication date so an incremental pull is complete, and joinable onto the "
        "rest of ORTEX on ``ortexCid``.",
        (
            ("from_date", "query", True, "DateLike", "date", False, None, None, 38),
            ("region", "query", False, "str", "string", False, None, "US", 288),
            ("market", "query", False, "str", "string", False, None, None, 86),
            ("to_date", "query", False, "DateLike", "date", False, None, None, 27),
            ("series", "query", False, "str", "string", False, None, None, 162),
            ("source", "query", False, "str", "string", False, None, None, 239),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "bulk", "altdata"),
        "layoff_notices_published",
    ),
    (
        "enterprise_bulk_altdata_layoff_notices_retrieve",
        "GET",
        "/api/v11/enterprise/bulk/altdata/layoff_notices/",
        "enterprise",
        "WARN Act layoff and plant-closure notices: snapshot.",
        "WARN Act layoff and plant-closure notices, for every covered company in a "
        "region, as it was known on one date. One request replaces a per-ticker fan-out "
        "over the Layoff Notices dataset: each row is one company's latest published "
        "reading of one series for one entity it is reported under (a marque, a trial, a "
        "plant - named in ``entityRef``), with its ORTEX company id beside it. A company "
        "reported under several entities has one row per entity.\n"
        "\n"
        "Built for enterprise consumers: uncharged, and every row joins onto the rest of "
        "ORTEX on ``ortexCid``.",
        (
            ("region", "query", False, "str", "string", False, None, "US", 288),
            ("market", "query", False, "str", "string", False, None, None, 86),
            ("date", "query", False, "DateLike", "date", False, None, None, 276),
            ("series", "query", False, "str", "string", False, None, None, 162),
            ("source", "query", False, "str", "string", False, None, None, 239),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "bulk", "altdata"),
        "layoff_notices",
    ),
    (
        "enterprise_bulk_altdata_listing_risk_published_retrieve",
        "GET",
        "/api/v11/enterprise/bulk/altdata/listing_risk_published/",
        "enterprise",
        "Listing risk: exchange deficiency lists, trading halts and ORTEX listing status: releases.",
        "Listing risk: exchange deficiency lists, trading halts and ORTEX listing status,"
        " as a feed: every reading in the Listing Risk dataset published in a date "
        "window, for every covered company in a region. Each row is one reading of one "
        "series for one entity a company is reported under (named in ``entityRef``), with"
        " its ORTEX company id beside it.\n"
        "\n"
        "Built for enterprise consumers who keep their own copy: uncharged, windowed on "
        "the publication date so an incremental pull is complete, and joinable onto the "
        "rest of ORTEX on ``ortexCid``.",
        (
            ("from_date", "query", True, "DateLike", "date", False, None, None, 38),
            ("region", "query", False, "str", "string", False, None, "US", 288),
            ("market", "query", False, "str", "string", False, None, None, 86),
            ("to_date", "query", False, "DateLike", "date", False, None, None, 27),
            ("series", "query", False, "str", "string", False, None, None, 130),
            ("source", "query", False, "str", "string", False, None, None, 217),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "bulk", "altdata"),
        "listing_risk_published",
    ),
    (
        "enterprise_bulk_altdata_listing_risk_retrieve",
        "GET",
        "/api/v11/enterprise/bulk/altdata/listing_risk/",
        "enterprise",
        "Listing risk: exchange deficiency lists, trading halts and ORTEX listing status: snapshot.",
        "Listing risk: exchange deficiency lists, trading halts and ORTEX listing status,"
        " for every covered company in a region, as it was known on one date. One request"
        " replaces a per-ticker fan-out over the Listing Risk dataset: each row is one "
        "company's latest published reading of one series for one entity it is reported "
        "under (a marque, a trial, a plant - named in ``entityRef``), with its ORTEX "
        "company id beside it. A company reported under several entities has one row per "
        "entity.\n"
        "\n"
        "Built for enterprise consumers: uncharged, and every row joins onto the rest of "
        "ORTEX on ``ortexCid``.",
        (
            ("region", "query", False, "str", "string", False, None, "US", 288),
            ("market", "query", False, "str", "string", False, None, None, 86),
            ("date", "query", False, "DateLike", "date", False, None, None, 276),
            ("series", "query", False, "str", "string", False, None, None, 130),
            ("source", "query", False, "str", "string", False, None, None, 217),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "bulk", "altdata"),
        "listing_risk",
    ),
    (
        "enterprise_bulk_altdata_llm_token_prices_published_retrieve",
        "GET",
        "/api/v11/enterprise/bulk/altdata/llm_token_prices_published/",
        "enterprise",
        "LLM token prices and the ORTEX token price index: releases.",
        "LLM token prices and the ORTEX token price index, as a feed: every reading in "
        "the LLM Token Prices dataset published in a date window, for every covered "
        "company in a region. Each row is one reading of one series for one entity a "
        "company is reported under (named in ``entityRef``), with its ORTEX company id "
        "beside it.\n"
        "\n"
        "Built for enterprise consumers who keep their own copy: uncharged, windowed on "
        "the publication date so an incremental pull is complete, and joinable onto the "
        "rest of ORTEX on ``ortexCid``.",
        (
            ("from_date", "query", True, "DateLike", "date", False, None, None, 38),
            ("region", "query", False, "str", "string", False, None, "US", 288),
            ("market", "query", False, "str", "string", False, None, None, 71),
            ("to_date", "query", False, "DateLike", "date", False, None, None, 27),
            ("series", "query", False, "str", "string", False, None, None, 142),
            ("source", "query", False, "str", "string", False, None, None, 204),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "bulk", "altdata"),
        "llm_token_prices_published",
    ),
    (
        "enterprise_bulk_altdata_llm_token_prices_retrieve",
        "GET",
        "/api/v11/enterprise/bulk/altdata/llm_token_prices/",
        "enterprise",
        "LLM token prices and the ORTEX token price index: snapshot.",
        "LLM token prices and the ORTEX token price index, for every covered company in a"
        " region, as it was known on one date. One request replaces a per-ticker fan-out "
        "over the LLM Token Prices dataset: each row is one company's latest published "
        "reading of one series for one entity it is reported under (a marque, a trial, a "
        "plant - named in ``entityRef``), with its ORTEX company id beside it. A company "
        "reported under several entities has one row per entity.\n"
        "\n"
        "Built for enterprise consumers: uncharged, and every row joins onto the rest of "
        "ORTEX on ``ortexCid``.",
        (
            ("region", "query", False, "str", "string", False, None, "US", 288),
            ("market", "query", False, "str", "string", False, None, None, 71),
            ("date", "query", False, "DateLike", "date", False, None, None, 276),
            ("series", "query", False, "str", "string", False, None, None, 142),
            ("source", "query", False, "str", "string", False, None, None, 204),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "bulk", "altdata"),
        "llm_token_prices",
    ),
    (
        "enterprise_bulk_altdata_llm_token_volume_published_retrieve",
        "GET",
        "/api/v11/enterprise/bulk/altdata/llm_token_volume_published/",
        "enterprise",
        "LLM token volume by model: releases.",
        "LLM token volume by model, as a feed: every reading in the LLM Token Volume "
        "dataset published in a date window, for every covered company in a region. Each "
        "row is one reading of one series for one entity a company is reported under "
        "(named in ``entityRef``), with its ORTEX company id beside it.\n"
        "\n"
        "Built for enterprise consumers who keep their own copy: uncharged, windowed on "
        "the publication date so an incremental pull is complete, and joinable onto the "
        "rest of ORTEX on ``ortexCid``.",
        (
            ("from_date", "query", True, "DateLike", "date", False, None, None, 38),
            ("region", "query", False, "str", "string", False, None, "US", 288),
            ("market", "query", False, "str", "string", False, None, None, 71),
            ("to_date", "query", False, "DateLike", "date", False, None, None, 27),
            ("series", "query", False, "str", "string", False, None, None, 92),
            ("source", "query", False, "str", "string", False, None, None, 214),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "bulk", "altdata"),
        "llm_token_volume_published",
    ),
    (
        "enterprise_bulk_altdata_llm_token_volume_retrieve",
        "GET",
        "/api/v11/enterprise/bulk/altdata/llm_token_volume/",
        "enterprise",
        "LLM token volume by model: snapshot.",
        "LLM token volume by model, for every covered company in a region, as it was "
        "known on one date. One request replaces a per-ticker fan-out over the LLM Token "
        "Volume dataset: each row is one company's latest published reading of one series"
        " for one entity it is reported under (a marque, a trial, a plant - named in "
        "``entityRef``), with its ORTEX company id beside it. A company reported under "
        "several entities has one row per entity.\n"
        "\n"
        "Built for enterprise consumers: uncharged, and every row joins onto the rest of "
        "ORTEX on ``ortexCid``.",
        (
            ("region", "query", False, "str", "string", False, None, "US", 288),
            ("market", "query", False, "str", "string", False, None, None, 71),
            ("date", "query", False, "DateLike", "date", False, None, None, 276),
            ("series", "query", False, "str", "string", False, None, None, 92),
            ("source", "query", False, "str", "string", False, None, None, 214),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "bulk", "altdata"),
        "llm_token_volume",
    ),
    (
        "enterprise_bulk_altdata_medical_devices_published_retrieve",
        "GET",
        "/api/v11/enterprise/bulk/altdata/medical_devices_published/",
        "enterprise",
        "Medical device clearances and recalls: releases.",
        "Medical device clearances and recalls, as a feed: every reading in the Medical "
        "Devices dataset published in a date window, for every covered company in a "
        "region. Each row is one reading of one series for one entity a company is "
        "reported under (named in ``entityRef``), with its ORTEX company id beside it.\n"
        "\n"
        "Built for enterprise consumers who keep their own copy: uncharged, windowed on "
        "the publication date so an incremental pull is complete, and joinable onto the "
        "rest of ORTEX on ``ortexCid``.",
        (
            ("from_date", "query", True, "DateLike", "date", False, None, None, 38),
            ("region", "query", False, "str", "string", False, None, "US", 288),
            ("market", "query", False, "str", "string", False, None, None, 86),
            ("to_date", "query", False, "DateLike", "date", False, None, None, 27),
            ("series", "query", False, "str", "string", False, None, None, 113),
            ("source", "query", False, "str", "string", False, None, None, 213),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "bulk", "altdata"),
        "medical_devices_published",
    ),
    (
        "enterprise_bulk_altdata_medical_devices_retrieve",
        "GET",
        "/api/v11/enterprise/bulk/altdata/medical_devices/",
        "enterprise",
        "Medical device clearances and recalls: snapshot.",
        "Medical device clearances and recalls, for every covered company in a region, as"
        " it was known on one date. One request replaces a per-ticker fan-out over the "
        "Medical Devices dataset: each row is one company's latest published reading of "
        "one series for one entity it is reported under (a marque, a trial, a plant - "
        "named in ``entityRef``), with its ORTEX company id beside it. A company reported"
        " under several entities has one row per entity.\n"
        "\n"
        "Built for enterprise consumers: uncharged, and every row joins onto the rest of "
        "ORTEX on ``ortexCid``.",
        (
            ("region", "query", False, "str", "string", False, None, "US", 288),
            ("market", "query", False, "str", "string", False, None, None, 86),
            ("date", "query", False, "DateLike", "date", False, None, None, 276),
            ("series", "query", False, "str", "string", False, None, None, 113),
            ("source", "query", False, "str", "string", False, None, None, 213),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "bulk", "altdata"),
        "medical_devices",
    ),
    (
        "enterprise_bulk_altdata_mine_production_published_retrieve",
        "GET",
        "/api/v11/enterprise/bulk/altdata/mine_production_published/",
        "enterprise",
        "Copper and molybdenum production by mine, and US mine output and safety by company: releases.",
        "Copper and molybdenum production by mine, and US mine output and safety by "
        "company, as a feed: every reading in the Mine Production dataset published in a "
        "date window, for every covered company in a region. Each row is one reading of "
        "one series for one entity a company is reported under (named in ``entityRef``), "
        "with its ORTEX company id beside it.\n"
        "\n"
        "Built for enterprise consumers who keep their own copy: uncharged, windowed on "
        "the publication date so an incremental pull is complete, and joinable onto the "
        "rest of ORTEX on ``ortexCid``.",
        (
            ("from_date", "query", True, "DateLike", "date", False, None, None, 38),
            ("region", "query", False, "str", "string", False, None, "US", 288),
            ("market", "query", False, "str", "string", False, None, None, 62),
            ("to_date", "query", False, "DateLike", "date", False, None, None, 27),
            ("series", "query", False, "str", "string", False, None, None, 104),
            ("source", "query", False, "str", "string", False, None, None, 182),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "bulk", "altdata"),
        "mine_production_published",
    ),
    (
        "enterprise_bulk_altdata_mine_production_retrieve",
        "GET",
        "/api/v11/enterprise/bulk/altdata/mine_production/",
        "enterprise",
        "Copper and molybdenum production by mine, and US mine output and safety by company: snapshot.",
        "Copper and molybdenum production by mine, and US mine output and safety by "
        "company, for every covered company in a region, as it was known on one date. One"
        " request replaces a per-ticker fan-out over the Mine Production dataset: each "
        "row is one company's latest published reading of one series for one entity it is"
        " reported under (a marque, a trial, a plant - named in ``entityRef``), with its "
        "ORTEX company id beside it. A company reported under several entities has one "
        "row per entity.\n"
        "\n"
        "Built for enterprise consumers: uncharged, and every row joins onto the rest of "
        "ORTEX on ``ortexCid``.",
        (
            ("region", "query", False, "str", "string", False, None, "US", 288),
            ("market", "query", False, "str", "string", False, None, None, 62),
            ("date", "query", False, "DateLike", "date", False, None, None, 276),
            ("series", "query", False, "str", "string", False, None, None, 104),
            ("source", "query", False, "str", "string", False, None, None, 182),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "bulk", "altdata"),
        "mine_production",
    ),
    (
        "enterprise_bulk_altdata_monthly_revenue_published_retrieve",
        "GET",
        "/api/v11/enterprise/bulk/altdata/monthly_revenue_published/",
        "enterprise",
        "Monthly revenue disclosures: releases.",
        "Monthly revenue disclosures, as a feed: every reading in the Monthly Revenue "
        "dataset published in a date window, for every covered company in a region. Each "
        "row is one reading of one series for one entity a company is reported under "
        "(named in ``entityRef``), with its ORTEX company id beside it.\n"
        "\n"
        "Built for enterprise consumers who keep their own copy: uncharged, windowed on "
        "the publication date so an incremental pull is complete, and joinable onto the "
        "rest of ORTEX on ``ortexCid``.",
        (
            ("from_date", "query", True, "DateLike", "date", False, None, None, 38),
            ("region", "query", False, "str", "string", False, None, "US", 288),
            ("market", "query", False, "str", "string", False, None, None, 80),
            ("to_date", "query", False, "DateLike", "date", False, None, None, 27),
            ("series", "query", False, "str", "string", False, None, None, 135),
            ("source", "query", False, "str", "string", False, None, None, 225),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "bulk", "altdata"),
        "monthly_revenue_published",
    ),
    (
        "enterprise_bulk_altdata_monthly_revenue_retrieve",
        "GET",
        "/api/v11/enterprise/bulk/altdata/monthly_revenue/",
        "enterprise",
        "Monthly revenue disclosures: snapshot.",
        "Monthly revenue disclosures, for every covered company in a region, as it was "
        "known on one date. One request replaces a per-ticker fan-out over the Monthly "
        "Revenue dataset: each row is one company's latest published reading of one "
        "series for one entity it is reported under (a marque, a trial, a plant - named "
        "in ``entityRef``), with its ORTEX company id beside it. A company reported under"
        " several entities has one row per entity.\n"
        "\n"
        "Built for enterprise consumers: uncharged, and every row joins onto the rest of "
        "ORTEX on ``ortexCid``.",
        (
            ("region", "query", False, "str", "string", False, None, "US", 288),
            ("market", "query", False, "str", "string", False, None, None, 80),
            ("date", "query", False, "DateLike", "date", False, None, None, 276),
            ("series", "query", False, "str", "string", False, None, None, 135),
            ("source", "query", False, "str", "string", False, None, None, 225),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "bulk", "altdata"),
        "monthly_revenue",
    ),
    (
        "enterprise_bulk_altdata_mortgage_originations_published_retrieve",
        "GET",
        "/api/v11/enterprise/bulk/altdata/mortgage_originations_published/",
        "enterprise",
        "VA home-loan volume by lender: releases.",
        "VA home-loan volume by lender, as a feed: every reading in the Mortgage "
        "Originations dataset published in a date window, for every covered company in a "
        "region. Each row is one reading of one series for one entity a company is "
        "reported under (named in ``entityRef``), with its ORTEX company id beside it.\n"
        "\n"
        "Built for enterprise consumers who keep their own copy: uncharged, windowed on "
        "the publication date so an incremental pull is complete, and joinable onto the "
        "rest of ORTEX on ``ortexCid``.",
        (
            ("from_date", "query", True, "DateLike", "date", False, None, None, 38),
            ("region", "query", False, "str", "string", False, None, "US", 288),
            ("market", "query", False, "str", "string", False, None, None, 86),
            ("to_date", "query", False, "DateLike", "date", False, None, None, 27),
            ("series", "query", False, "str", "string", False, None, None, 131),
            ("source", "query", False, "str", "string", False, None, None, 237),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "bulk", "altdata"),
        "mortgage_originations_published",
    ),
    (
        "enterprise_bulk_altdata_mortgage_originations_retrieve",
        "GET",
        "/api/v11/enterprise/bulk/altdata/mortgage_originations/",
        "enterprise",
        "VA home-loan volume by lender: snapshot.",
        "VA home-loan volume by lender, for every covered company in a region, as it was "
        "known on one date. One request replaces a per-ticker fan-out over the Mortgage "
        "Originations dataset: each row is one company's latest published reading of one "
        "series for one entity it is reported under (a marque, a trial, a plant - named "
        "in ``entityRef``), with its ORTEX company id beside it. A company reported under"
        " several entities has one row per entity.\n"
        "\n"
        "Built for enterprise consumers: uncharged, and every row joins onto the rest of "
        "ORTEX on ``ortexCid``.",
        (
            ("region", "query", False, "str", "string", False, None, "US", 288),
            ("market", "query", False, "str", "string", False, None, None, 86),
            ("date", "query", False, "DateLike", "date", False, None, None, 276),
            ("series", "query", False, "str", "string", False, None, None, 131),
            ("source", "query", False, "str", "string", False, None, None, 237),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "bulk", "altdata"),
        "mortgage_originations",
    ),
    (
        "enterprise_bulk_altdata_nuclear_output_published_retrieve",
        "GET",
        "/api/v11/enterprise/bulk/altdata/nuclear_output_published/",
        "enterprise",
        "Nuclear power output: releases.",
        "Nuclear power output, as a feed: every reading in the Nuclear Output dataset "
        "published in a date window, for every covered company in a region. Each row is "
        "one reading of one series for one entity a company is reported under (named in "
        "``entityRef``), with its ORTEX company id beside it.\n"
        "\n"
        "Built for enterprise consumers who keep their own copy: uncharged, windowed on "
        "the publication date so an incremental pull is complete, and joinable onto the "
        "rest of ORTEX on ``ortexCid``.",
        (
            ("from_date", "query", True, "DateLike", "date", False, None, None, 38),
            ("region", "query", False, "str", "string", False, None, "US", 288),
            ("market", "query", False, "str", "string", False, None, None, 86),
            ("to_date", "query", False, "DateLike", "date", False, None, None, 27),
            ("series", "query", False, "str", "string", False, None, None, 160),
            ("source", "query", False, "str", "string", False, None, None, 209),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "bulk", "altdata"),
        "nuclear_output_published",
    ),
    (
        "enterprise_bulk_altdata_nuclear_output_retrieve",
        "GET",
        "/api/v11/enterprise/bulk/altdata/nuclear_output/",
        "enterprise",
        "Nuclear power output: snapshot.",
        "Nuclear power output, for every covered company in a region, as it was known on "
        "one date. One request replaces a per-ticker fan-out over the Nuclear Output "
        "dataset: each row is one company's latest published reading of one series for "
        "one entity it is reported under (a marque, a trial, a plant - named in "
        "``entityRef``), with its ORTEX company id beside it. A company reported under "
        "several entities has one row per entity.\n"
        "\n"
        "Built for enterprise consumers: uncharged, and every row joins onto the rest of "
        "ORTEX on ``ortexCid``.",
        (
            ("region", "query", False, "str", "string", False, None, "US", 288),
            ("market", "query", False, "str", "string", False, None, None, 86),
            ("date", "query", False, "DateLike", "date", False, None, None, 276),
            ("series", "query", False, "str", "string", False, None, None, 160),
            ("source", "query", False, "str", "string", False, None, None, 209),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "bulk", "altdata"),
        "nuclear_output",
    ),
    (
        "enterprise_bulk_altdata_oil_gas_production_published_retrieve",
        "GET",
        "/api/v11/enterprise/bulk/altdata/oil_gas_production_published/",
        "enterprise",
        "Oil and gas production by operator and field: releases.",
        "Oil and gas production by operator and field, as a feed: every reading in the "
        "Oil and Gas Production dataset published in a date window, for every covered "
        "company in a region. Each row is one reading of one series for one entity a "
        "company is reported under (named in ``entityRef``), with its ORTEX company id "
        "beside it.\n"
        "\n"
        "Built for enterprise consumers who keep their own copy: uncharged, windowed on "
        "the publication date so an incremental pull is complete, and joinable onto the "
        "rest of ORTEX on ``ortexCid``.",
        (
            ("from_date", "query", True, "DateLike", "date", False, None, None, 38),
            ("region", "query", False, "str", "string", False, None, "US", 288),
            ("market", "query", False, "str", "string", False, None, None, 79),
            ("to_date", "query", False, "DateLike", "date", False, None, None, 27),
            ("series", "query", False, "str", "string", False, None, None, 96),
            ("source", "query", False, "str", "string", False, None, None, 168),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "bulk", "altdata"),
        "oil_gas_production_published",
    ),
    (
        "enterprise_bulk_altdata_oil_gas_production_retrieve",
        "GET",
        "/api/v11/enterprise/bulk/altdata/oil_gas_production/",
        "enterprise",
        "Oil and gas production by operator and field: snapshot.",
        "Oil and gas production by operator and field, for every covered company in a "
        "region, as it was known on one date. One request replaces a per-ticker fan-out "
        "over the Oil and Gas Production dataset: each row is one company's latest "
        "published reading of one series for one entity it is reported under (a marque, a"
        " trial, a plant - named in ``entityRef``), with its ORTEX company id beside it. "
        "A company reported under several entities has one row per entity.\n"
        "\n"
        "Built for enterprise consumers: uncharged, and every row joins onto the rest of "
        "ORTEX on ``ortexCid``.",
        (
            ("region", "query", False, "str", "string", False, None, "US", 288),
            ("market", "query", False, "str", "string", False, None, None, 79),
            ("date", "query", False, "DateLike", "date", False, None, None, 276),
            ("series", "query", False, "str", "string", False, None, None, 96),
            ("source", "query", False, "str", "string", False, None, None, 168),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "bulk", "altdata"),
        "oil_gas_production",
    ),
    (
        "enterprise_bulk_altdata_operating_previews_published_retrieve",
        "GET",
        "/api/v11/enterprise/bulk/altdata/operating_previews_published/",
        "enterprise",
        "Brazilian issuers' operating previews, material facts and results releases: releases.",
        "Brazilian issuers' operating previews, material facts and results releases, as a"
        " feed: every reading in the Operating Previews dataset published in a date "
        "window, for every covered company in a region. Each row is one reading of one "
        "series for one entity a company is reported under (named in ``entityRef``), with"
        " its ORTEX company id beside it.\n"
        "\n"
        "Built for enterprise consumers who keep their own copy: uncharged, windowed on "
        "the publication date so an incremental pull is complete, and joinable onto the "
        "rest of ORTEX on ``ortexCid``.",
        (
            ("from_date", "query", True, "DateLike", "date", False, None, None, 38),
            ("region", "query", False, "str", "string", False, None, "US", 288),
            ("market", "query", False, "str", "string", False, None, None, 64),
            ("to_date", "query", False, "DateLike", "date", False, None, None, 27),
            ("series", "query", False, "str", "string", False, None, None, 93),
            ("source", "query", False, "str", "string", False, None, None, 183),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "bulk", "altdata"),
        "operating_previews_published",
    ),
    (
        "enterprise_bulk_altdata_operating_previews_retrieve",
        "GET",
        "/api/v11/enterprise/bulk/altdata/operating_previews/",
        "enterprise",
        "Brazilian issuers' operating previews, material facts and results releases: snapshot.",
        "Brazilian issuers' operating previews, material facts and results releases, for "
        "every covered company in a region, as it was known on one date. One request "
        "replaces a per-ticker fan-out over the Operating Previews dataset: each row is "
        "one company's latest published reading of one series for one entity it is "
        "reported under (a marque, a trial, a plant - named in ``entityRef``), with its "
        "ORTEX company id beside it. A company reported under several entities has one "
        "row per entity.\n"
        "\n"
        "Built for enterprise consumers: uncharged, and every row joins onto the rest of "
        "ORTEX on ``ortexCid``.",
        (
            ("region", "query", False, "str", "string", False, None, "US", 288),
            ("market", "query", False, "str", "string", False, None, None, 64),
            ("date", "query", False, "DateLike", "date", False, None, None, 276),
            ("series", "query", False, "str", "string", False, None, None, 93),
            ("source", "query", False, "str", "string", False, None, None, 183),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "bulk", "altdata"),
        "operating_previews",
    ),
    (
        "enterprise_bulk_altdata_power_generation_published_retrieve",
        "GET",
        "/api/v11/enterprise/bulk/altdata/power_generation_published/",
        "enterprise",
        "Power plant generation and emissions by owner and operator: releases.",
        "Power plant generation and emissions by owner and operator, as a feed: every "
        "reading in the Power Generation dataset published in a date window, for every "
        "covered company in a region. Each row is one reading of one series for one "
        "entity a company is reported under (named in ``entityRef``), with its ORTEX "
        "company id beside it.\n"
        "\n"
        "Built for enterprise consumers who keep their own copy: uncharged, windowed on "
        "the publication date so an incremental pull is complete, and joinable onto the "
        "rest of ORTEX on ``ortexCid``.",
        (
            ("from_date", "query", True, "DateLike", "date", False, None, None, 38),
            ("region", "query", False, "str", "string", False, None, "US", 288),
            ("market", "query", False, "str", "string", False, None, None, 63),
            ("to_date", "query", False, "DateLike", "date", False, None, None, 27),
            ("series", "query", False, "str", "string", False, None, None, 144),
            ("source", "query", False, "str", "string", False, None, None, 212),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "bulk", "altdata"),
        "power_generation_published",
    ),
    (
        "enterprise_bulk_altdata_power_generation_retrieve",
        "GET",
        "/api/v11/enterprise/bulk/altdata/power_generation/",
        "enterprise",
        "Power plant generation and emissions by owner and operator: snapshot.",
        "Power plant generation and emissions by owner and operator, for every covered "
        "company in a region, as it was known on one date. One request replaces a per-"
        "ticker fan-out over the Power Generation dataset: each row is one company's "
        "latest published reading of one series for one entity it is reported under (a "
        "marque, a trial, a plant - named in ``entityRef``), with its ORTEX company id "
        "beside it. A company reported under several entities has one row per entity.\n"
        "\n"
        "Built for enterprise consumers: uncharged, and every row joins onto the rest of "
        "ORTEX on ``ortexCid``.",
        (
            ("region", "query", False, "str", "string", False, None, "US", 288),
            ("market", "query", False, "str", "string", False, None, None, 63),
            ("date", "query", False, "DateLike", "date", False, None, None, 276),
            ("series", "query", False, "str", "string", False, None, None, 144),
            ("source", "query", False, "str", "string", False, None, None, 212),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "bulk", "altdata"),
        "power_generation",
    ),
    (
        "enterprise_bulk_altdata_prescription_volumes_published_retrieve",
        "GET",
        "/api/v11/enterprise/bulk/altdata/prescription_volumes_published/",
        "enterprise",
        "Medicaid prescription volumes by manufacturer: releases.",
        "Medicaid prescription volumes by manufacturer, as a feed: every reading in the "
        "Prescription Volumes dataset published in a date window, for every covered "
        "company in a region. Each row is one reading of one series for one entity a "
        "company is reported under (named in ``entityRef``), with its ORTEX company id "
        "beside it.\n"
        "\n"
        "Built for enterprise consumers who keep their own copy: uncharged, windowed on "
        "the publication date so an incremental pull is complete, and joinable onto the "
        "rest of ORTEX on ``ortexCid``.",
        (
            ("from_date", "query", True, "DateLike", "date", False, None, None, 38),
            ("region", "query", False, "str", "string", False, None, "US", 288),
            ("market", "query", False, "str", "string", False, None, None, 86),
            ("to_date", "query", False, "DateLike", "date", False, None, None, 27),
            ("series", "query", False, "str", "string", False, None, None, 134),
            ("source", "query", False, "str", "string", False, None, None, 205),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "bulk", "altdata"),
        "prescription_volumes_published",
    ),
    (
        "enterprise_bulk_altdata_prescription_volumes_retrieve",
        "GET",
        "/api/v11/enterprise/bulk/altdata/prescription_volumes/",
        "enterprise",
        "Medicaid prescription volumes by manufacturer: snapshot.",
        "Medicaid prescription volumes by manufacturer, for every covered company in a "
        "region, as it was known on one date. One request replaces a per-ticker fan-out "
        "over the Prescription Volumes dataset: each row is one company's latest "
        "published reading of one series for one entity it is reported under (a marque, a"
        " trial, a plant - named in ``entityRef``), with its ORTEX company id beside it. "
        "A company reported under several entities has one row per entity.\n"
        "\n"
        "Built for enterprise consumers: uncharged, and every row joins onto the rest of "
        "ORTEX on ``ortexCid``.",
        (
            ("region", "query", False, "str", "string", False, None, "US", 288),
            ("market", "query", False, "str", "string", False, None, None, 86),
            ("date", "query", False, "DateLike", "date", False, None, None, 276),
            ("series", "query", False, "str", "string", False, None, None, 134),
            ("source", "query", False, "str", "string", False, None, None, 205),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "bulk", "altdata"),
        "prescription_volumes",
    ),
    (
        "enterprise_bulk_altdata_private_offerings_published_retrieve",
        "GET",
        "/api/v11/enterprise/bulk/altdata/private_offerings_published/",
        "enterprise",
        "Private raises from Form D, Regulation A and crowdfunding notices: releases.",
        "Private raises from Form D, Regulation A and crowdfunding notices, as a feed: "
        "every reading in the Private Offerings dataset published in a date window, for "
        "every covered company in a region. Each row is one reading of one series for one"
        " entity a company is reported under (named in ``entityRef``), with its ORTEX "
        "company id beside it.\n"
        "\n"
        "Built for enterprise consumers who keep their own copy: uncharged, windowed on "
        "the publication date so an incremental pull is complete, and joinable onto the "
        "rest of ORTEX on ``ortexCid``.",
        (
            ("from_date", "query", True, "DateLike", "date", False, None, None, 38),
            ("region", "query", False, "str", "string", False, None, "US", 288),
            ("market", "query", False, "str", "string", False, None, None, 86),
            ("to_date", "query", False, "DateLike", "date", False, None, None, 27),
            ("series", "query", False, "str", "string", False, None, None, 139),
            ("source", "query", False, "str", "string", False, None, None, 188),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "bulk", "altdata"),
        "private_offerings_published",
    ),
    (
        "enterprise_bulk_altdata_private_offerings_retrieve",
        "GET",
        "/api/v11/enterprise/bulk/altdata/private_offerings/",
        "enterprise",
        "Private raises from Form D, Regulation A and crowdfunding notices: snapshot.",
        "Private raises from Form D, Regulation A and crowdfunding notices, for every "
        "covered company in a region, as it was known on one date. One request replaces a"
        " per-ticker fan-out over the Private Offerings dataset: each row is one "
        "company's latest published reading of one series for one entity it is reported "
        "under (a marque, a trial, a plant - named in ``entityRef``), with its ORTEX "
        "company id beside it. A company reported under several entities has one row per "
        "entity.\n"
        "\n"
        "Built for enterprise consumers: uncharged, and every row joins onto the rest of "
        "ORTEX on ``ortexCid``.",
        (
            ("region", "query", False, "str", "string", False, None, "US", 288),
            ("market", "query", False, "str", "string", False, None, None, 86),
            ("date", "query", False, "DateLike", "date", False, None, None, 276),
            ("series", "query", False, "str", "string", False, None, None, 139),
            ("source", "query", False, "str", "string", False, None, None, 188),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "bulk", "altdata"),
        "private_offerings",
    ),
    (
        "enterprise_bulk_altdata_retail_power_prices_published_retrieve",
        "GET",
        "/api/v11/enterprise/bulk/altdata/retail_power_prices_published/",
        "enterprise",
        "Retail electricity plan prices: releases.",
        "Retail electricity plan prices, as a feed: every reading in the Retail Power "
        "Prices dataset published in a date window, for every covered company in a "
        "region. Each row is one reading of one series for one entity a company is "
        "reported under (named in ``entityRef``), with its ORTEX company id beside it.\n"
        "\n"
        "Built for enterprise consumers who keep their own copy: uncharged, windowed on "
        "the publication date so an incremental pull is complete, and joinable onto the "
        "rest of ORTEX on ``ortexCid``.",
        (
            ("from_date", "query", True, "DateLike", "date", False, None, None, 38),
            ("region", "query", False, "str", "string", False, None, "US", 288),
            ("market", "query", False, "str", "string", False, None, None, 84),
            ("to_date", "query", False, "DateLike", "date", False, None, None, 27),
            ("series", "query", False, "str", "string", False, None, None, 145),
            ("source", "query", False, "str", "string", False, None, None, 229),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "bulk", "altdata"),
        "retail_power_prices_published",
    ),
    (
        "enterprise_bulk_altdata_retail_power_prices_retrieve",
        "GET",
        "/api/v11/enterprise/bulk/altdata/retail_power_prices/",
        "enterprise",
        "Retail electricity plan prices: snapshot.",
        "Retail electricity plan prices, for every covered company in a region, as it was"
        " known on one date. One request replaces a per-ticker fan-out over the Retail "
        "Power Prices dataset: each row is one company's latest published reading of one "
        "series for one entity it is reported under (a marque, a trial, a plant - named "
        "in ``entityRef``), with its ORTEX company id beside it. A company reported under"
        " several entities has one row per entity.\n"
        "\n"
        "Built for enterprise consumers: uncharged, and every row joins onto the rest of "
        "ORTEX on ``ortexCid``.",
        (
            ("region", "query", False, "str", "string", False, None, "US", 288),
            ("market", "query", False, "str", "string", False, None, None, 84),
            ("date", "query", False, "DateLike", "date", False, None, None, 276),
            ("series", "query", False, "str", "string", False, None, None, 145),
            ("source", "query", False, "str", "string", False, None, None, 229),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "bulk", "altdata"),
        "retail_power_prices",
    ),
    (
        "enterprise_bulk_altdata_rideshare_trips_published_retrieve",
        "GET",
        "/api/v11/enterprise/bulk/altdata/rideshare_trips_published/",
        "enterprise",
        "Ride-hail trips, fares and driver pay by company: releases.",
        "Ride-hail trips, fares and driver pay by company, as a feed: every reading in "
        "the Rideshare Trips dataset published in a date window, for every covered "
        "company in a region. Each row is one reading of one series for one entity a "
        "company is reported under (named in ``entityRef``), with its ORTEX company id "
        "beside it.\n"
        "\n"
        "Built for enterprise consumers who keep their own copy: uncharged, windowed on "
        "the publication date so an incremental pull is complete, and joinable onto the "
        "rest of ORTEX on ``ortexCid``.",
        (
            ("from_date", "query", True, "DateLike", "date", False, None, None, 38),
            ("region", "query", False, "str", "string", False, None, "US", 288),
            ("market", "query", False, "str", "string", False, None, None, 83),
            ("to_date", "query", False, "DateLike", "date", False, None, None, 27),
            ("series", "query", False, "str", "string", False, None, None, 159),
            ("source", "query", False, "str", "string", False, None, None, 210),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "bulk", "altdata"),
        "rideshare_trips_published",
    ),
    (
        "enterprise_bulk_altdata_rideshare_trips_retrieve",
        "GET",
        "/api/v11/enterprise/bulk/altdata/rideshare_trips/",
        "enterprise",
        "Ride-hail trips, fares and driver pay by company: snapshot.",
        "Ride-hail trips, fares and driver pay by company, for every covered company in a"
        " region, as it was known on one date. One request replaces a per-ticker fan-out "
        "over the Rideshare Trips dataset: each row is one company's latest published "
        "reading of one series for one entity it is reported under (a marque, a trial, a "
        "plant - named in ``entityRef``), with its ORTEX company id beside it. A company "
        "reported under several entities has one row per entity.\n"
        "\n"
        "Built for enterprise consumers: uncharged, and every row joins onto the rest of "
        "ORTEX on ``ortexCid``.",
        (
            ("region", "query", False, "str", "string", False, None, "US", 288),
            ("market", "query", False, "str", "string", False, None, None, 83),
            ("date", "query", False, "DateLike", "date", False, None, None, 276),
            ("series", "query", False, "str", "string", False, None, None, 159),
            ("source", "query", False, "str", "string", False, None, None, 210),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "bulk", "altdata"),
        "rideshare_trips",
    ),
    (
        "enterprise_bulk_altdata_securities_broker_financials_published_retrieve",
        "GET",
        "/api/v11/enterprise/bulk/altdata/securities_broker_financials_published/",
        "enterprise",
        "Securities broker balance sheets and income: releases.",
        "Securities broker balance sheets and income, as a feed: every reading in the "
        "Securities Broker Financials dataset published in a date window, for every "
        "covered company in a region. Each row is one reading of one series for one "
        "entity a company is reported under (named in ``entityRef``), with its ORTEX "
        "company id beside it.\n"
        "\n"
        "Built for enterprise consumers who keep their own copy: uncharged, windowed on "
        "the publication date so an incremental pull is complete, and joinable onto the "
        "rest of ORTEX on ``ortexCid``.",
        (
            ("from_date", "query", True, "DateLike", "date", False, None, None, 38),
            ("region", "query", False, "str", "string", False, None, "US", 288),
            ("market", "query", False, "str", "string", False, None, None, 80),
            ("to_date", "query", False, "DateLike", "date", False, None, None, 27),
            ("series", "query", False, "str", "string", False, None, None, 95),
            ("source", "query", False, "str", "string", False, None, None, 231),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "bulk", "altdata"),
        "securities_broker_financials_published",
    ),
    (
        "enterprise_bulk_altdata_securities_broker_financials_retrieve",
        "GET",
        "/api/v11/enterprise/bulk/altdata/securities_broker_financials/",
        "enterprise",
        "Securities broker balance sheets and income: snapshot.",
        "Securities broker balance sheets and income, for every covered company in a "
        "region, as it was known on one date. One request replaces a per-ticker fan-out "
        "over the Securities Broker Financials dataset: each row is one company's latest "
        "published reading of one series for one entity it is reported under (a marque, a"
        " trial, a plant - named in ``entityRef``), with its ORTEX company id beside it. "
        "A company reported under several entities has one row per entity.\n"
        "\n"
        "Built for enterprise consumers: uncharged, and every row joins onto the rest of "
        "ORTEX on ``ortexCid``.",
        (
            ("region", "query", False, "str", "string", False, None, "US", 288),
            ("market", "query", False, "str", "string", False, None, None, 80),
            ("date", "query", False, "DateLike", "date", False, None, None, 276),
            ("series", "query", False, "str", "string", False, None, None, 95),
            ("source", "query", False, "str", "string", False, None, None, 231),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "bulk", "altdata"),
        "securities_broker_financials",
    ),
    (
        "enterprise_bulk_altdata_share_buybacks_published_retrieve",
        "GET",
        "/api/v11/enterprise/bulk/altdata/share_buybacks_published/",
        "enterprise",
        "Share buybacks: releases.",
        "Share buybacks, as a feed: every reading in the Share Buybacks dataset published"
        " in a date window, for every covered company in a region. Each row is one "
        "reading of one series for one entity a company is reported under (named in "
        "``entityRef``), with its ORTEX company id beside it.\n"
        "\n"
        "Built for enterprise consumers who keep their own copy: uncharged, windowed on "
        "the publication date so an incremental pull is complete, and joinable onto the "
        "rest of ORTEX on ``ortexCid``.",
        (
            ("from_date", "query", True, "DateLike", "date", False, None, None, 38),
            ("region", "query", False, "str", "string", False, None, "US", 288),
            ("market", "query", False, "str", "string", False, None, None, 75),
            ("to_date", "query", False, "DateLike", "date", False, None, None, 27),
            ("series", "query", False, "str", "string", False, None, None, 146),
            ("source", "query", False, "str", "string", False, None, None, 221),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "bulk", "altdata"),
        "share_buybacks_published",
    ),
    (
        "enterprise_bulk_altdata_share_buybacks_retrieve",
        "GET",
        "/api/v11/enterprise/bulk/altdata/share_buybacks/",
        "enterprise",
        "Share buybacks: snapshot.",
        "Share buybacks, for every covered company in a region, as it was known on one "
        "date. One request replaces a per-ticker fan-out over the Share Buybacks dataset:"
        " each row is one company's latest published reading of one series for one entity"
        " it is reported under (a marque, a trial, a plant - named in ``entityRef``), "
        "with its ORTEX company id beside it. A company reported under several entities "
        "has one row per entity.\n"
        "\n"
        "Built for enterprise consumers: uncharged, and every row joins onto the rest of "
        "ORTEX on ``ortexCid``.",
        (
            ("region", "query", False, "str", "string", False, None, "US", 288),
            ("market", "query", False, "str", "string", False, None, None, 75),
            ("date", "query", False, "DateLike", "date", False, None, None, 276),
            ("series", "query", False, "str", "string", False, None, None, 146),
            ("source", "query", False, "str", "string", False, None, None, 221),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "bulk", "altdata"),
        "share_buybacks",
    ),
    (
        "enterprise_bulk_altdata_solar_interconnections_published_retrieve",
        "GET",
        "/api/v11/enterprise/bulk/altdata/solar_interconnections_published/",
        "enterprise",
        "Solar and storage interconnections: releases.",
        "Solar and storage interconnections, as a feed: every reading in the Solar "
        "Interconnections dataset published in a date window, for every covered company "
        "in a region. Each row is one reading of one series for one entity a company is "
        "reported under (named in ``entityRef``), with its ORTEX company id beside it.\n"
        "\n"
        "Built for enterprise consumers who keep their own copy: uncharged, windowed on "
        "the publication date so an incremental pull is complete, and joinable onto the "
        "rest of ORTEX on ``ortexCid``.",
        (
            ("from_date", "query", True, "DateLike", "date", False, None, None, 38),
            ("region", "query", False, "str", "string", False, None, "US", 288),
            ("market", "query", False, "str", "string", False, None, None, 81),
            ("to_date", "query", False, "DateLike", "date", False, None, None, 27),
            ("series", "query", False, "str", "string", False, None, None, 127),
            ("source", "query", False, "str", "string", False, None, None, 171),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "bulk", "altdata"),
        "solar_interconnections_published",
    ),
    (
        "enterprise_bulk_altdata_solar_interconnections_retrieve",
        "GET",
        "/api/v11/enterprise/bulk/altdata/solar_interconnections/",
        "enterprise",
        "Solar and storage interconnections: snapshot.",
        "Solar and storage interconnections, for every covered company in a region, as it"
        " was known on one date. One request replaces a per-ticker fan-out over the Solar"
        " Interconnections dataset: each row is one company's latest published reading of"
        " one series for one entity it is reported under (a marque, a trial, a plant - "
        "named in ``entityRef``), with its ORTEX company id beside it. A company reported"
        " under several entities has one row per entity.\n"
        "\n"
        "Built for enterprise consumers: uncharged, and every row joins onto the rest of "
        "ORTEX on ``ortexCid``.",
        (
            ("region", "query", False, "str", "string", False, None, "US", 288),
            ("market", "query", False, "str", "string", False, None, None, 81),
            ("date", "query", False, "DateLike", "date", False, None, None, 276),
            ("series", "query", False, "str", "string", False, None, None, 127),
            ("source", "query", False, "str", "string", False, None, None, 171),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "bulk", "altdata"),
        "solar_interconnections",
    ),
    (
        "enterprise_bulk_altdata_space_launches_published_retrieve",
        "GET",
        "/api/v11/enterprise/bulk/altdata/space_launches_published/",
        "enterprise",
        "Orbital launches by provider and satellites in orbit by constellation: releases.",
        "Orbital launches by provider and satellites in orbit by constellation, as a "
        "feed: every reading in the Space Launches dataset published in a date window, "
        "for every covered company in a region. Each row is one reading of one series for"
        " one entity a company is reported under (named in ``entityRef``), with its ORTEX"
        " company id beside it.\n"
        "\n"
        "Built for enterprise consumers who keep their own copy: uncharged, windowed on "
        "the publication date so an incremental pull is complete, and joinable onto the "
        "rest of ORTEX on ``ortexCid``.",
        (
            ("from_date", "query", True, "DateLike", "date", False, None, None, 38),
            ("region", "query", False, "str", "string", False, None, "US", 288),
            ("market", "query", False, "str", "string", False, None, None, 71),
            ("to_date", "query", False, "DateLike", "date", False, None, None, 27),
            ("series", "query", False, "str", "string", False, None, None, 141),
            ("source", "query", False, "str", "string", False, None, None, 222),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "bulk", "altdata"),
        "space_launches_published",
    ),
    (
        "enterprise_bulk_altdata_space_launches_retrieve",
        "GET",
        "/api/v11/enterprise/bulk/altdata/space_launches/",
        "enterprise",
        "Orbital launches by provider and satellites in orbit by constellation: snapshot.",
        "Orbital launches by provider and satellites in orbit by constellation, for every"
        " covered company in a region, as it was known on one date. One request replaces "
        "a per-ticker fan-out over the Space Launches dataset: each row is one company's "
        "latest published reading of one series for one entity it is reported under (a "
        "marque, a trial, a plant - named in ``entityRef``), with its ORTEX company id "
        "beside it. A company reported under several entities has one row per entity.\n"
        "\n"
        "Built for enterprise consumers: uncharged, and every row joins onto the rest of "
        "ORTEX on ``ortexCid``.",
        (
            ("region", "query", False, "str", "string", False, None, "US", 288),
            ("market", "query", False, "str", "string", False, None, None, 71),
            ("date", "query", False, "DateLike", "date", False, None, None, 276),
            ("series", "query", False, "str", "string", False, None, None, 141),
            ("source", "query", False, "str", "string", False, None, None, 222),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "bulk", "altdata"),
        "space_launches",
    ),
    (
        "enterprise_bulk_altdata_telecom_subscribers_published_retrieve",
        "GET",
        "/api/v11/enterprise/bulk/altdata/telecom_subscribers_published/",
        "enterprise",
        "Telecom subscribers and number portability: releases.",
        "Telecom subscribers and number portability, as a feed: every reading in the "
        "Telecom Subscribers dataset published in a date window, for every covered "
        "company in a region. Each row is one reading of one series for one entity a "
        "company is reported under (named in ``entityRef``), with its ORTEX company id "
        "beside it.\n"
        "\n"
        "Built for enterprise consumers who keep their own copy: uncharged, windowed on "
        "the publication date so an incremental pull is complete, and joinable onto the "
        "rest of ORTEX on ``ortexCid``.",
        (
            ("from_date", "query", True, "DateLike", "date", False, None, None, 38),
            ("region", "query", False, "str", "string", False, None, "US", 288),
            ("market", "query", False, "str", "string", False, None, None, 70),
            ("to_date", "query", False, "DateLike", "date", False, None, None, 27),
            ("series", "query", False, "str", "string", False, None, None, 94),
            ("source", "query", False, "str", "string", False, None, None, 230),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "bulk", "altdata"),
        "telecom_subscribers_published",
    ),
    (
        "enterprise_bulk_altdata_telecom_subscribers_retrieve",
        "GET",
        "/api/v11/enterprise/bulk/altdata/telecom_subscribers/",
        "enterprise",
        "Telecom subscribers and number portability: snapshot.",
        "Telecom subscribers and number portability, for every covered company in a "
        "region, as it was known on one date. One request replaces a per-ticker fan-out "
        "over the Telecom Subscribers dataset: each row is one company's latest published"
        " reading of one series for one entity it is reported under (a marque, a trial, a"
        " plant - named in ``entityRef``), with its ORTEX company id beside it. A company"
        " reported under several entities has one row per entity.\n"
        "\n"
        "Built for enterprise consumers: uncharged, and every row joins onto the rest of "
        "ORTEX on ``ortexCid``.",
        (
            ("region", "query", False, "str", "string", False, None, "US", 288),
            ("market", "query", False, "str", "string", False, None, None, 70),
            ("date", "query", False, "DateLike", "date", False, None, None, 276),
            ("series", "query", False, "str", "string", False, None, None, 94),
            ("source", "query", False, "str", "string", False, None, None, 230),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "bulk", "altdata"),
        "telecom_subscribers",
    ),
    (
        "enterprise_bulk_altdata_transit_ridership_published_retrieve",
        "GET",
        "/api/v11/enterprise/bulk/altdata/transit_ridership_published/",
        "enterprise",
        "Public transport passenger journeys by operator: releases.",
        "Public transport passenger journeys by operator, as a feed: every reading in the"
        " Transit Ridership dataset published in a date window, for every covered company"
        " in a region. Each row is one reading of one series for one entity a company is "
        "reported under (named in ``entityRef``), with its ORTEX company id beside it.\n"
        "\n"
        "Built for enterprise consumers who keep their own copy: uncharged, windowed on "
        "the publication date so an incremental pull is complete, and joinable onto the "
        "rest of ORTEX on ``ortexCid``.",
        (
            ("from_date", "query", True, "DateLike", "date", False, None, None, 38),
            ("region", "query", False, "str", "string", False, None, "US", 288),
            ("market", "query", False, "str", "string", False, None, None, 73),
            ("to_date", "query", False, "DateLike", "date", False, None, None, 27),
            ("series", "query", False, "str", "string", False, None, None, 143),
            ("source", "query", False, "str", "string", False, None, None, 201),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "bulk", "altdata"),
        "transit_ridership_published",
    ),
    (
        "enterprise_bulk_altdata_transit_ridership_retrieve",
        "GET",
        "/api/v11/enterprise/bulk/altdata/transit_ridership/",
        "enterprise",
        "Public transport passenger journeys by operator: snapshot.",
        "Public transport passenger journeys by operator, for every covered company in a "
        "region, as it was known on one date. One request replaces a per-ticker fan-out "
        "over the Transit Ridership dataset: each row is one company's latest published "
        "reading of one series for one entity it is reported under (a marque, a trial, a "
        "plant - named in ``entityRef``), with its ORTEX company id beside it. A company "
        "reported under several entities has one row per entity.\n"
        "\n"
        "Built for enterprise consumers: uncharged, and every row joins onto the rest of "
        "ORTEX on ``ortexCid``.",
        (
            ("region", "query", False, "str", "string", False, None, "US", 288),
            ("market", "query", False, "str", "string", False, None, None, 73),
            ("date", "query", False, "DateLike", "date", False, None, None, 276),
            ("series", "query", False, "str", "string", False, None, None, 143),
            ("source", "query", False, "str", "string", False, None, None, 201),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "bulk", "altdata"),
        "transit_ridership",
    ),
    (
        "enterprise_bulk_altdata_vehicle_registrations_published_retrieve",
        "GET",
        "/api/v11/enterprise/bulk/altdata/vehicle_registrations_published/",
        "enterprise",
        "New vehicle registrations: releases.",
        "New vehicle registrations, as a feed: every reading in the Vehicle Registrations"
        " dataset published in a date window, for every covered company in a region. Each"
        " row is one reading of one series for one entity a company is reported under "
        "(named in ``entityRef``), with its ORTEX company id beside it.\n"
        "\n"
        "Built for enterprise consumers who keep their own copy: uncharged, windowed on "
        "the publication date so an incremental pull is complete, and joinable onto the "
        "rest of ORTEX on ``ortexCid``.",
        (
            ("from_date", "query", True, "DateLike", "date", False, None, None, 38),
            ("region", "query", False, "str", "string", False, None, "US", 288),
            ("market", "query", False, "str", "string", False, None, None, 59),
            ("to_date", "query", False, "DateLike", "date", False, None, None, 27),
            ("series", "query", False, "str", "string", False, None, None, 99),
            ("source", "query", False, "str", "string", False, None, None, 164),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "bulk", "altdata"),
        "vehicle_registrations_published",
    ),
    (
        "enterprise_bulk_altdata_vehicle_registrations_retrieve",
        "GET",
        "/api/v11/enterprise/bulk/altdata/vehicle_registrations/",
        "enterprise",
        "New vehicle registrations: snapshot.",
        "New vehicle registrations, for every covered company in a region, as it was "
        "known on one date. One request replaces a per-ticker fan-out over the Vehicle "
        "Registrations dataset: each row is one company's latest published reading of one"
        " series for one entity it is reported under (a marque, a trial, a plant - named "
        "in ``entityRef``), with its ORTEX company id beside it. A company reported under"
        " several entities has one row per entity.\n"
        "\n"
        "Built for enterprise consumers: uncharged, and every row joins onto the rest of "
        "ORTEX on ``ortexCid``.",
        (
            ("region", "query", False, "str", "string", False, None, "US", 288),
            ("market", "query", False, "str", "string", False, None, None, 59),
            ("date", "query", False, "DateLike", "date", False, None, None, 276),
            ("series", "query", False, "str", "string", False, None, None, 99),
            ("source", "query", False, "str", "string", False, None, None, 164),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "bulk", "altdata"),
        "vehicle_registrations",
    ),
    (
        "enterprise_bulk_altdata_vehicle_safety_published_retrieve",
        "GET",
        "/api/v11/enterprise/bulk/altdata/vehicle_safety_published/",
        "enterprise",
        "Vehicle safety complaints, recalls and investigations: releases.",
        "Vehicle safety complaints, recalls and investigations, as a feed: every reading "
        "in the Vehicle Safety dataset published in a date window, for every covered "
        "company in a region. Each row is one reading of one series for one entity a "
        "company is reported under (named in ``entityRef``), with its ORTEX company id "
        "beside it.\n"
        "\n"
        "Built for enterprise consumers who keep their own copy: uncharged, windowed on "
        "the publication date so an incremental pull is complete, and joinable onto the "
        "rest of ORTEX on ``ortexCid``.",
        (
            ("from_date", "query", True, "DateLike", "date", False, None, None, 38),
            ("region", "query", False, "str", "string", False, None, "US", 288),
            ("market", "query", False, "str", "string", False, None, None, 86),
            ("to_date", "query", False, "DateLike", "date", False, None, None, 27),
            ("series", "query", False, "str", "string", False, None, None, 106),
            ("source", "query", False, "str", "string", False, None, None, 206),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "bulk", "altdata"),
        "vehicle_safety_published",
    ),
    (
        "enterprise_bulk_altdata_vehicle_safety_retrieve",
        "GET",
        "/api/v11/enterprise/bulk/altdata/vehicle_safety/",
        "enterprise",
        "Vehicle safety complaints, recalls and investigations: snapshot.",
        "Vehicle safety complaints, recalls and investigations, for every covered company"
        " in a region, as it was known on one date. One request replaces a per-ticker "
        "fan-out over the Vehicle Safety dataset: each row is one company's latest "
        "published reading of one series for one entity it is reported under (a marque, a"
        " trial, a plant - named in ``entityRef``), with its ORTEX company id beside it. "
        "A company reported under several entities has one row per entity.\n"
        "\n"
        "Built for enterprise consumers: uncharged, and every row joins onto the rest of "
        "ORTEX on ``ortexCid``.",
        (
            ("region", "query", False, "str", "string", False, None, "US", 288),
            ("market", "query", False, "str", "string", False, None, None, 86),
            ("date", "query", False, "DateLike", "date", False, None, None, 276),
            ("series", "query", False, "str", "string", False, None, None, 106),
            ("source", "query", False, "str", "string", False, None, None, 206),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "bulk", "altdata"),
        "vehicle_safety",
    ),
    (
        "enterprise_bulk_availability_retrieve",
        "GET",
        "/api/v11/enterprise/bulk/short/availability/",
        "enterprise",
        "Availability.",
        "Region-wide short-availability snapshot for a single date. One request returns, "
        "for every covered instrument in the requested region, how many shares are still "
        "available to borrow for short selling (shares already on loan are excluded) - "
        "helping you assess market liquidity and borrowing pressure at scale.\n"
        "\n"
        "Built for enterprise consumers: a single call replaces a per-ticker fan-out, the"
        " response is uncharged (no credits), and every row carries the full instrument-"
        "identity block so it can be joined straight onto your own security master.",
        (
            ("region", "query", False, "str", "string", False, None, "US", 288),
            ("date", "query", False, "DateLike", "date", False, None, None, 276),
            ("split_adjusted", "query", False, "bool", "boolean", False, None, True, 284),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "bulk", "short"),
        "availability",
    ),
    (
        "enterprise_bulk_bonds_short_interest_retrieve",
        "GET",
        "/api/v11/enterprise/bulk/bonds/short_interest/",
        "enterprise",
        "Bond short interest.",
        "Estimated short interest for every bond with securities lending on one date: one"
        " row per bond, keyed on ortexBid and tied to the issuer's ortexCid where ORTEX "
        "covers its shares.\n"
        "\n"
        "Bond short interest at ORTEX is an estimate: the face value of a bond on loan as"
        " a share of the amount issued, from the daily securities lending data ORTEX "
        "receives. It is not modeled like our equity short interest estimate. No "
        "regulator publishes bond short interest to calibrate a model against: FINRA "
        "short interest covers equities only, and TRACE reports trades, not positions. "
        "Bond borrowing also finances dealer inventory, so the estimate overstates "
        "outright short positions. Read isSpecial beside it.\n"
        "\n"
        "region selects on the issuer's country, as on the bond reference endpoint; "
        "ortex_cid keeps one company's bonds and those of subsidiaries rolled up to it "
        "(parentOrtexCid). date defaults to the latest lending file date; history starts "
        "on 2012-01-03.\n"
        "\n"
        "This is a bond dataset, separate from the equity short interest endpoints: the "
        "figures here are never part of an equity short interest estimate, and the equity"
        " estimates are never derived from them.",
        (
            ("region", "query", False, "str", "string", False, None, "US", 288),
            ("date", "query", False, "DateLike", "date", False, None, None, 276),
            ("ortex_cid", "query", False, "int", "integer", False, None, None, 250),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "bulk", "bonds"),
        "short_interest",
    ),
    (
        "enterprise_bulk_closing_prices_retrieve",
        "GET",
        "/api/v11/enterprise/bulk/reference/closing_prices/",
        "enterprise",
        "Closing Prices.",
        "Region-wide closing prices for a single date. One request returns the open, "
        "high, low, close and volume of every covered listing in the requested region, "
        "each carrying the full instrument-identity block so it joins straight onto your "
        "own security master.\n"
        "\n"
        "Each listing reports its last trading day on or before the requested date, "
        "looking back up to a week, and the row's date says which day that was - so a "
        "listing that did not trade on the date (a local holiday, a halt) is still "
        "present, and visibly so.\n"
        "\n"
        "The universe is point-in-time: a historical date includes the listings that have"
        " been delisted since, so a backtest is not limited to today's survivors. Their "
        "identifiers are the listing's last recorded ones, and the ISIN is null where the"
        " security no longer has an active one.\n"
        "\n"
        "Prices and volume are restated into today's terms by default, so a price from "
        "before a split is directly comparable with a current one. Pass "
        "split_adjusted=false to receive them as they actually traded on the day.",
        (
            ("region", "query", False, "str", "string", False, None, "US", 288),
            ("date", "query", False, "DateLike", "date", False, None, None, 276),
            ("split_adjusted", "query", False, "bool", "boolean", False, None, True, 284),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "bulk", "reference"),
        "closing_prices",
    ),
    (
        "enterprise_bulk_ctb_retrieve",
        "GET",
        "/api/v11/enterprise/bulk/short/ctb/",
        "enterprise",
        "CTB.",
        "Region-wide cost-to-borrow snapshot for a single date. One request returns the "
        "cost to borrow for every covered instrument in the requested region - both the "
        "all-loans and new-loans rates in every row - giving a clear view of the "
        "security-lending fees associated with short selling across the market.\n"
        "\n"
        "Built for enterprise consumers: a single call replaces a per-ticker fan-out, the"
        " response is uncharged (no credits), and every row carries the full instrument-"
        "identity block so it can be joined straight onto your own security master.\n"
        "\n"
        "Either rate (``costToBorrowAll``, ``costToBorrowNew``) can be ``null`` on a date"
        " the other is available for.",
        (
            ("region", "query", False, "str", "string", False, None, "US", 288),
            ("date", "query", False, "DateLike", "date", False, None, None, 276),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "bulk", "short"),
        "ctb",
    ),
    (
        "enterprise_bulk_dividends_forecast_vintage_retrieve",
        "GET",
        "/api/v11/enterprise/bulk/dividends/forecast_vintage/",
        "enterprise",
        "Dividend forecast vintage.",
        "One complete forecast vintage: every ORTEX dividend forecast, for every listing "
        "in the requested region, as the forecast run on or before the requested date "
        "made it. Use it to rebuild what the forecasts said on a past date, for research "
        "or back-testing, without the later revisions.\n"
        "\n"
        "An ORTEX dividend forecast is our expectation for one future dividend of one "
        "listing: when it will be declared, its ex-date, record date and pay date, and "
        "how much it will be. ORTEX forecasts every dividend-paying listing it covers and"
        " updates the forecasts every day from the listing's own payment history, its "
        "reported results and the market it trades in. Once the company declares the "
        "dividend, the row shows the declared amount, and the forecast it replaced in "
        "forecastBeforeDeclaration.",
        (
            ("region", "query", False, "str", "string", False, None, "US", 288),
            ("date", "query", False, "DateLike", "date", False, None, None, 276),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "bulk", "dividends"),
        "forecast_vintage",
    ),
    (
        "enterprise_bulk_dtc_retrieve",
        "GET",
        "/api/v11/enterprise/bulk/short/dtc/",
        "enterprise",
        "Days to Cover.",
        "Region-wide days-to-cover snapshot for a single date. Days to Cover (DTC) "
        "estimates how many trading days it would take, based on average daily volume, "
        "for all short positions to be covered (i.e., bought back).\n"
        "\n"
        "Built for enterprise consumers: a single call replaces a per-ticker fan-out, the"
        " response is uncharged (no credits), and every row carries the full instrument-"
        "identity block so it can be joined straight onto your own security master.",
        (
            ("region", "query", False, "str", "string", False, None, "US", 288),
            ("date", "query", False, "DateLike", "date", False, None, None, 276),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "bulk", "short"),
        "dtc",
    ),
    (
        "enterprise_bulk_esma_positions_retrieve",
        "GET",
        "/api/v11/enterprise/bulk/short/esma_positions/",
        "enterprise",
        "ESMA positions.",
        "Region-wide disclosed short positions: every position open on a single date "
        "across the requested region, one row per holder per listing.\n"
        "\n"
        "Under the European short-selling regime, a holder whose net short position in a "
        "company reaches 0.5% of its issued share capital must disclose it publicly, and "
        "disclose again at every 0.1% step until it falls back below 0.5%. These are "
        "those public disclosures, one row per holder per position - disclosed figures, "
        "not a model, and not the ORTEX short-interest estimate.\n"
        "\n"
        "Positions below the 0.5% threshold are never disclosed, so the sum of these "
        "positions is a floor on the short interest in a stock, not the total.\n"
        "\n"
        "Since 13 July 2026 the UK regulator publishes a single aggregated net short "
        "position per issuer instead of per-holder positions; UK listings therefore show "
        'one "All Holders (Aggregate)" position.',
        (
            ("region", "query", False, "str", "string", False, None, "US", 288),
            ("date", "query", False, "DateLike", "date", False, None, None, 276),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "bulk", "short"),
        "esma_positions",
    ),
    (
        "enterprise_bulk_free_float_retrieve",
        "GET",
        "/api/v11/enterprise/bulk/reference/free_float/",
        "enterprise",
        "Free Float.",
        "Region-wide share capital for a single date. One request returns, for every "
        "covered listing in the requested region, the total shares outstanding alongside "
        "the portion that trades freely - so you can size positions and compute float-"
        "based ratios across a whole market without a per-ticker fan-out.\n"
        "\n"
        "Share counts are reported as they stood on the snapshot date, not restated for "
        "later splits, so a row is on the same basis as the per-stock free-float endpoint"
        " called with split_adjusted=false. The figures can still differ slightly: this "
        "snapshot is built from the daily short-interest dataset's float source, the per-"
        "stock series from ORTEX's change-point float history.\n"
        "\n"
        "Built for enterprise consumers: the response is uncharged (no credits), and "
        "every row carries the full instrument-identity block so it can be joined "
        "straight onto your own security master.",
        (
            ("region", "query", False, "str", "string", False, None, "US", 288),
            ("date", "query", False, "DateLike", "date", False, None, None, 276),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "bulk", "reference"),
        "free_float",
    ),
    (
        "enterprise_bulk_ftd_retrieve",
        "GET",
        "/api/v11/enterprise/bulk/short/ftd/",
        "enterprise",
        "Fails to Deliver.",
        "Fails to deliver (FTDs) are shares sold that the seller did not deliver to the "
        "buyer by the settlement date. The SEC publishes them for US-listed securities "
        "twice a month, roughly two weeks after each half-month closes, back to 2004. "
        "Persistent or rising fails can point to settlement stress, hard-to-borrow stock "
        "or aggressive short selling.\n"
        "\n"
        "One request returns every US listing for a single settlement date, each carrying"
        " the full instrument-identity block.\n"
        "\n"
        "A snapshot reports the latest settlement date that was published on or before "
        "the requested date (today if omitted), and every row's date says which "
        "settlement date that is. Shares and price are split-adjusted to today's terms by"
        " default; pass split_adjusted=false for them as reported.\n"
        "\n"
        "Inside the period the SEC files cover, a trading day with no reported fails is "
        "returned as zero, because the files list every security with reportable fails. "
        "Outside that period nothing is returned. Before 16 September 2008 the SEC "
        "reported only fails of 10,000 shares or more, so a zero before then means below "
        "that threshold.\n"
        "\n"
        "The universe is point in time: a historical date includes listings delisted "
        "since.\n"
        "\n"
        "US listings only: region=US and region=ALL return the same rows, and any region "
        "without US listings is rejected with a message saying so.",
        (
            ("region", "query", False, "str", "string", False, None, "US", 288),
            ("date", "query", False, "DateLike", "date", False, None, None, 276),
            ("split_adjusted", "query", False, "bool", "boolean", False, None, True, 284),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "bulk", "short"),
        "ftd",
    ),
    (
        "enterprise_bulk_market_cap_retrieve",
        "GET",
        "/api/v11/enterprise/bulk/reference/market_cap/",
        "enterprise",
        "Market Cap.",
        "Region-wide market capitalization for a single date. One request returns the "
        "total market value of every covered listing in the requested region, in its own "
        "trading currency and, where an exchange rate is available, in US dollars - so a "
        "whole market can be ranked or bucketed by size on one scale.\n"
        "\n"
        "Each listing reports its latest market cap on or before the snapshot date, "
        "however old: a listing whose market cap has not been updated recently still "
        "appears, with that last value (the same behavior as v1). Built for enterprise "
        "consumers: the response is uncharged (no credits), and every row carries the "
        "full instrument-identity block so it can be joined straight onto your own "
        "security master.",
        (
            ("region", "query", False, "str", "string", False, None, "US", 288),
            ("date", "query", False, "DateLike", "date", False, None, None, 276),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "bulk", "reference"),
        "market_cap",
    ),
    (
        "enterprise_bulk_official_short_interest_retrieve",
        "GET",
        "/api/v11/enterprise/bulk/short/official_short_interest/",
        "enterprise",
        "Official short interest.",
        "Region-wide official short interest: the most recent official report for every "
        "listing in the requested region, as of a single date.\n"
        "\n"
        "Official short interest is the short position reported by the exchange or "
        "regulator for a settlement date - FINRA in the United States, and the equivalent"
        " official feeds for Canada, Australia and Hong Kong. It is a disclosed figure, "
        "not a model.\n"
        "\n"
        "It is not the ORTEX short-interest estimate served by the Short Interest "
        "endpoint. The estimate is daily and current; the official figure is published "
        "only on the market's reporting schedule (twice a month in the United States and "
        "Canada) and reaches the public roughly a week or more after the settlement date "
        "it describes. The two routinely differ, and a gap between them is information, "
        "not an error.",
        (
            ("region", "query", False, "str", "string", False, None, "US", 288),
            ("date", "query", False, "DateLike", "date", False, None, None, 276),
            ("split_adjusted", "query", False, "bool", "boolean", False, None, True, 284),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "bulk", "short"),
        "official_short_interest",
    ),
    (
        "enterprise_bulk_short_interest_retrieve",
        "GET",
        "/api/v11/enterprise/bulk/short/short_interest/",
        "enterprise",
        "Short interest.",
        "Region-wide short-interest snapshot for a single date. One request returns the "
        "short-interest estimate for every covered instrument in the requested region.\n"
        "\n"
        "Built for enterprise consumers: a single call replaces a per-ticker fan-out, the"
        " response is uncharged (no credits), and every row carries the full instrument-"
        "identity block so it can be joined straight onto your own security master.",
        (
            ("region", "query", False, "str", "string", False, None, "US", 288),
            ("date", "query", False, "DateLike", "date", False, None, None, 276),
            ("split_adjusted", "query", False, "bool", "boolean", False, None, True, 284),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "bulk", "short"),
        "short_interest",
    ),
    (
        "enterprise_bulk_short_score_retrieve",
        "GET",
        "/api/v11/enterprise/bulk/short/short_score/",
        "enterprise",
        "Short score.",
        "Region-wide short-score snapshot for a single date. One request returns ORTEX's "
        "proprietary composite short score (0-100) for every covered instrument in the "
        "requested region, indicating the relative intensity of short-selling pressure "
        "across the market.\n"
        "\n"
        "Built for enterprise consumers: a single call replaces a per-ticker fan-out, the"
        " response is uncharged (no credits), and every row carries the full instrument-"
        "identity block so it can be joined straight onto your own security master.",
        (
            ("region", "query", False, "str", "string", False, None, "US", 288),
            ("date", "query", False, "DateLike", "date", False, None, None, 276),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "bulk", "short"),
        "short_score",
    ),
    (
        "enterprise_bulk_threshold_list_retrieve",
        "GET",
        "/api/v11/enterprise/bulk/short/threshold_list/",
        "enterprise",
        "Reg SHO Threshold List.",
        "A security goes on a Reg SHO threshold list when fails to deliver in it stay "
        "large (at least 10,000 shares and 0.5% of shares outstanding) for five "
        "consecutive settlement days. US venues publish their lists every trading "
        "evening. A long stay on the list signals persistent settlement stress, and after"
        " 13 consecutive settlement days Reg SHO requires brokers to close out the fails."
        "\n"
        "\n"
        "One request returns every US listing for a single list date, each carrying the "
        "full instrument-identity block.\n"
        "\n"
        "A snapshot reports the latest list dated on or before the requested date (today "
        "if omitted), and every row's date says which list that is.\n"
        "\n"
        "Consecutive days counts the list dates in a row, up to and including this one, "
        "that the listing was on the list, including days before your window. It is zero "
        "when the listing is off the list.\n"
        "\n"
        "The universe is point in time: a historical date includes listings delisted "
        "since.\n"
        "\n"
        "US listings only: region=US and region=ALL return the same rows, and any region "
        "without US listings is rejected with a message saying so.",
        (
            ("region", "query", False, "str", "string", False, None, "US", 288),
            ("date", "query", False, "DateLike", "date", False, None, None, 276),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "bulk", "short"),
        "threshold_list",
    ),
    (
        "enterprise_buybacks_retrieve",
        "GET",
        "/api/v11/enterprise/bulk/buybacks/executions/",
        "enterprise",
        "Buybacks.",
        "Region-wide executed share buybacks over a period-date window. One request "
        "returns every filed quarter of repurchase activity, for every listing in the "
        "requested region, whose fiscal quarter ends inside the window - the same rows "
        "the single-stock buybacks endpoint serves, without a per-ticker fan-out.\n"
        "\n"
        "This API returns what a company actually spent repurchasing its own stock, per "
        "fiscal quarter, together with the number of shares repurchased and how much "
        "repurchase authorization remains. Figures are read from the company's own "
        "filings.\n"
        "\n"
        "This is executed activity, not an announcement. A buyback authorization is a "
        "statement of intent, and a large share of announced programmes are never fully "
        "executed, so a company with a large announced programme may appear here with "
        "little or no spend. Announced programmes are served by the Corporate Actions "
        "events endpoint.\n"
        "\n"
        "Built for enterprise consumers: the response is uncharged (no credits), and "
        "every row carries the full instrument-identity block so it can be joined "
        "straight onto your own security master.",
        (
            ("from_date", "query", True, "DateLike", "date", False, None, None, 38),
            ("region", "query", False, "str", "string", False, None, "US", 288),
            ("to_date", "query", False, "DateLike", "date", False, None, None, 27),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "bulk", "buybacks"),
        "executions",
    ),
    (
        "enterprise_constituents_retrieve",
        "GET",
        "/api/v11/enterprise/bulk/reference/constituents/",
        "enterprise",
        "Constituents.",
        "Every listing in a region on a single date, with the full instrument-identity "
        "block.\n"
        "\n"
        "Built for enterprise consumers: one call gives the universe a region request "
        "covers, the response is uncharged (no credits), and every row can be joined "
        "straight onto your own security master.",
        (
            ("region", "query", False, "str", "string", False, None, "US", 288),
            ("date", "query", False, "DateLike", "date", False, None, None, 276),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "bulk", "reference"),
        "constituents",
    ),
    (
        "enterprise_corporate_actions_retrieve",
        "GET",
        "/api/v11/enterprise/bulk/corporate_actions/events/",
        "enterprise",
        "Corporate actions.",
        "Region-wide corporate-action events over a date window. One request returns the "
        "typed corporate-action feed - splits, dividends, M&A deals, spin-offs, buyback "
        "programs, index constituent changes and lock-up expiries - for every listing in "
        "the requested region, the same rows the single-stock corporate actions endpoint "
        "serves, without the deal roles and counterparties.\n"
        "\n"
        "Built for enterprise consumers: the response is uncharged (no credits), and "
        "every row carries the full instrument-identity block so it can be joined "
        "straight onto your own security master.",
        (
            ("from_date", "query", True, "DateLike", "date", False, None, None, 38),
            ("region", "query", False, "str", "string", False, None, "US", 288),
            ("to_date", "query", False, "DateLike", "date", False, None, None, 27),
            ("types", "query", False, "str", "string", False, None, None, 7),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "bulk", "corporate_actions"),
        "events",
    ),
    (
        "enterprise_dividends_declarations_retrieve",
        "GET",
        "/api/v11/enterprise/bulk/dividends/declarations/",
        "enterprise",
        "Dividend declarations.",
        "Dividend declarations as companies announce them, for every listing in the "
        "requested region, announced inside the window. Every row is one declaration from"
        " one source document: the same dividend usually arrives more than once (a US "
        "company's SEC filing, then the listing venue's file, then S&P Capital IQ), and "
        "each arrival is its own row, so you can see which source published it first. "
        "Join rows on the ORTEX ids and the ex-date to group the arrivals of one "
        "dividend.\n"
        "\n"
        "Built for enterprise consumers: the response is uncharged, and every row carries"
        " the full instrument identity block.",
        (
            ("from_date", "query", True, "DateLike", "date", False, None, None, 38),
            ("region", "query", False, "str", "string", False, None, "US", 288),
            ("to_date", "query", False, "DateLike", "date", False, None, None, 27),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "bulk", "dividends"),
        "declarations",
    ),
    (
        "enterprise_dividends_forecasts_retrieve",
        "GET",
        "/api/v11/enterprise/bulk/dividends/forecasts/",
        "enterprise",
        "Dividend forecasts.",
        "An ORTEX dividend forecast is our expectation for one future dividend of one "
        "listing: when it will be declared, its ex-date, record date and pay date, and "
        "how much it will be. ORTEX forecasts every dividend-paying listing it covers and"
        " updates the forecasts every day from the listing's own payment history, its "
        "reported results and the market it trades in. Once the company declares the "
        "dividend, the row shows the declared amount, and the forecast it replaced in "
        "forecastBeforeDeclaration.\n"
        "\n"
        "This feed returns every current forecast, for every listing in the requested "
        "region, whose expected ex-date falls inside the window. Every row carries the "
        "full instrument identity block so it can be joined onto your own security "
        "master. The response is uncharged.",
        (
            ("from_date", "query", True, "DateLike", "date", False, None, None, 38),
            ("region", "query", False, "str", "string", False, None, "US", 288),
            ("to_date", "query", False, "DateLike", "date", False, None, None, 27),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "bulk", "dividends"),
        "forecasts",
    ),
    (
        "enterprise_dividends_index_points_expiries_retrieve",
        "GET",
        "/api/v11/enterprise/reference/dividends/index_points_expiries/",
        "enterprise",
        "Index dividend points by expiry.",
        "ORTEX index dividend points by futures expiry: one row per index and monthly "
        "expiry, the index dividends expected in the window in index points, with a range"
        " for the amounts and the ex-dates.\n"
        "\n"
        "The windows are the next four monthly futures expiries of the Hang Seng Index "
        "(HSI), the Hang Seng China Enterprises Index (HSCEI) and the Hang Seng TECH "
        "Index (HSTECH). An HKEX index future expires on the business day before the last"
        " business day of its month; a window counts the dividends going ex after the "
        "expiry before, up to and including its own expiry.\n"
        "\n"
        "Paid and declared dividends count in full in the window of their ex-date. An "
        "ORTEX forecast dividend is spread over the business days around its forecast ex-"
        "date, from the forecast's own date band (the range that held 80% of the method's"
        " past ex-dates) and date confidence (the share it hit exactly), and counts in "
        "each window at the probability that it goes ex there. A dividend D on a stock "
        "with index weight w and price P adds w x L x D / P points, L being the index "
        "level, on the date of the weights (the index's tracker fund holdings, refreshed "
        "quarterly).",
        (
            ("index_code", "query", False, "str", "string", False, None, None, 3),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "reference", "dividends"),
        "index_points_expiries",
    ),
    (
        "enterprise_dividends_index_points_expiry_constituents_retrieve",
        "GET",
        "/api/v11/enterprise/reference/dividends/index_points_expiry_constituents/",
        "enterprise",
        "Index dividend points by expiry: constituents.",
        "ORTEX index dividend points by futures expiry, per constituent: one row per "
        "index, monthly expiry and constituent with a dividend in the window, its "
        "dividend per share and what it adds in index points.\n"
        "\n"
        "The windows are the next four monthly futures expiries of the Hang Seng Index "
        "(HSI), the Hang Seng China Enterprises Index (HSCEI) and the Hang Seng TECH "
        "Index (HSTECH). An HKEX index future expires on the business day before the last"
        " business day of its month; a window counts the dividends going ex after the "
        "expiry before, up to and including its own expiry.\n"
        "\n"
        "Paid and declared dividends count in full in the window of their ex-date. An "
        "ORTEX forecast dividend is spread over the business days around its forecast ex-"
        "date, from the forecast's own date band (the range that held 80% of the method's"
        " past ex-dates) and date confidence (the share it hit exactly), and counts in "
        "each window at the probability that it goes ex there. A dividend D on a stock "
        "with index weight w and price P adds w x L x D / P points, L being the index "
        "level, on the date of the weights (the index's tracker fund holdings, refreshed "
        "quarterly).",
        (
            ("index_code", "query", False, "str", "string", False, None, None, 3),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "reference", "dividends"),
        "index_points_expiry_constituents",
    ),
    (
        "enterprise_dividends_index_points_retrieve",
        "GET",
        "/api/v11/enterprise/reference/dividends/index_points/",
        "enterprise",
        "Index dividend points.",
        "ORTEX index dividend points: the dividends the constituents of the main equity "
        "indices pay in a year, in index points, the unit the listed dividend futures "
        "trade in. One row per index and year: last year (closed), this year and next "
        "year.\n"
        "\n"
        "Each constituent's regular cash dividends with an ex-date in the period are "
        "counted at its index weight: a dividend D on a stock with weight w and price P "
        "adds w x L x D / P points, L being the index level, all on the date of the "
        "weights. Constituents and weights come from the index's tracker fund holdings, "
        "refreshed quarterly. Paid and declared dividends count at their amounts; the "
        "rest of the year is the ORTEX dividend forecast, with a range from its p10 to "
        "its p90.",
        (
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "reference", "dividends"),
        "index_points",
    ),
    (
        "enterprise_dividends_retrieve",
        "GET",
        "/api/v11/enterprise/bulk/dividends/history/",
        "enterprise",
        "Dividends.",
        "Region-wide dividend events over a date window. One request returns every "
        "dividend event, for every listing in the requested region, whose ex-date falls "
        "inside the window - the same rows the single-stock dividends endpoint serves, "
        "without a per-ticker fan-out.\n"
        "\n"
        "Built for enterprise consumers: the response is uncharged (no credits), and "
        "every row carries the full instrument-identity block so it can be joined "
        "straight onto your own security master. Announced future dividends are included.",
        (
            ("from_date", "query", True, "DateLike", "date", False, None, None, 38),
            ("region", "query", False, "str", "string", False, None, "US", 288),
            ("to_date", "query", False, "DateLike", "date", False, None, None, 27),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "bulk", "dividends"),
        "history",
    ),
    (
        "enterprise_dividends_scorecard_retrieve",
        "GET",
        "/api/v11/enterprise/reference/dividends/scorecard/",
        "enterprise",
        "Dividend forecast scorecard.",
        "The ORTEX dividend forecast scorecard: how accurate our dividend forecasts have "
        "been, by region, payment frequency and horizon. It is the same table the ORTEX "
        "Dividends pages publish.\n"
        "\n"
        "Every figure is computed from frozen forecasts, each dated before the company "
        "declared, compared with what it then declared. Frozen forecasts are never "
        "revised, so a published forecast cannot be improved after the fact; replayed "
        "forecasts, rebuilt afterwards for the years before the forecast service, are "
        "counted too (see Published and replayed forecasts). A forecast is matched to the"
        " first regular declaration for the same listing whose ex-date is within 31 days "
        "of the forecast ex-date and which was announced after the forecast was made; an "
        "event with nothing declared 60 days after its expected declaration date counts "
        "as an omission. Special payments are not scored.",
        (
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "reference", "dividends"),
        "scorecard",
    ),
    (
        "enterprise_estimates_analyst_actions_retrieve",
        "GET",
        "/api/v11/enterprise/bulk/estimates/analyst_actions/",
        "enterprise",
        "Analyst Actions.",
        "Individual analyst actions published by contributing brokers on US-listed "
        "stocks: upgrades, downgrades, initiations of coverage, reiterations and price-"
        "target changes, from the ORTEX analyst archive (history from February 2012).\n"
        "\n"
        "Each row is one action: when it was reported, the broker and analyst, the "
        "action, the rating before and after it (in the broker's own wording and as a buy"
        " / hold / sell bucket), and the price target before and after it with its "
        "currency.",
        (
            ("from_date", "query", True, "DateLike", "date", False, None, None, 38),
            ("region", "query", False, "str", "string", False, None, "US", 288),
            ("to_date", "query", False, "DateLike", "date", False, None, None, 27),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "bulk", "estimates"),
        "analyst_actions",
    ),
    (
        "enterprise_estimates_consensus_retrieve",
        "GET",
        "/api/v11/enterprise/bulk/estimates/consensus/",
        "enterprise",
        "Consensus estimates.",
        "Region-wide analyst consensus estimates for a single date. One request returns, "
        "for every covered instrument in the requested region, the consensus EPS, revenue"
        " and EBITDA for each open forecast period - up to four fiscal years, eight "
        "fiscal quarters and four calendar years ahead, and any period awaiting its "
        "results - as it stood on the snapshot date.\n"
        "\n"
        "Built for enterprise consumers: a single call replaces a per-ticker fan-out, the"
        " response is uncharged (no credits), and every row carries the full instrument-"
        "identity block so it can be joined straight onto your own security master.\n"
        "\n"
        "A response holds several rows per date, one per open forecast period - up to "
        "four fiscal years, eight fiscal quarters and four calendar years ahead, and any "
        "period that has ended but is not yet reported. Every row states its period on "
        "both the fiscal and the calendar basis, because the two disagree for most "
        "companies: the quarter ending 31 December 2026 is Apple's fiscal FY27 Q1 and "
        "Microsoft's fiscal FY27 Q2. Use the calendar columns to compare across companies"
        " and the fiscal ones to line up against a company's own reporting; the period "
        "end date is the unambiguous key either way.",
        (
            ("region", "query", False, "str", "string", False, None, "US", 288),
            ("date", "query", False, "DateLike", "date", False, None, None, 276),
            (
                "period_type",
                "query",
                False,
                "Literal['annual', 'calendar_year', 'quarterly']",
                "string",
                False,
                (
                    "annual",
                    "calendar_year",
                    "quarterly",
                ),
                None,
                290,
            ),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "bulk", "estimates"),
        "consensus",
    ),
    (
        "enterprise_estimates_reported_results_retrieve",
        "GET",
        "/api/v11/enterprise/bulk/estimates/reported_results/",
        "enterprise",
        "Reported results.",
        "Reported results for a whole region on one report date. One request returns, for"
        " every covered instrument in the region, each fiscal period whose results were "
        "published on the date, with its reported EPS, revenue and EBITDA and the time of"
        " publication.\n"
        "\n"
        "The figures are on the same basis as the Consensus Estimates endpoints (EPS "
        "normalized, not GAAP, and adjusted for later share splits). Built for enterprise"
        " consumers: a single call replaces a per-ticker fan-out, the response is "
        "uncharged, and every row carries the full instrument-identity block.",
        (
            ("region", "query", False, "str", "string", False, None, "US", 288),
            ("date", "query", False, "DateLike", "date", False, None, None, 276),
            (
                "period_type",
                "query",
                False,
                "Literal['annual', 'calendar_year', 'quarterly']",
                "string",
                False,
                (
                    "annual",
                    "calendar_year",
                    "quarterly",
                ),
                None,
                290,
            ),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "bulk", "estimates"),
        "reported_results",
    ),
    (
        "enterprise_etf_daily_retrieve",
        "GET",
        "/api/v11/enterprise/bulk/etf/daily/",
        "enterprise",
        "ETF daily figures.",
        "Every covered fund's net asset value, shares outstanding, net assets and daily "
        "flow for one date, sourced from the issuer or the listing exchange rather than a"
        " vendor feed. One request returns the whole region for the day.\n"
        "\n"
        "Built for the quant desk loading a daily table: a single call replaces a per-"
        "fund fan-out, the response is uncharged (no credits), every row carries the fund"
        " identity block, and the since parameter turns the endpoint into an incremental "
        "feed.\n"
        "\n"
        "Provenance is a column, not a footnote. Each figure says whether the issuer "
        "reported it, ORTEX derived it, or a vendor backfill supplied it, because a share"
        " count derived from rounded assets is a different quality of number from one the"
        " issuer published, and your aggregation may want to weight them differently.",
        (
            ("region", "query", False, "str", "string", False, None, "US", 288),
            ("date", "query", False, "DateLike", "date", False, None, None, 276),
            ("since", "query", False, "DateTimeLike", "datetime", False, None, None, 249),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "bulk", "etf"),
        "daily",
    ),
    (
        "enterprise_etf_flows_retrieve",
        "GET",
        "/api/v11/enterprise/bulk/etf/flows/",
        "enterprise",
        "ETF flows.",
        "The ETF money-flow aggregate: for every day in the window, the inflow, outflow, "
        "net flow, assets under management and fund count of each category within a "
        "classification group (asset class, geography, sector, size or strategy), for a "
        "region. This is the series the ORTEX money-flow page charts, served as rows.\n"
        "\n"
        "Built for dashboards and macro work: one call returns a whole window rather than"
        " one day, the response is uncharged (no credits), and every figure is in USD so "
        "groups and regions compare directly.\n"
        "\n"
        "A fund's daily flow is its NAV times the change in its shares outstanding, "
        "converted to USD on the day. Flows are summed per category over the share "
        "classes that carry the label; share-class assets are counted once, never "
        "alongside their parent fund. A day is written the morning after, and late-"
        "reporting funds keep landing for a day or two, so the most recent dates can "
        "still be filling in.",
        (
            ("from_date", "query", True, "DateLike", "date", False, None, None, 38),
            ("region", "query", False, "str", "string", False, None, "US", 288),
            ("to_date", "query", False, "DateLike", "date", False, None, None, 27),
            (
                "group",
                "query",
                False,
                "Literal['asset_class', 'geography', 'sector', 'size', 'strategy']",
                "string",
                False,
                (
                    "asset_class",
                    "geography",
                    "sector",
                    "size",
                    "strategy",
                ),
                None,
                263,
            ),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "bulk", "etf"),
        "flows",
    ),
    (
        "enterprise_etf_funds_retrieve",
        "GET",
        "/api/v11/enterprise/reference/etf/funds/",
        "enterprise",
        "ETF funds.",
        "The universe of exchange-traded products ORTEX sources directly from issuers and"
        " exchanges: one row per fund, or per share class of a fund, with its "
        "identifiers, issuer, listing, classification and lifecycle. This is the "
        "reference list the other ETF endpoints key on.\n"
        "\n"
        "Built for enterprise consumers: pull it weekly to refresh your fund master, join"
        " the daily and history endpoints on ortexFundId, and use updatedAt to diff "
        "against your last pull. The response is uncharged (no credits).\n"
        "\n"
        "A share class is not a fund. European issuers report assets at both levels, and "
        "summing both inflates every total, so a share class row carries shareClassOf "
        "naming its parent. When you aggregate, count share classes and skip rows that "
        "other rows point at.",
        (
            ("region", "query", False, "str", "string", False, None, "US", 288),
            ("country", "query", False, "str", "string", False, None, None, 47),
            ("active", "query", False, "bool", "boolean", False, None, None, 46),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "reference", "etf"),
        "funds",
    ),
    (
        "enterprise_etf_history_retrieve",
        "GET",
        "/api/v11/enterprise/stock/{namespace}/{identifier}/etf/history/",
        "enterprise",
        "ETF history.",
        "One fund's daily net asset value, shares outstanding, net assets and flow over a"
        " date window, sourced from the issuer or the listing exchange. The timeseries "
        "counterpart of the daily endpoint: a row here equals the daily row for the same "
        "fund and date.\n"
        "\n"
        "Built for analysts and charting: name the fund by exchange and ticker, or by "
        "ISIN, state the window, and get every day in it. The response is uncharged (no "
        "credits) and the envelope's instrument block says exactly which fund was "
        "resolved, with its ortexFundId and the ORTEX exchange symbol and MIC its listing"
        " venue maps to.",
        (
            ("namespace", "path", True, "str", "string", False, None, None, 281),
            ("identifier", "path", True, "str", "string", False, None, None, 277),
            ("from_date", "query", True, "DateLike", "date", False, None, None, 38),
            ("to_date", "query", False, "DateLike", "date", False, None, None, 27),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "stock", ("namespace", "identifier"), "etf"),
        "history",
    ),
    (
        "enterprise_etf_holders_retrieve",
        "GET",
        "/api/v11/enterprise/stock/{namespace}/{identifier}/etf/holders/",
        "enterprise",
        "ETF holders.",
        "Every exchange-traded fund position in a stock over a date window: one row per "
        "fund per holdings file that contains the stock, oldest date first, with each "
        "position as a percentage of the stock's shares outstanding.\n"
        "\n"
        "Rows are dated by the fund's own file, so funds that publish daily appear every "
        "day and a fund that publishes quarterly (SEC N-PORT) appears on its quarter "
        "ends. Only the file in force for each date is served. Uncharged.",
        (
            ("namespace", "path", True, "str", "string", False, None, None, 281),
            ("identifier", "path", True, "str", "string", False, None, None, 277),
            ("from_date", "query", True, "DateLike", "date", False, None, None, 40),
            ("to_date", "query", True, "DateLike", "date", False, None, None, 28),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "stock", ("namespace", "identifier"), "etf"),
        "holders",
    ),
    (
        "enterprise_etf_holdings_bulk_retrieve",
        "GET",
        "/api/v11/enterprise/bulk/etf/holdings/",
        "enterprise",
        "ETF holdings, region.",
        "Every exchange-traded fund's holdings in a region on a date: for each fund "
        "listed in the region, every line of its holdings file on the date, with the "
        "fund's identity on each row.\n"
        "\n"
        "Uncharged. ``date`` defaults to today, which serves each fund's latest file.",
        (
            ("region", "query", False, "str", "string", False, None, "US", 288),
            ("date", "query", False, "DateLike", "date", False, None, None, 276),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "bulk", "etf"),
        "holdings",
    ),
    (
        "enterprise_etf_holdings_changes_retrieve",
        "GET",
        "/api/v11/enterprise/stock/{namespace}/{identifier}/etf/holdings_changes/",
        "enterprise",
        "ETF holdings changes.",
        "What one exchange-traded fund changed between two dates: holdings added, "
        "removed, and holdings whose share count or weight moved, comparing the fund's "
        "holdings file on ``from_date`` with its file on ``to_date``. Largest weight "
        "change first. Uncharged.",
        (
            ("namespace", "path", True, "str", "string", False, None, None, 281),
            ("identifier", "path", True, "str", "string", False, None, None, 277),
            ("from_date", "query", True, "DateLike", "date", False, None, None, 38),
            ("to_date", "query", False, "DateLike", "date", False, None, None, 27),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "stock", ("namespace", "identifier"), "etf"),
        "holdings_changes",
    ),
    (
        "enterprise_etf_holdings_retrieve",
        "GET",
        "/api/v11/enterprise/stock/{namespace}/{identifier}/etf/holdings/",
        "enterprise",
        "ETF holdings.",
        "One exchange-traded fund's holdings over a date window: every line of every "
        "holdings file the fund published in it, oldest file first and largest weight "
        "first within a file, with the file's provenance.\n"
        "\n"
        "The response is uncharged, and the instrument block says which fund was "
        "resolved.",
        (
            ("namespace", "path", True, "str", "string", False, None, None, 281),
            ("identifier", "path", True, "str", "string", False, None, None, 277),
            ("from_date", "query", True, "DateLike", "date", False, None, None, 38),
            ("to_date", "query", False, "DateLike", "date", False, None, None, 27),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "stock", ("namespace", "identifier"), "etf"),
        "holdings",
    ),
    (
        "enterprise_etf_implied_demand_retrieve",
        "GET",
        "/api/v11/enterprise/bulk/etf/implied_demand/",
        "enterprise",
        "ETF implied demand.",
        "Flow-implied passive demand: the buying or selling of a stock that ETF creations"
        " and redemptions implied on each date. When an ETF creates units it buys its "
        "basket and when it redeems it sells it, so each fund's daily flow (NAV times the"
        " change in units, in USD) times the stock's weight in that fund, summed over "
        "every ETF holding the stock, is the passive demand for it that day, in USD, in "
        "shares, and as a share of average daily volume and of shares outstanding.\n"
        "\n"
        "Region-wide for one date: every stock with ETF flows on the date whose most "
        "liquid listing trades in the requested region, with the full instrument-identity"
        " block on every row. Uncharged.",
        (
            ("region", "query", False, "str", "string", False, None, "US", 288),
            ("date", "query", False, "DateLike", "date", False, None, None, 276),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "bulk", "etf"),
        "implied_demand",
    ),
    (
        "enterprise_events_earnings_retrieve",
        "GET",
        "/api/v11/enterprise/bulk/events/earnings/",
        "enterprise",
        "Earnings Calendar.",
        "Upcoming and recent earnings announcements for a region's listings, with the "
        "announcement time where the company has published one. Each row carries the full"
        " enterprise identity block of the listing it is reported against.",
        (
            ("from_date", "query", True, "DateLike", "date", False, None, None, 38),
            ("region", "query", False, "str", "string", False, None, "US", 288),
            ("to_date", "query", False, "DateLike", "date", False, None, None, 27),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "bulk", "events"),
        "earnings",
    ),
    (
        "enterprise_events_government_trades_retrieve",
        "GET",
        "/api/v11/enterprise/bulk/events/government_trades/",
        "enterprise",
        "US Government Trades.",
        "Public securities transactions disclosed by members of the US government: "
        "congressional STOCK Act filings by members of the House and Senate, executive-"
        "branch OGE Form 278-T periodic transaction reports filed by senior officials "
        "(cabinet members, agency heads and other presidential appointees), and federal "
        "judges' and justices' periodic transaction reports from the JEFS database.\n"
        "\n"
        "Each row identifies the stock, the official who filed, their party, chamber and "
        "branch, the committees they sit on, the transaction type and its disclosed "
        "dollar band, and when the transaction happened, was reported and became public.",
        (
            ("from_date", "query", True, "DateLike", "date", False, None, None, 38),
            ("region", "query", False, "str", "string", False, None, "US", 288),
            ("to_date", "query", False, "DateLike", "date", False, None, None, 27),
            ("party", "query", False, "str", "string", False, None, None, 267),
            ("chamber", "query", False, "str", "string", False, None, None, 266),
            ("branch", "query", False, "str", "string", False, None, None, 2),
            ("transaction_type", "query", False, "str", "string", False, None, None, 278),
            ("filer_name", "query", False, "str", "string", False, None, None, 48),
            ("committees", "query", False, "str", "string", False, None, None, 4),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "bulk", "events"),
        "government_trades",
    ),
    (
        "enterprise_historic_volatility_retrieve",
        "GET",
        "/api/v11/enterprise/bulk/volatility/historic/",
        "enterprise",
        "Historic Volatility.",
        "Region-wide historic volatility for a single date. One request returns how much "
        "every covered instrument in the requested region has actually been moving, "
        "across six trailing windows in every row. Historic volatility - also called "
        "realized volatility - is the annualized standard deviation of daily logarithmic "
        "returns, quoted in percent.\n"
        "\n"
        "Built for enterprise consumers: a single call replaces a per-ticker fan-out, the"
        " response is uncharged (no credits), and every row carries the full instrument-"
        "identity block so it can be joined straight onto your own security master.\n"
        "\n"
        "The 5- and 10-day windows react within days of a move and are the ones to "
        "compare against short-dated implied volatility; the longer windows say whether "
        "that reading is unusual for the stock. Because a 5-day window holds only five "
        "returns it is expected to be spiky - that responsiveness is the point of it, not"
        " noise in the data.",
        (
            ("region", "query", False, "str", "string", False, None, "US", 288),
            ("date", "query", False, "DateLike", "date", False, None, None, 276),
            ("adjust_for_split", "query", False, "bool", "boolean", False, None, True, 283),
            ("adjust_for_dividend", "query", False, "bool", "boolean", False, None, False, 282),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "bulk", "volatility"),
        "historic",
    ),
    (
        "enterprise_implied_volatility_retrieve",
        "GET",
        "/api/v11/enterprise/bulk/volatility/implied/",
        "enterprise",
        "Implied Volatility.",
        "Implied volatility and skew for every US-listed stock and ETF with listed "
        "options, on a single date.\n"
        "\n"
        "Built for enterprise consumers: a single call replaces a per-ticker fan-out, the"
        " response is uncharged (no credits), and every row carries the full instrument-"
        "identity block so it can be joined straight onto your own security master. "
        "``region=US`` and ``region=ALL`` return the same rows; a region without the US "
        "is rejected.\n"
        "\n"
        "Track what the options market expects a stock to do. Implied volatility is the "
        "volatility that, put into an option pricing model, reproduces the market price "
        "of the stock's listed options. It is annualized and quoted in percent, so it "
        "compares directly with historic (realized) volatility.\n"
        "\n"
        "Every row carries at-the-money implied volatility at three constant maturities "
        "(30, 60 and 90 calendar days) and four readings of the 30-day smile: the "
        "25-delta put and call volatilities, their difference (the 25-delta skew), and "
        "the volatility at strikes of 90% and 110% of the stock price.",
        (
            ("region", "query", False, "str", "string", False, None, "US", 288),
            ("date", "query", False, "DateLike", "date", False, None, None, 276),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "bulk", "volatility"),
        "implied",
    ),
    (
        "enterprise_index_rebalance_detail_retrieve",
        "GET",
        "/api/v11/enterprise/bulk/index_rebalance/detail/",
        "enterprise",
        "Forecasts.",
        "ORTEX's forecast of the constituent changes in upcoming index reviews and "
        "corporate actions: one row per security per review, for the indices you name, as"
        " of a forecast date.\n"
        "\n"
        "For each review of each requested index (reviews announced up to 30 days before "
        "date onward), the latest forecast on or before date is returned.\n"
        "\n"
        "A live forecast is frozen at the European open of its date. A change ORTEX makes"
        " to it later is a correction: served by default with its revision and "
        "correctedAt, while vintage=first returns every forecast as first published. A "
        "forecast that says a review has no change, or that the model withdrew an event, "
        "ends what is served for that review or event from its date: a date on such a "
        "forecast answers an empty result with emptyReason noChangeForecast, while "
        "noDataAvailableForInstrument means the date is before the index's forecast "
        "history.",
        (
            ("indices", "query", True, "str", "string", False, None, None, 5),
            ("date", "query", False, "DateLike", "date", False, None, None, 252),
            (
                "vintage",
                "query",
                False,
                "Literal['first', 'latest']",
                "string",
                False,
                (
                    "first",
                    "latest",
                ),
                "latest",
                291,
            ),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "bulk", "index_rebalance"),
        "detail",
    ),
    (
        "enterprise_index_rebalance_digest_retrieve",
        "GET",
        "/api/v11/enterprise/bulk/index_rebalance/digest/",
        "enterprise",
        "Weekly digest.",
        "The ORTEX weekly Index Rebalance digest: one article a week on the index reviews"
        " ahead, the largest expected flows, the names still in play, what changed over "
        "the week, and the changes announced in the week before. Written for a "
        "professional reader from ORTEX's own rebalance forecasts, the same figures the "
        "Index Rebalance overview and detail endpoints return.\n"
        "\n"
        "Issues are returned newest first. An issue appears once ORTEX has approved it, "
        "normally on the Monday of its week.",
        (
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "bulk", "index_rebalance"),
        "digest",
    ),
    (
        "enterprise_index_rebalance_index_list_retrieve",
        "GET",
        "/api/v11/enterprise/reference/index_rebalance/indices/",
        "enterprise",
        "Index list.",
        "The indices ORTEX forecasts rebalances for. Each `index` is a value the Index "
        "Rebalance overview and detail endpoints accept in their `indices` parameter. An "
        "index is listed when ORTEX publishes model forecasts for it: it joins the list "
        "with its first model forecast.",
        (
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "reference", "index_rebalance"),
        "indices",
    ),
    (
        "enterprise_index_rebalance_overview_retrieve",
        "GET",
        "/api/v11/enterprise/bulk/index_rebalance/overview/",
        "enterprise",
        "Overview.",
        "The upcoming index review events ORTEX forecasts: one row per index per "
        "scheduled review or off-cycle (corporate-action) event, with its calendar, the "
        "ETF assets tracking the index, and the index's classification.\n"
        "\n"
        "Every review and event the detail endpoint serves a forecast for today, still "
        "ahead of its effective date, is returned. This is a view of what is coming, "
        "regenerated as reviews pass, not a history.",
        (
            ("from_date", "query", True, "DateLike", "date", False, None, None, 26),
            ("to_date", "query", False, "DateLike", "date", False, None, None, 37),
            ("indices", "query", False, "str", "string", False, None, None, 6),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "bulk", "index_rebalance"),
        "overview",
    ),
    (
        "enterprise_indices_changes_retrieve",
        "GET",
        "/api/v11/enterprise/bulk/indices/changes/",
        "enterprise",
        "Index membership changes.",
        "The announced additions to and deletions from an index, with their effective and"
        " announcement dates, the review they belong to and the reason. Omit index for "
        "every index your key is entitled to.\n"
        "\n"
        "Poll it incrementally with since: feed back the largest updatedAt you have "
        "stored. A since pull also returns changes withdrawn from the history, with "
        "withdrawn true, so you can delete them.",
        (
            ("index", "query", False, "str", "string", False, None, None, 262),
            ("from_date", "query", False, "DateLike", "date", False, None, None, 19),
            ("to_date", "query", False, "DateLike", "date", False, None, None, 31),
            ("since", "query", False, "DateTimeLike", "datetime", False, None, None, 249),
            (
                "action",
                "query",
                False,
                "Literal['add', 'delete', 'initial']",
                "string",
                False,
                (
                    "add",
                    "delete",
                    "initial",
                ),
                None,
                53,
            ),
            (
                "date_basis",
                "query",
                False,
                "Literal['announced', 'effective']",
                "string",
                False,
                (
                    "announced",
                    "effective",
                ),
                "effective",
                286,
            ),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "bulk", "indices"),
        "changes",
    ),
    (
        "enterprise_indices_membership_coverage_retrieve",
        "GET",
        "/api/v11/enterprise/reference/indices/membership_coverage/",
        "enterprise",
        "Index membership coverage.",
        "The indices ORTEX holds an announced, point-in-time membership history for, with"
        " the dates the history covers and whether your key is entitled to each.\n"
        "\n"
        "Start here: every identifier listed is one the membership, changes and spells "
        "endpoints accept.",
        (
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "reference", "indices"),
        "membership_coverage",
    ),
    (
        "enterprise_indices_membership_retrieve",
        "GET",
        "/api/v11/enterprise/bulk/indices/membership/",
        "enterprise",
        "Index membership on a date.",
        "The members of an index on a date, from the provider's announced changes rather "
        "than from a tracking fund's holdings: daily-precise, and reaching back to the "
        "index's launch (the FTSE 100 from 1984, the FTSE 250 from 1992).\n"
        "\n"
        "A date before the history starts returns an empty page with emptyReason "
        "requestedRangeOutsideAvailableData, never today's members.",
        (
            ("index", "query", True, "str", "string", False, None, None, 261),
            ("date", "query", False, "DateLike", "date", False, None, None, 276),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "bulk", "indices"),
        "membership",
    ),
    (
        "enterprise_indices_spells_retrieve",
        "GET",
        "/api/v11/enterprise/bulk/indices/spells/",
        "enterprise",
        "Index membership periods.",
        "Every period a member spent in an index, one row per stint: a company that left "
        "and rejoined has two. Narrow it to the periods overlapping a window with "
        "from_date and to_date.",
        (
            ("index", "query", True, "str", "string", False, None, None, 261),
            ("from_date", "query", False, "DateLike", "date", False, None, None, 20),
            ("to_date", "query", False, "DateLike", "date", False, None, None, 32),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "bulk", "indices"),
        "spells",
    ),
    (
        "enterprise_insider_history_retrieve",
        "GET",
        "/api/v11/enterprise/bulk/insiders/insider_history/",
        "enterprise",
        "Insider history.",
        "The full US transaction history of one insider, newest first, across every "
        "company they are an insider of - the same rows as the retail insider history.\n"
        "\n"
        "Address the insider by their SEC CIK (exact - as returned by the insider "
        "transactions feed) or by name, in which case the most active matching insider is"
        " selected. EDGAR names read SURNAME FIRSTNAME (e.g. HUANG JEN HSUN). The "
        "response is uncharged (no credits).",
        (
            ("insider_cik", "query", False, "str", "string", False, None, None, 269),
            ("insider_name", "query", False, "str", "string", False, None, None, 42),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "bulk", "insiders"),
        "insider_history",
    ),
    (
        "enterprise_insider_transactions_retrieve",
        "GET",
        "/api/v11/enterprise/bulk/insiders/transactions/",
        "enterprise",
        "Insider transactions.",
        "Region-wide US insider transactions from SEC Form 3, 4 and 5 filings over a "
        "filed-date window - the same transaction lines as the insider transactions feed,"
        " restricted to issuers listed in the requested region.\n"
        "\n"
        "Built for enterprise consumers: the response is uncharged (no credits), and "
        "every row carries the full instrument-identity block of the issuer's listing, so"
        " it can be joined straight onto your own security master.",
        (
            ("from_date", "query", True, "DateLike", "date", False, None, None, 38),
            ("region", "query", False, "str", "string", False, None, "US", 288),
            ("to_date", "query", False, "DateLike", "date", False, None, None, 27),
            ("transaction_code", "query", False, "str", "string", False, None, None, 254),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "bulk", "insiders"),
        "transactions",
    ),
    (
        "enterprise_insiders_coverage_retrieve",
        "GET",
        "/api/v11/enterprise/reference/insiders/coverage/",
        "enterprise",
        "Insider coverage.",
        "What each official insider source publishes and how much of it ORTEX holds - the"
        " same profile as the retail coverage endpoint, to read before comparing two "
        "markets in the global insider transactions and holdings feeds.\n"
        "\n"
        "One row per source. The shares are measured on the last twelve months of rows. "
        "The 2iQ history appears as one source per market (2iq_<country>). The response "
        "is uncharged (no credits).",
        (
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "reference", "insiders"),
        "coverage",
    ),
    (
        "enterprise_insiders_form144_retrieve",
        "GET",
        "/api/v11/enterprise/bulk/insiders/form144/",
        "enterprise",
        "Form 144 proposed sales.",
        "SEC Form 144 notices of proposed sales on issuers listed in a region, over a "
        "filed-date window, newest filing first.\n"
        "\n"
        "The response is uncharged, and every row carries the full identity block of the "
        "issuer's listing, so it can be joined straight onto your own security master.",
        (
            ("from_date", "query", True, "DateLike", "date", False, None, None, 38),
            ("region", "query", False, "str", "string", False, None, "US", 288),
            ("to_date", "query", False, "DateLike", "date", False, None, None, 27),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "bulk", "insiders"),
        "form144",
    ),
    (
        "enterprise_insiders_global_transactions_retrieve",
        "GET",
        "/api/v11/enterprise/bulk/insiders/global_transactions/",
        "enterprise",
        "Global insider transactions.",
        "Insider transactions from official registers and exchanges in 35+ markets "
        "outside the United States and Canada, on the listings of a region over a date "
        "window - the same rows as the global insider transactions feed, with the "
        "enterprise identity block on every row.\n"
        "\n"
        "Built for enterprise consumers: the response is uncharged (no credits). The US "
        "Form 3/4/5 stream is the insider transactions feed.",
        (
            ("from_date", "query", True, "DateLike", "date", False, None, None, 38),
            ("region", "query", False, "str", "string", False, None, "US", 288),
            ("to_date", "query", False, "DateLike", "date", False, None, None, 27),
            ("transaction_type", "query", False, "str", "string", False, None, None, 49),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "bulk", "insiders"),
        "global_transactions",
    ),
    (
        "enterprise_insiders_holdings_retrieve",
        "GET",
        "/api/v11/enterprise/bulk/insiders/holdings/",
        "enterprise",
        "Insider holdings.",
        "Insider positions - what a director, officer or major holder holds in an issuer "
        "- on the listings of a region on one date, from the same official venues as the "
        "global insider transactions feed: each insider's latest stated position per "
        "issuer on or before date.\n"
        "\n"
        "Built for enterprise consumers: the response is uncharged (no credits), and "
        "every row carries the enterprise identity block of the issuer's listing.",
        (
            ("region", "query", False, "str", "string", False, None, "US", 287),
            ("date", "query", False, "DateLike", "date", False, None, None, 276),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "bulk", "insiders"),
        "holdings",
    ),
    (
        "enterprise_logos_token_create",
        "POST",
        "/api/v11/enterprise/logos/token/",
        "enterprise",
        "Logo and portrait token.",
        "Company logos and public-figure portraits, ready to drop into your own product. "
        "ORTEX maintains a curated, continuously refreshed library of logos for the "
        "companies in its universe and portraits for the people behind the filings - "
        "members of Congress, senior executives, judges, activist investors and corporate"
        " insiders - and serves them from a global edge network built for pages that "
        "render hundreds of them at once.\n"
        "\n"
        "This endpoint issues the token your pages use to load those images. Call it from"
        " your server with your enterprise API key, put the token on the image URLs your "
        "pages render, and every logo and portrait ORTEX holds is one tag away. Tokens "
        "live for up to an hour and are attributed to your account, so your key never "
        "leaves your server and nothing long-lived ever sits in a page.",
        (("ttl", "body", False, "int", "integer", False, None, None, 16),),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "logos", "token"),
        "create",
    ),
    (
        "enterprise_market_altdata_ai_compute_capacity_retrieve",
        "GET",
        "/api/v11/enterprise/market/altdata/ai_compute_capacity/",
        "enterprise",
        "AI compute capacity, full list: GPU clusters, chip sales and data centers.",
        "Who owns AI compute and how fast it is being built, as the research institute "
        "Epoch AI estimates it: the AI chips each designer sells per quarter in units, "
        "computing power and approximate dollars; the computing power of known GPU "
        "clusters per owner; and the power, computing power and capital cost of about a "
        "hundred of the largest AI data centers at each dated stage of their build-out.\n"
        "\n"
        "Computing power is stated in H100 equivalents, a chip's or a site's performance "
        "as a number of NVIDIA H100s, which is what makes NVIDIA's shipments comparable "
        "with Google's and Amazon's own chips.\n"
        "\n"
        "These are estimates, compiled from company statements, analyst reports, permits "
        "and satellite imagery, and revised without notice. No filing reports any of it. "
        "This is the full list; the per-instrument ai_compute_capacity endpoint serves a "
        "listed company's rows of it.",
        (
            ("from_date", "query", True, "DateLike", "date", False, None, None, 40),
            ("market", "query", False, "str", "string", False, None, None, 71),
            ("to_date", "query", False, "DateLike", "date", False, None, None, 27),
            ("series", "query", False, "str", "string", False, None, None, 102),
            ("source", "query", False, "str", "string", False, None, None, 193),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "market", "altdata"),
        "ai_compute_capacity",
    ),
    (
        "enterprise_market_altdata_air_traffic_retrieve",
        "GET",
        "/api/v11/enterprise/market/altdata/air_traffic/",
        "enterprise",
        "Market-wide air traffic and capacity.",
        "Japanese air traffic and capacity for the whole market: passengers carried, "
        "revenue passenger-kilometres, seat-kilometres and cargo on Japanese airlines, "
        "with domestic and international flying counted separately, from the Ministry of "
        "Land, Infrastructure, Transport and Tourism's monthly preliminary survey.\n"
        "\n"
        "It is the monthly read on the demand ANA and Japan Airlines are flying into, and"
        " on whether Japanese international capacity is keeping up with the traffic "
        "returning to it, about two months after the month closes and well before either "
        "group reports the quarter.\n"
        "\n"
        "The preliminary release aggregates every Japanese carrier and names none of "
        "them, which is why it is served here rather than on the per-instrument "
        "air_traffic endpoint alongside the regulators that do name airlines.\n"
        "\n"
        "Air passengers for the five European countries that report nothing to Eurostat's"
        " airport tables, from each national statistics office: Albania (INSTAT), Kosovo "
        "(the Kosovo Agency of Statistics, with arrivals, departures and flights at "
        "Prishtina), Moldova (the National Bureau of Statistics), Belarus (Belstat) and "
        "Ukraine (the State Statistics Service).",
        (
            ("from_date", "query", True, "DateLike", "date", False, None, None, 40),
            ("market", "query", False, "str", "string", False, None, None, 58),
            ("to_date", "query", False, "DateLike", "date", False, None, None, 27),
            ("series", "query", False, "str", "string", False, None, None, 89),
            ("source", "query", False, "str", "string", False, None, None, 169),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "market", "altdata"),
        "air_traffic",
    ),
    (
        "enterprise_market_altdata_alcohol_sales_retrieve",
        "GET",
        "/api/v11/enterprise/market/altdata/alcohol_sales/",
        "enterprise",
        "Restaurant and bar alcohol sales, Texas state totals.",
        "What every restaurant, bar, hotel and venue in Texas with a mixed beverage "
        "permit took in alcohol sales each month, in total: liquor, wine and beer "
        "receipts, the locations reporting, and same-location growth against the year "
        "before, summed from the returns filed with the Texas Comptroller.\n"
        "\n"
        "It is the market a Texas restaurant operator is measured against. An operator "
        "whose same-location growth is above the state's is taking share; one below it is"
        " losing it. The returns are due on the 20th of the following month, so the state"
        " figure for a month is public about three weeks after it ends.",
        (
            ("from_date", "query", True, "DateLike", "date", False, None, None, 40),
            ("market", "query", False, "str", "string", False, None, None, 84),
            ("to_date", "query", False, "DateLike", "date", False, None, None, 27),
            ("series", "query", False, "str", "string", False, None, None, 151),
            ("source", "query", False, "str", "string", False, None, None, 227),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "market", "altdata"),
        "alcohol_sales",
    ),
    (
        "enterprise_market_altdata_capital_expenditure_retrieve",
        "GET",
        "/api/v11/enterprise/market/altdata/capital_expenditure/",
        "enterprise",
        "Hyperscaler capital expenditure, five-company total.",
        "The combined quarterly capital expenditure of Microsoft, Alphabet, Amazon, Meta "
        "and Oracle: the headline figure of the AI build-out, summed from what each files"
        " with the SEC.\n"
        "\n"
        "It is the demand side of AI hardware. The five companies' spending on data "
        "centers and the chips inside them becomes the revenue of their suppliers one to "
        "two quarters later. The per-company figures behind the total are served by the "
        "per-instrument capital_expenditure endpoint.",
        (
            ("from_date", "query", True, "DateLike", "date", False, None, None, 40),
            ("market", "query", False, "str", "string", False, None, None, 86),
            ("to_date", "query", False, "DateLike", "date", False, None, None, 27),
            ("series", "query", False, "str", "string", False, None, None, 125),
            ("source", "query", False, "str", "string", False, None, None, 240),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "market", "altdata"),
        "capital_expenditure",
    ),
    (
        "enterprise_market_altdata_computing_cost_retrieve",
        "GET",
        "/api/v11/enterprise/market/altdata/computing_cost/",
        "enterprise",
        "Cloud compute rental prices, memory spot prices and chip billings.",
        "What it costs to rent a GPU, a CPU and a gigabyte of memory in the cloud, and "
        "what the chips behind them sell for. The ORTEX GPU, CPU and Arm CPU price "
        "indexes; every provider's own on-demand and spot price per GPU model; two "
        "independent GPU price datasets; DRAM and NAND flash spot prices per part; and "
        "worldwide semiconductor billings by region since 1986.\n"
        "\n"
        "GPU rental prices are the revenue line of the GPU clouds and the cost line of "
        "everyone training or serving a model. They set the payback period on an "
        "accelerator, and they turn before an earnings call says so: the price of an "
        "NVIDIA H100 hour fell through 2024 and 2025 and rose through 2026, and AWS cut "
        "its H100 instances by 44% on one day in June 2025.\n"
        "\n"
        "AWS, Azure and Oracle sell a GPU inside an instance, so their price per GPU "
        "carries the instance's CPUs and memory. ORTEX solves each provider's own vCPU "
        "and memory rates and prices them out, so the index compares a hyperscaler's GPU-"
        "hour with a GPU cloud's on the same basis. Both figures are served: "
        "``gpu_on_demand_index`` is GPU-only, ``gpu_on_demand_list_index`` is as listed.",
        (
            ("from_date", "query", True, "DateLike", "date", False, None, None, 40),
            ("market", "query", False, "str", "string", False, None, None, 71),
            ("to_date", "query", False, "DateLike", "date", False, None, None, 27),
            ("series", "query", False, "str", "string", False, None, None, 122),
            ("source", "query", False, "str", "string", False, None, None, 216),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "market", "altdata"),
        "computing_cost",
    ),
    (
        "enterprise_market_altdata_construction_spending_retrieve",
        "GET",
        "/api/v11/enterprise/market/altdata/construction_spending/",
        "enterprise",
        "Construction spending by type of construction.",
        "What is being spent on private construction in the United States each month, by "
        "what is being built, from the Census Bureau's Value of Construction Put in Place"
        " survey: housing, offices, data centers, warehouses, factories, power, health "
        "care and more, in millions of dollars at a seasonally adjusted annual rate.\n"
        "\n"
        "Data centers are a line of their own. The survey separates them from general "
        "office buildings, so the pace of data-center construction is a published monthly"
        " number: ``data_center`` beside ``office_general``, both inside ``office``.\n"
        "\n"
        "It is the only monthly dollar measure of the building cycles that drive "
        "equipment makers, contractors, building-products companies and the utilities "
        "that connect the sites, released about a month after the month ends and before "
        "those companies report the quarter.",
        (
            ("from_date", "query", True, "DateLike", "date", False, None, None, 40),
            ("market", "query", False, "str", "string", False, None, None, 86),
            ("to_date", "query", False, "DateLike", "date", False, None, None, 27),
            ("series", "query", False, "str", "string", False, None, None, 155),
            ("source", "query", False, "str", "string", False, None, None, 173),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "market", "altdata"),
        "construction_spending",
    ),
    (
        "enterprise_market_altdata_degree_days_retrieve",
        "GET",
        "/api/v11/enterprise/market/altdata/degree_days/",
        "enterprise",
        "US heating and cooling degree days by state and census region.",
        "How much heating and cooling the weather called for across the United States, "
        "every week and every month, from NOAA's Climate Prediction Center: heating and "
        "cooling degree days for each state, each of the nine census regions and the "
        "nation, weighted by where people live, with how far each was from normal and "
        "from a year earlier.\n"
        "\n"
        "Weather is the largest swing factor in a utility's or a gas distributor's "
        "quarter, and a week 40 heating degree days colder than normal is more gas burned"
        " and more power sold than the same week in an average year. The weekly summary "
        "appears the Monday after the week ends, so the quarter's weather is known before"
        " the quarter is.\n"
        "\n"
        "Weather rather than an activity index, which is why it is its own dataset rather"
        " than part of economic_output: a customer modelling gas demand asks for degree "
        "days by name.",
        (
            ("from_date", "query", True, "DateLike", "date", False, None, None, 40),
            ("market", "query", False, "str", "string", False, None, None, 86),
            ("to_date", "query", False, "DateLike", "date", False, None, None, 27),
            ("series", "query", False, "str", "string", False, None, None, 123),
            ("source", "query", False, "str", "string", False, None, None, 207),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "market", "altdata"),
        "degree_days",
    ),
    (
        "enterprise_market_altdata_drug_prices_retrieve",
        "GET",
        "/api/v11/enterprise/market/altdata/drug_prices/",
        "enterprise",
        "US generic drug price index.",
        "A weekly index of what US pharmacies pay for generic medicines, built by ORTEX "
        "from every generic product in the National Average Drug Acquisition Cost survey "
        "the Centers for Medicare & Medicaid Services publish: the chained index level, "
        "its week-on-week change, the median change across all manufacturers, how many "
        "prices rose and fell, and how brand prices moved alongside.\n"
        "\n"
        "This is the benchmark for generic price deflation. The US generic market "
        "typically loses a few percent a year; a flattening or rising index means "
        "shortages, exits and supplier consolidation are handing manufacturers pricing "
        "back, and that shows here before it reaches company guidance.\n"
        "\n"
        "The per-manufacturer readings from the same survey are served by the per-"
        "instrument drug_prices endpoint, so a company's own median change can be set "
        "against this index for the same week.",
        (
            ("from_date", "query", True, "DateLike", "date", False, None, None, 40),
            ("market", "query", False, "str", "string", False, None, None, 86),
            ("to_date", "query", False, "DateLike", "date", False, None, None, 27),
            ("series", "query", False, "str", "string", False, None, None, 121),
            ("source", "query", False, "str", "string", False, None, None, 180),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "market", "altdata"),
        "drug_prices",
    ),
    (
        "enterprise_market_altdata_economic_output_retrieve",
        "GET",
        "/api/v11/enterprise/market/altdata/economic_output/",
        "enterprise",
        "Economic output and retail sales.",
        "Industrial production for the euro area, the EU and seven member states, "
        "alongside the UK's monthly GDP index, manufacturing output and retail sales "
        "volume. The activity side of the macro picture, on the same row shape as the "
        "labour and inflation datasets.\n"
        "\n"
        "Industrial production is the series that tells you whether a manufacturer's "
        "order book is a company story or a cycle story, and the UK's monthly GDP index "
        "is one of the few genuinely monthly GDP measures any statistics office "
        "publishes.\n"
        "\n"
        "Retail sales volume is included because it is the demand-side counterpart: "
        "volumes rather than values, so it is not flattered by the inflation dataset next"
        " door.",
        (
            ("from_date", "query", True, "DateLike", "date", False, None, None, 40),
            ("market", "query", False, "str", "string", False, None, None, 69),
            ("to_date", "query", False, "DateLike", "date", False, None, None, 27),
            ("series", "query", False, "str", "string", False, None, None, 126),
            ("source", "query", False, "str", "string", False, None, None, 194),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "market", "altdata"),
        "economic_output",
    ),
    (
        "enterprise_market_altdata_electricity_sales_retrieve",
        "GET",
        "/api/v11/enterprise/market/altdata/electricity_sales/",
        "enterprise",
        "Retail electricity sales, customers and prices by US state.",
        "Retail electricity sold in each US state each month, with customer counts and "
        "the average price, for commercial, residential and industrial customers and in "
        "total, from the Energy Information Administration's monthly Form EIA-861M.\n"
        "\n"
        "Commercial sales by state are the closest thing to a monthly read on data-center"
        " load: a data center is a commercial customer, so a state whose commercial "
        "megawatt-hours are growing faster than its commercial customer count is adding "
        "large load. Virginia, Texas, Arizona, Georgia and Ohio are where that shows "
        "first, and it shows here about eight weeks after the month.\n"
        "\n"
        "The state figures are EIA's estimates for every seller in the state, not only "
        "the utilities it samples, so they are the denominator for a utility's share of "
        "its state and the load picture for the power producers that sell into it.",
        (
            ("from_date", "query", True, "DateLike", "date", False, None, None, 40),
            ("market", "query", False, "str", "string", False, None, None, 86),
            ("to_date", "query", False, "DateLike", "date", False, None, None, 27),
            ("series", "query", False, "str", "string", False, None, None, 105),
            ("source", "query", False, "str", "string", False, None, None, 190),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "market", "altdata"),
        "electricity_sales",
    ),
    (
        "enterprise_market_altdata_freight_capacity_retrieve",
        "GET",
        "/api/v11/enterprise/market/altdata/freight_capacity/",
        "enterprise",
        "US trucking capacity.",
        "US trucking capacity, monthly: how many motor carriers are active, how many went"
        " inactive, and the net change - from the Federal Motor Carrier Safety "
        "Administration's own registration data.\n"
        "\n"
        "Truckload is a capacity-cycle business, and capacity is exactly what this "
        "counts. Carriers leaving the market in size is the leading indicator of the rate"
        " cycle turning up; a surge of new registrations is the opposite. The listed "
        "truckers report the consequence a quarter or two later.\n"
        "\n"
        "Net carrier change is one of the cleanest sector-level signals in the alt-data "
        "catalogue, and it is a public registration file nobody had bothered to turn into"
        " a time series.",
        (
            ("from_date", "query", True, "DateLike", "date", False, None, None, 40),
            ("market", "query", False, "str", "string", False, None, None, 86),
            ("to_date", "query", False, "DateLike", "date", False, None, None, 27),
            ("series", "query", False, "str", "string", False, None, None, 100),
            ("source", "query", False, "str", "string", False, None, None, 198),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "market", "altdata"),
        "freight_capacity",
    ),
    (
        "enterprise_market_altdata_futures_positioning_retrieve",
        "GET",
        "/api/v11/enterprise/market/altdata/futures_positioning/",
        "enterprise",
        "Futures positioning by trader class (CFTC Commitments of Traders).",
        "The CFTC's Commitments of Traders: how many futures contracts each class of "
        "trader holds long and short in every US futures market, as of each Tuesday. "
        "Speculators and hedgers in the legacy report; producers, swap dealers and "
        "managed money in physical commodities; dealers, asset managers and leveraged "
        "funds in equity-index, rate and currency futures.\n"
        "\n"
        "It is the standard weekly read on positioning. A record net long among leveraged"
        " funds or managed money is a crowded trade, and the week it starts to shrink is "
        "usually the week the price turns. Equity-index and Treasury futures positioning "
        "says how funds are leaning before any 13F does.\n"
        "\n"
        "Each row is one futures market, identified by its CFTC contract market code "
        "(``13874A`` is the E-mini S&P 500, ``067651`` WTI crude, ``088691`` gold), with "
        "the market's name as the CFTC printed it that week.",
        (
            ("from_date", "query", True, "DateLike", "date", False, None, None, 40),
            ("market", "query", False, "str", "string", False, None, None, 86),
            ("to_date", "query", False, "DateLike", "date", False, None, None, 27),
            ("series", "query", False, "str", "string", False, None, None, 140),
            ("source", "query", False, "str", "string", False, None, None, 176),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "market", "altdata"),
        "futures_positioning",
    ),
    (
        "enterprise_market_altdata_gaming_revenue_retrieve",
        "GET",
        "/api/v11/enterprise/market/altdata/gaming_revenue/",
        "enterprise",
        "Macau gross gaming revenue and US state gaming totals.",
        "What whole gaming markets took from players, as their regulators print it, with "
        "no operator dimension: Macau's gross gaming revenue from the DICJ, and the "
        "statewide totals four US regulators publish for New Jersey, Pennsylvania, New "
        "York and Nevada.\n"
        "\n"
        "Macau: the monthly total from games of fortune with its year-on-year change, and"
        " the quarterly split by game type, VIP baccarat, mass-market baccarat, slot "
        "machines and the rest. It is one of very few numbers a regulator releases before"
        " any operator does, on the first working day after the month ends, and six "
        "listed concessionaires report against it: Sands China, Galaxy Entertainment, "
        "Wynn Macau, MGM China, Melco and SJM. The print itself is the event.\n"
        "\n"
        "United States: New Jersey's casino, online casino and sportsbook revenue, "
        "Pennsylvania's sports wagering and online casino totals, New York's weekly "
        "mobile sports handle and revenue, and Nevada's monthly gaming win statewide and "
        "for the Las Vegas Strip, downtown, the Boulder Strip and the two largest "
        "counties. Each series names its own market (``MO``, ``US-NJ``, ``US-PA``, ``US-"
        "NY``, ``US-NV``), so select one; they are never added together.",
        (
            ("from_date", "query", True, "DateLike", "date", False, None, None, 40),
            ("market", "query", False, "str", "string", False, None, None, 77),
            ("to_date", "query", False, "DateLike", "date", False, None, None, 27),
            ("series", "query", False, "str", "string", False, None, None, 137),
            ("source", "query", False, "str", "string", False, None, None, 233),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "market", "altdata"),
        "gaming_revenue",
    ),
    (
        "enterprise_market_altdata_healthcare_enrollment_retrieve",
        "GET",
        "/api/v11/enterprise/market/altdata/healthcare_enrollment/",
        "enterprise",
        "Medicare enrollment.",
        "Medicare enrolment in the United States, monthly: total beneficiaries, Medicare "
        "Advantage beneficiaries, and the share of the programme that Advantage plans "
        "have taken.\n"
        "\n"
        "Medicare Advantage penetration is the structural story behind every US managed-"
        "care name. The share moving is the addressable market moving, and it is "
        "published by CMS on a monthly clock with more than a decade of history - well "
        "before any insurer discusses membership on a call.\n"
        "\n"
        "Read it as the size and shape of the pool the listed insurers compete for.",
        (
            ("from_date", "query", True, "DateLike", "date", False, None, None, 40),
            ("market", "query", False, "str", "string", False, None, None, 86),
            ("to_date", "query", False, "DateLike", "date", False, None, None, 27),
            ("series", "query", False, "str", "string", False, None, None, 132),
            ("source", "query", False, "str", "string", False, None, None, 179),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "market", "altdata"),
        "healthcare_enrollment",
    ),
    (
        "enterprise_market_altdata_inflation_retrieve",
        "GET",
        "/api/v11/enterprise/market/altdata/inflation/",
        "enterprise",
        "Consumer price inflation.",
        "Consumer price inflation across twelve markets on one endpoint: US CPI-U "
        "headline and core, both as an index and as the annual rate; UK CPI and CPIH; "
        "euro-area, EU and seven member-state HICP; and the Canadian CPI - each exactly "
        "as its own statistics office states it.\n"
        "\n"
        "These are the prints that move rates, and therefore everything priced off them. "
        "Having them in one shape, with the publication date attached to every reading, "
        "is what makes them usable in a model rather than in a chart: the annual rate for"
        " July is published in August, and a series keyed on the reference month reads it"
        " a fortnight before it existed.\n"
        "\n"
        "Headline and core are both served for the US, so the measure central banks "
        "actually watch does not have to be derived.",
        (
            ("from_date", "query", True, "DateLike", "date", False, None, None, 40),
            ("market", "query", False, "str", "string", False, None, None, 65),
            ("to_date", "query", False, "DateLike", "date", False, None, None, 27),
            ("series", "query", False, "str", "string", False, None, None, 111),
            ("source", "query", False, "str", "string", False, None, None, 166),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "market", "altdata"),
        "inflation",
    ),
    (
        "enterprise_market_altdata_labor_market_retrieve",
        "GET",
        "/api/v11/enterprise/market/altdata/labor_market/",
        "enterprise",
        "Labor market.",
        "The labour-market prints markets actually trade: US non-farm payrolls, the "
        "unemployment rate, participation, average hourly earnings and job openings from "
        "the Bureau of Labor Statistics; weekly initial and continued jobless claims from"
        " the Department of Labor; the UK rate, employment rate, vacancies, claimant "
        "count and earnings growth from the ONS; Canadian employment and labour force "
        "from Statistics Canada; and unemployment for the euro area, the EU and seven "
        "member states from Eurostat.\n"
        "\n"
        "One endpoint, one row shape, twelve markets. The alternative is a different "
        "portal, a different vintage convention and a different release calendar for each"
        " statistical office - which is why most people end up paying for this and then "
        "re-deriving it anyway.\n"
        "\n"
        "Weekly claims are here alongside the monthly prints because they are the "
        "highest-frequency read on US labour there is: a 5-day lag against roughly 7 days"
        " for payrolls and 36 for job openings.",
        (
            ("from_date", "query", True, "DateLike", "date", False, None, None, 40),
            ("market", "query", False, "str", "string", False, None, None, 65),
            ("to_date", "query", False, "DateLike", "date", False, None, None, 27),
            ("series", "query", False, "str", "string", False, None, None, 138),
            ("source", "query", False, "str", "string", False, None, None, 167),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "market", "altdata"),
        "labor_market",
    ),
    (
        "enterprise_market_altdata_layoff_notices_retrieve",
        "GET",
        "/api/v11/enterprise/market/altdata/layoff_notices/",
        "enterprise",
        "WARN Act layoff notices by state.",
        "Monthly totals of the WARN Act mass-layoff and plant-closure notices filed with "
        "each covered US state, and the employees those notices name.\n"
        "\n"
        "Employers must notify the state at least 60 days before the cuts, so a state's "
        "notice count moves ahead of its initial unemployment claims. The per-employer "
        "notices behind these totals are served by the per-instrument layoff_notices "
        "endpoint.",
        (
            ("from_date", "query", True, "DateLike", "date", False, None, None, 40),
            ("market", "query", False, "str", "string", False, None, None, 86),
            ("to_date", "query", False, "DateLike", "date", False, None, None, 27),
            ("series", "query", False, "str", "string", False, None, None, 163),
            ("source", "query", False, "str", "string", False, None, None, 238),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "market", "altdata"),
        "layoff_notices",
    ),
    (
        "enterprise_market_altdata_livestock_disease_retrieve",
        "GET",
        "/api/v11/enterprise/market/altdata/livestock_disease/",
        "enterprise",
        "Confirmed bird flu detections in US poultry flocks.",
        "Confirmed detections of highly pathogenic avian influenza in US poultry flocks, "
        "from the USDA's Animal and Plant Health Inspection Service: flocks and birds "
        "affected per day, with the birds split into table-egg layers, broilers and "
        "turkeys, and commercial flocks told apart from backyard ones.\n"
        "\n"
        "A confirmed commercial flock is depopulated whole, so layer losses are a direct "
        "cut to egg supply and have moved wholesale egg prices, and the egg producers, "
        "within days of a large detection.",
        (
            ("from_date", "query", True, "DateLike", "date", False, None, None, 40),
            ("market", "query", False, "str", "string", False, None, None, 86),
            ("to_date", "query", False, "DateLike", "date", False, None, None, 27),
            ("series", "query", False, "str", "string", False, None, None, 109),
            ("source", "query", False, "str", "string", False, None, None, 236),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "market", "altdata"),
        "livestock_disease",
    ),
    (
        "enterprise_market_altdata_llm_token_prices_retrieve",
        "GET",
        "/api/v11/enterprise/market/altdata/llm_token_prices/",
        "enterprise",
        "LLM token prices, full list, and the ORTEX token price index.",
        "What large language models charge per million tokens, and ORTEX's index of how "
        "those prices are changing. Input and output list prices for every priced text "
        "model on OpenRouter's public model list, with its cached-input price and context"
        " window; the median, the cheapest and the model count per model author and per "
        "price tier; and the model owners' own list prices from LiteLLM's open price "
        "file.\n"
        "\n"
        "The ORTEX LLM token price index combines the two lists into one like-for-like "
        "figure. Each model in each list is a constituent, priced as three parts input to"
        " one part output. The index starts at 100 and moves by the average change in "
        "each constituent's price against its own previous price, so a model being "
        "launched or retired cannot move it. Constituents count equally within a list and"
        " the two lists count equally. It is equal-weighted, not weighted by usage. The "
        "all-models index and each tier's index start at 100 on their own first day, so "
        "compare their changes, not their levels.\n"
        "\n"
        "Token prices are the revenue side of the AI build-out. They are set by a handful"
        " of labs, most of them private, which is why this is the full list and is "
        "market-level: the entity is a model, an author or a tier, not a listing. The "
        "per-instrument llm_token_prices endpoint serves a listed company's own models "
        "from the same observations.",
        (
            ("from_date", "query", True, "DateLike", "date", False, None, None, 40),
            ("market", "query", False, "str", "string", False, None, None, 71),
            ("to_date", "query", False, "DateLike", "date", False, None, None, 27),
            ("series", "query", False, "str", "string", False, None, None, 153),
            ("source", "query", False, "str", "string", False, None, None, 218),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "market", "altdata"),
        "llm_token_prices",
    ),
    (
        "enterprise_market_altdata_llm_token_volume_retrieve",
        "GET",
        "/api/v11/enterprise/market/altdata/llm_token_volume/",
        "enterprise",
        "LLM token volume by model, full list.",
        "How many tokens pass through OpenRouter each day, per model: the fifty most-used"
        " public models, one row for every other model together, the sum per model author"
        " and the day's total.\n"
        "\n"
        "It is the only public daily count of AI model usage that names the model, and it"
        " is the demand the AI build-out is priced on. A new model's share in its first "
        "weeks is the fastest public read on how a launch landed. This is the full list; "
        "the per-instrument llm_token_volume endpoint serves a listed company's own "
        "models from the same observations.",
        (
            ("from_date", "query", True, "DateLike", "date", False, None, None, 40),
            ("market", "query", False, "str", "string", False, None, None, 71),
            ("to_date", "query", False, "DateLike", "date", False, None, None, 27),
            ("series", "query", False, "str", "string", False, None, None, 157),
            ("source", "query", False, "str", "string", False, None, None, 215),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "market", "altdata"),
        "llm_token_volume",
    ),
    (
        "enterprise_market_altdata_policy_rates_retrieve",
        "GET",
        "/api/v11/enterprise/market/altdata/policy_rates/",
        "enterprise",
        "Central bank policy rates.",
        "The policy rate of the Federal Reserve, the Bank of England and the Bank of "
        "Canada, day by day: the federal funds target range and the effective rate that "
        "trades inside it, Bank Rate, and the overnight rate target.\n"
        "\n"
        "The policy rate is the first input to every discount rate, every floating-rate "
        "coupon and every bank's net interest margin. Held next to the inflation and "
        "labour datasets, it shows what the central bank did about the figures those "
        "datasets carry.\n"
        "\n"
        "Each rate is the central bank's own published figure, on one row shape across "
        "the three.",
        (
            ("from_date", "query", True, "DateLike", "date", False, None, None, 40),
            ("market", "query", False, "str", "string", False, None, None, 67),
            ("to_date", "query", False, "DateLike", "date", False, None, None, 27),
            ("series", "query", False, "str", "string", False, None, None, 116),
            ("source", "query", False, "str", "string", False, None, None, 174),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "market", "altdata"),
        "policy_rates",
    ),
    (
        "enterprise_market_altdata_positioning_gauge_retrieve",
        "GET",
        "/api/v11/enterprise/market/altdata/positioning_gauge/",
        "enterprise",
        "ORTEX positioning gauge for US equities.",
        "The ORTEX positioning gauge: one daily number from 0 to 100 for how US equities "
        "are positioned. It is a fear and greed style reading built only on positioning "
        "data ORTEX measures itself: short interest, its change over 20 trading days, how"
        " many stocks are expensive to borrow and the put/call ratio, each taken across "
        "the S&P 500 as it stood that day.\n"
        "\n"
        "Each component is read as the percentile of today's value within its own last "
        "two years and turned so that a higher score always means more bullish "
        "positioning. The gauge is the equal-weighted mean of the component scores; "
        "nothing is fitted or weighted. 0-20 is extreme bearish, 20-40 bearish, 40-60 "
        "neutral, 60-80 bullish and 80-100 extreme bullish.",
        (
            ("from_date", "query", True, "DateLike", "date", False, None, None, 40),
            ("market", "query", False, "str", "string", False, None, None, 86),
            ("to_date", "query", False, "DateLike", "date", False, None, None, 27),
            ("series", "query", False, "str", "string", False, None, None, 119),
            ("source", "query", False, "str", "string", False, None, None, 219),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "market", "altdata"),
        "positioning_gauge",
    ),
    (
        "enterprise_market_altdata_private_offerings_retrieve",
        "GET",
        "/api/v11/enterprise/market/altdata/private_offerings/",
        "enterprise",
        "US private raises by industry from Form D, Regulation A and crowdfunding notices.",
        "The US private capital market as the SEC sees it: new Form D offering notices "
        "every day and week, the money their issuers set out to raise and had already "
        "raised, by the industry group the issuer states, with Regulation A mini-IPOs and"
        " crowdfunding offerings weekly.\n"
        "\n"
        "A Form D is filed within 15 days of the first sale, which makes these the "
        "earliest public count of venture rounds, fund closes and private company raises,"
        " by sector, well ahead of any survey of private funding.",
        (
            ("from_date", "query", True, "DateLike", "date", False, None, None, 40),
            ("market", "query", False, "str", "string", False, None, None, 86),
            ("to_date", "query", False, "DateLike", "date", False, None, None, 27),
            ("series", "query", False, "str", "string", False, None, None, 118),
            ("source", "query", False, "str", "string", False, None, None, 189),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "market", "altdata"),
        "private_offerings",
    ),
    (
        "enterprise_market_altdata_retail_power_prices_retrieve",
        "GET",
        "/api/v11/enterprise/market/altdata/retail_power_prices/",
        "enterprise",
        "Retail electricity plan prices by delivery area, and the ORTEX Texas retail power price index.",
        "Texas retail electricity prices as a market: the plan prices in each delivery "
        "area across every provider (``texas_power_to_choose_area``), and the ORTEX Texas"
        " retail power price index (``ortex_texas_retail_power_index``), what a 12-month "
        "fixed-rate plan costs a new household customer per delivery area and for the "
        "state. Both are computed daily from every offer on the state regulator's "
        "comparison site.\n"
        "\n"
        "The index has two series for two questions. ``fixed_12m_median_price`` says what"
        " power costs today: the median across providers, each provider counted once per "
        "area. ``fixed_12m_matched_index`` says how prices have changed: a like-for-like "
        "index, 100 on ORTEX's first capture, that moves by the geometric mean of each "
        "provider's price over its own previous price, so a provider joining or leaving "
        "the site cannot move it.\n"
        "\n"
        "``list_to_realized_ratio`` sets the Texas median against the average residential"
        " price Texans actually paid, from EIA's monthly Form 861M: above one, new-"
        "customer offers cost more than the average bill.",
        (
            ("from_date", "query", True, "DateLike", "date", False, None, None, 40),
            ("market", "query", False, "str", "string", False, None, None, 84),
            ("to_date", "query", False, "DateLike", "date", False, None, None, 27),
            ("series", "query", False, "str", "string", False, None, None, 91),
            ("source", "query", False, "str", "string", False, None, None, 228),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "market", "altdata"),
        "retail_power_prices",
    ),
    (
        "enterprise_market_altdata_shipping_traffic_retrieve",
        "GET",
        "/api/v11/enterprise/market/altdata/shipping_traffic/",
        "enterprise",
        "Ship traffic through maritime chokepoints and ports, and the ORTEX chokepoint index.",
        "Ships passing the world's maritime chokepoints and calling at its larger ports "
        "each day, from IMF PortWatch's satellite vessel tracking: transits of Suez, "
        "Panama, Hormuz, Bab el-Mandeb, Malacca and 23 other straits by vessel type with "
        "the capacity of the ships, and port calls by vessel type with estimated import "
        "and export tonnes.\n"
        "\n"
        "With them, the ORTEX chokepoint transit index: one number a day for traffic "
        "through all 28 chokepoints, and one each for container ships and tankers, with "
        "2019 as 100. It is a read on world seaborne trade weeks ahead of port authority "
        "and customs statistics.",
        (
            ("from_date", "query", True, "DateLike", "date", False, None, None, 40),
            ("market", "query", False, "str", "string", False, None, None, 71),
            ("to_date", "query", False, "DateLike", "date", False, None, None, 27),
            ("series", "query", False, "str", "string", False, None, None, 103),
            ("source", "query", False, "str", "string", False, None, None, 202),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "market", "altdata"),
        "shipping_traffic",
    ),
    (
        "enterprise_market_altdata_solar_interconnections_retrieve",
        "GET",
        "/api/v11/enterprise/market/altdata/solar_interconnections/",
        "enterprise",
        "Solar and storage interconnections, California state totals.",
        "How many rooftop solar and storage systems were connected to the grid in "
        "California each month, and how much solar and storage capacity, in total across "
        "Pacific Gas and Electric, Southern California Edison and San Diego Gas & "
        "Electric, counted from their project-level interconnection records.\n"
        "\n"
        "These are the denominators for the per-company route: a maker's or installer's "
        "systems over ``state_systems`` is its share of the month. They also carry the "
        "one storage reading the records support, the number of sites with storage and "
        "their capacity.",
        (
            ("from_date", "query", True, "DateLike", "date", False, None, None, 40),
            ("market", "query", False, "str", "string", False, None, None, 81),
            ("to_date", "query", False, "DateLike", "date", False, None, None, 27),
            ("series", "query", False, "str", "string", False, None, None, 150),
            ("source", "query", False, "str", "string", False, None, None, 170),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "market", "altdata"),
        "solar_interconnections",
    ),
    (
        "enterprise_market_altdata_trade_flows_retrieve",
        "GET",
        "/api/v11/enterprise/market/altdata/trade_flows/",
        "enterprise",
        "Export orders and trade flows.",
        "Taiwan's export orders as the Ministry of Economic Affairs publishes them: the "
        "orders Taiwanese companies booked in the month, in total and from the United "
        "States, Japan, China and Hong Kong, ASEAN and Europe, and for electronic "
        "products, information and communication products, optical instruments and basic "
        "metals. And, under the market ``NL``, what the Netherlands exports each month by"
        " destination country of chip-making machines (the customs code ASML's "
        "lithography systems ship under), servers and large power transformers, from "
        "Eurostat's Comext trade database.\n"
        "\n"
        "An order is booked before anything ships, and much of it is filled from "
        "factories in China and South-East Asia. That makes the series one to three "
        "months ahead of the revenue of the companies that assemble and supply for Apple,"
        " the server makers and the chip designers.",
        (
            ("from_date", "query", True, "DateLike", "date", False, None, None, 40),
            ("market", "query", False, "str", "string", False, None, None, 78),
            ("to_date", "query", False, "DateLike", "date", False, None, None, 27),
            ("series", "query", False, "str", "string", False, None, None, 115),
            ("source", "query", False, "str", "string", False, None, None, 224),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "market", "altdata"),
        "trade_flows",
    ),
    (
        "enterprise_market_altdata_treasury_cash_retrieve",
        "GET",
        "/api/v11/enterprise/market/altdata/treasury_cash/",
        "enterprise",
        "US Treasury daily cash and tax receipts.",
        "The US Daily Treasury Statement from the Bureau of the Fiscal Service: the "
        "Treasury General Account closing balance, the gross deposits and withdrawals "
        "behind it, and the income and employment taxes employers withheld and remitted "
        "each day, with a twenty-day total.\n"
        "\n"
        "Withheld taxes are the closest thing to a daily payroll print: what employers "
        "actually paid, three to four weeks before the month's jobs report. The TGA "
        "balance is the mechanical driver of bank reserves and of how many bills Treasury"
        " has to issue, which is why every money-market and liquidity argument tracks it."
        "\n"
        "\n"
        "It is the highest-cadence macro series in the alt-data catalog, public domain, "
        "published at 16:00 New York on the next business day.",
        (
            ("from_date", "query", True, "DateLike", "date", False, None, None, 40),
            ("market", "query", False, "str", "string", False, None, None, 86),
            ("to_date", "query", False, "DateLike", "date", False, None, None, 27),
            ("series", "query", False, "str", "string", False, None, None, 152),
            ("source", "query", False, "str", "string", False, None, None, 197),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "market", "altdata"),
        "treasury_cash",
    ),
    (
        "enterprise_market_altdata_vehicle_registrations_retrieve",
        "GET",
        "/api/v11/enterprise/market/altdata/vehicle_registrations/",
        "enterprise",
        "National vehicle sales and registered fleet.",
        "The national and state totals that manufacturer volumes are a share of: new-"
        "vehicle sales for the markets whose statistical office publishes a headline "
        "figure with no manufacturer breakdown, and the US registered fleet by state, by "
        "vehicle class and by fuel.\n"
        "\n"
        "A manufacturer's registrations rising 4% means one thing in a market up 10% and "
        "the opposite in a market down 6%. This endpoint is what turns a volume series "
        "into a share series. For the US it also answers the electric-vehicle question "
        "the per-make data cannot: how many battery-electric and plug-in hybrid vehicles "
        "are actually on the road in a state, and how fast first-time electric "
        "registrations are growing against all fuels.\n"
        "\n"
        "Statistics Canada splits its sales total by vehicle type, so an EV mix can be "
        "read off directly. The Federal Highway Administration's table MV-1 is the long "
        "view: every state's registered automobiles, trucks, buses and motorcycles, "
        "annually since 1900.",
        (
            ("from_date", "query", True, "DateLike", "date", False, None, None, 40),
            ("market", "query", False, "str", "string", False, None, None, 66),
            ("to_date", "query", False, "DateLike", "date", False, None, None, 27),
            ("series", "query", False, "str", "string", False, None, None, 161),
            ("source", "query", False, "str", "string", False, None, None, 223),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "market", "altdata"),
        "vehicle_registrations",
    ),
    (
        "enterprise_market_altdata_visitor_arrivals_retrieve",
        "GET",
        "/api/v11/enterprise/market/altdata/visitor_arrivals/",
        "enterprise",
        "Visitor arrivals.",
        "Government counts of who crossed the border: Hong Kong's daily arrivals at every"
        " land, sea and air control point, from the Immigration Department, and "
        "Singapore's monthly visitor arrivals by place of residence, from the Singapore "
        "Tourism Board.\n"
        "\n"
        "Hong Kong's file is the fastest read on Chinese outbound travel any government "
        "publishes, yesterday's number on the site today: Mainland visitor arrivals for "
        "Hong Kong retail, jewelry and hotels, and arrivals through the two Macau "
        "gateways. Singapore's table front-runs Marina Bay Sands' and Resorts World "
        "Sentosa's visitation, the airline and the hotel trusts, split by the source "
        "markets that move it.\n"
        "\n"
        "Neither names a company, which is why this is a market-level dataset: it is the "
        "demand the listed operators report against.",
        (
            ("from_date", "query", True, "DateLike", "date", False, None, None, 40),
            ("market", "query", False, "str", "string", False, None, None, 72),
            ("to_date", "query", False, "DateLike", "date", False, None, None, 27),
            ("series", "query", False, "str", "string", False, None, None, 133),
            ("source", "query", False, "str", "string", False, None, None, 200),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "market", "altdata"),
        "visitor_arrivals",
    ),
    (
        "enterprise_market_intelligence_content_retrieve",
        "GET",
        "/api/v11/enterprise/bulk/market_intelligence/content/",
        "enterprise",
        "Content.",
        "ORTEX Market Intelligence content - pulses, weekly digests, trader notes, "
        "earnings previews, convergence reports and market commentary - as one paginated "
        "feed, newest first.\n"
        "\n"
        "Every row carries the same shape whatever its type, so a client learns one "
        "format and filters down to what it wants.",
        (
            ("since", "query", False, "DateTimeLike", "datetime", False, None, None, 249),
            ("id", "query", False, "int", "integer", False, None, None, 251),
            ("content_type", "query", False, "str", "string", False, None, None, 247),
            ("pulse_type", "query", False, "str", "string", False, None, None, 248),
            ("content_theme", "query", False, "str", "string", False, None, None, 246),
            ("severity", "query", False, "str", "string", False, None, None, 245),
            ("topics", "query", False, "str", "string", False, None, None, 9),
            ("q", "query", False, "str", "string", False, None, None, 14),
            ("include", "query", False, "str", "string", False, None, None, 8),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "bulk", "market_intelligence"),
        "content",
    ),
    (
        "enterprise_market_macro_events_retrieve",
        "GET",
        "/api/v11/enterprise/market/events/macro_events/",
        "enterprise",
        "Macro Events.",
        "The macroeconomic calendar: scheduled and released economic indicators - GDP, "
        "inflation, employment, central-bank decisions and more - with the actual print, "
        "the consensus expectation, the surprise versus that expectation and the previous"
        " value.\n"
        "\n"
        "Each row describes a country's release, not a company, so a request needs no "
        "instrument: narrow it with country, or omit country for every country covered.",
        (
            ("from_date", "query", True, "DateLike", "date", False, None, None, 38),
            ("country", "query", False, "str", "string", False, None, None, 47),
            ("to_date", "query", False, "DateLike", "date", False, None, None, 27),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "market", "events"),
        "macro_events",
    ),
    (
        "enterprise_options_flow_open_interest_retrieve",
        "GET",
        "/api/v11/enterprise/bulk/options/flow_open_interest/",
        "enterprise",
        "Options Flow Open Interest.",
        "Open interest and volume for every option contract that had an options flow "
        "print in a region on one session date: one row per contract, by strike, expiry "
        "and call or put.\n"
        "\n"
        "It is the companion of the region options flow endpoint. Each row's ``contract``"
        " is the same symbol the flow prints carry, so a print joins to its contract's "
        "open interest on that field, for example to show a print's size, or the "
        "contract's volume, against open interest.\n"
        "\n"
        "Built for enterprise consumers: the response is uncharged (no credits), and "
        "every row carries the full instrument-identity block of the underlying so it can"
        " be joined straight onto your own security master.",
        (
            ("region", "query", False, "str", "string", False, None, "US", 288),
            ("date", "query", False, "DateLike", "date", False, None, None, 276),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "bulk", "options"),
        "flow_open_interest",
    ),
    (
        "enterprise_options_flow_retrieve",
        "GET",
        "/api/v11/enterprise/bulk/options/flow/",
        "enterprise",
        "Options Flow.",
        "Every options flow print in a region on one session date: one request returns "
        "each sweep, block and large print across all US-listed underlyings, with the "
        "quote it traded against and whether the buyer or the seller initiated it.\n"
        "\n"
        "Built for enterprise consumers: the response is uncharged (no credits), and "
        "every row carries the full instrument-identity block of the underlying so it can"
        " be joined straight onto your own security master.",
        (
            ("region", "query", False, "str", "string", False, None, "US", 288),
            ("date", "query", False, "DateLike", "date", False, None, None, 276),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "bulk", "options"),
        "flow",
    ),
    (
        "enterprise_options_flow_summary_retrieve",
        "GET",
        "/api/v11/enterprise/bulk/options/flow_summary/",
        "enterprise",
        "Options Flow Summary.",
        "The options flow of every US-listed underlying on one session, one row each: "
        "print counts by type, premium, the buyer, seller and sentiment shares of "
        "premium, and the ORTEX directional flow score.\n"
        "\n"
        "Built for enterprise consumers: the response is uncharged (no credits), and "
        "every row carries the full instrument-identity block so it can be joined "
        "straight onto your own security master.",
        (
            ("region", "query", False, "str", "string", False, None, "US", 288),
            ("date", "query", False, "DateLike", "date", False, None, None, 276),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "bulk", "options"),
        "flow_summary",
    ),
    (
        "enterprise_options_pcr_ts_retrieve",
        "GET",
        "/api/v11/enterprise/bulk/options/pcr_ts/",
        "enterprise",
        "Option PCR.",
        "Region-wide daily put/call ratios. One request returns the put/call ratio, by "
        "open interest and by traded volume, for every optionable US listing in the "
        "requested region - the same daily reading the single-stock PCR timeseries "
        "endpoint serves, one row per listing.\n"
        "\n"
        "Built for enterprise consumers: the response is uncharged (no credits), and "
        "every row carries the full instrument-identity block so it can be joined "
        "straight onto your own security master.",
        (
            ("region", "query", False, "str", "string", False, None, "US", 288),
            ("date", "query", False, "DateLike", "date", False, None, None, 276),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "bulk", "options"),
        "pcr_ts",
    ),
    (
        "enterprise_reference_altdata_retrieve",
        "GET",
        "/api/v11/enterprise/reference/altdata/catalog/",
        "enterprise",
        "Alt Data catalog.",
        "Every alternative-data series ORTEX publishes, with its cadence, unit and how "
        "far ahead of the reported figure it typically arrives.\n"
        "\n"
        "Start here. The ``seriesSlug`` values this returns are what the observations and"
        " signals endpoints take as their ``series`` parameter.",
        (
            ("theme", "query", False, "str", "string", False, None, None, 57),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "reference", "altdata"),
        "catalog",
    ),
    (
        "enterprise_reference_companies_list_retrieve",
        "GET",
        "/api/v11/enterprise/reference/companies/list/",
        "enterprise",
        "Companies.",
        "Every company ORTEX covers, active and retired: one row per issuer, with its "
        "country and main listing.\n"
        "\n"
        "Only what ORTEX holds data for is listed: a listing is included when at least "
        "one enterprise dataset (prices, short interest, short score, short volume, free "
        "float, market cap, options, fails to deliver) carries data for it, a security "
        "when one of its listings is, a company when one of its securities is. Coverage "
        "is rebuilt daily. Active and retired entries are both listed; pass active=true "
        "or active=false to keep one. A listing is active while it trades: listed as "
        "active and priced by ORTEX within the last 90 days. A security or company is "
        "active while any of its listings is, in any country. The main-listing and "
        "primary-security flags prefer lines that still trade, so a company whose main "
        "line stopped trading moves to the line that did not.\n"
        "\n"
        "The three lists nest: companies/list (one row per ortexCid), securities/list "
        "(one per ortexSid) and listings/list (one per ortexTid, carrying all three ids)."
        " Every id pastes into a stock path: stock/cid/{ortexCid}/, "
        "stock/sid/{ortexSid}/, stock/tid/{ortexTid}/.\n"
        "\n"
        "region and country select by the country of the exchange a listing trades on; a "
        "security or company is included when it has a covered listing there. region "
        "defaults to US.\n"
        "\n"
        "Built to seed and refresh your security master: pull it with region=ALL, page "
        "through it (page_size up to 10,000; CSV is paged the same way, with Ortex-Total-"
        "Rows in the headers), and join every other endpoint on the ORTEX ids. Rows are "
        "ordered by their ORTEX id, so the pages are stable between calls. The response "
        "is uncharged (no credits).",
        (
            ("region", "query", False, "str", "string", False, None, "US", 288),
            ("country", "query", False, "str", "string", False, None, None, 47),
            ("active", "query", False, "bool", "boolean", False, None, None, 46),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "reference", "companies"),
        "list",
    ),
    (
        "enterprise_reference_exchanges_retrieve",
        "GET",
        "/api/v11/enterprise/reference/exchanges/list/",
        "enterprise",
        "Exchanges.",
        "Every exchange ORTEX covers, with the symbol and MIC code you use to identify it"
        " in the rest of the API. Start here when you are building a request and need to "
        "know how to name a venue.\n"
        "\n"
        "Only exchanges with at least one active instrument are listed, so every entry is"
        " one you can actually query.",
        (
            ("country", "query", False, "str", "string", False, None, None, 47),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "reference", "exchanges"),
        "list",
    ),
    (
        "enterprise_reference_indices_retrieve",
        "GET",
        "/api/v11/enterprise/reference/indices/list/",
        "enterprise",
        "Indices.",
        "Every market index you can use as a stock set on the bulk endpoints, with the "
        "identifier you pass as their index parameter. Start here when you want a whole "
        "index in one call and need to know how to name it.\n"
        "\n"
        "Only indices that resolve to a constituent list today are listed, so every entry"
        " is one you can actually query.",
        (
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "reference", "indices"),
        "list",
    ),
    (
        "enterprise_reference_listings_list_retrieve",
        "GET",
        "/api/v11/enterprise/reference/listings/list/",
        "enterprise",
        "Listings.",
        "Every listing ORTEX covers, active and retired, with its ORTEX ids, ticker, "
        "exchange and market identifiers. This is the reference table for mapping ORTEX "
        "to your own instruments.\n"
        "\n"
        "Only what ORTEX holds data for is listed: a listing is included when at least "
        "one enterprise dataset (prices, short interest, short score, short volume, free "
        "float, market cap, options, fails to deliver) carries data for it, a security "
        "when one of its listings is, a company when one of its securities is. Coverage "
        "is rebuilt daily. Active and retired entries are both listed; pass active=true "
        "or active=false to keep one. A listing is active while it trades: listed as "
        "active and priced by ORTEX within the last 90 days. A security or company is "
        "active while any of its listings is, in any country. The main-listing and "
        "primary-security flags prefer lines that still trade, so a company whose main "
        "line stopped trading moves to the line that did not.\n"
        "\n"
        "The three lists nest: companies/list (one row per ortexCid), securities/list "
        "(one per ortexSid) and listings/list (one per ortexTid, carrying all three ids)."
        " Every id pastes into a stock path: stock/cid/{ortexCid}/, "
        "stock/sid/{ortexSid}/, stock/tid/{ortexTid}/.\n"
        "\n"
        "region and country select by the country of the exchange a listing trades on; a "
        "security or company is included when it has a covered listing there. region "
        "defaults to US.\n"
        "\n"
        "Built to seed and refresh your security master: pull it with region=ALL, page "
        "through it (page_size up to 10,000; CSV is paged the same way, with Ortex-Total-"
        "Rows in the headers), and join every other endpoint on the ORTEX ids. Rows are "
        "ordered by their ORTEX id, so the pages are stable between calls. The response "
        "is uncharged (no credits).",
        (
            ("region", "query", False, "str", "string", False, None, "US", 288),
            ("country", "query", False, "str", "string", False, None, None, 47),
            ("active", "query", False, "bool", "boolean", False, None, None, 46),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "reference", "listings"),
        "list",
    ),
    (
        "enterprise_reference_securities_list_retrieve",
        "GET",
        "/api/v11/enterprise/reference/securities/list/",
        "enterprise",
        "Securities.",
        "Every security ORTEX covers, active and retired: one row per instrument across "
        "all its listings, with its ISIN, share-class FIGI and main listing.\n"
        "\n"
        "Only what ORTEX holds data for is listed: a listing is included when at least "
        "one enterprise dataset (prices, short interest, short score, short volume, free "
        "float, market cap, options, fails to deliver) carries data for it, a security "
        "when one of its listings is, a company when one of its securities is. Coverage "
        "is rebuilt daily. Active and retired entries are both listed; pass active=true "
        "or active=false to keep one. A listing is active while it trades: listed as "
        "active and priced by ORTEX within the last 90 days. A security or company is "
        "active while any of its listings is, in any country. The main-listing and "
        "primary-security flags prefer lines that still trade, so a company whose main "
        "line stopped trading moves to the line that did not.\n"
        "\n"
        "The three lists nest: companies/list (one row per ortexCid), securities/list "
        "(one per ortexSid) and listings/list (one per ortexTid, carrying all three ids)."
        " Every id pastes into a stock path: stock/cid/{ortexCid}/, "
        "stock/sid/{ortexSid}/, stock/tid/{ortexTid}/.\n"
        "\n"
        "region and country select by the country of the exchange a listing trades on; a "
        "security or company is included when it has a covered listing there. region "
        "defaults to US.\n"
        "\n"
        "Built to seed and refresh your security master: pull it with region=ALL, page "
        "through it (page_size up to 10,000; CSV is paged the same way, with Ortex-Total-"
        "Rows in the headers), and join every other endpoint on the ORTEX ids. Rows are "
        "ordered by their ORTEX id, so the pages are stable between calls. The response "
        "is uncharged (no credits).",
        (
            ("region", "query", False, "str", "string", False, None, "US", 288),
            ("country", "query", False, "str", "string", False, None, None, 47),
            ("active", "query", False, "bool", "boolean", False, None, None, 46),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "reference", "securities"),
        "list",
    ),
    (
        "enterprise_reference_themes_catalog_retrieve",
        "GET",
        "/api/v11/enterprise/reference/themes/catalog/",
        "enterprise",
        "Themes.",
        "Every business theme in the ORTEX taxonomy: the vocabulary behind the company "
        "themes endpoint and the Peers endpoint's source=market set. Use it to learn what"
        " a theme name means, how many companies carry it, and how large the peer "
        "universes built from it are.\n"
        "\n"
        "Themes are curated by ORTEX from the business segments companies report. They "
        "cut across GICS: a company with cloud, ai and data_center segments is compared "
        "with peers in all three, whatever its industry code.",
        (
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "reference", "themes"),
        "catalog",
    ),
    (
        "enterprise_short_interest_intraday_retrieve",
        "GET",
        "/api/v11/enterprise/bulk/short/short_interest_intraday/",
        "enterprise",
        "Intraday short interest.",
        "Live intraday short interest for every covered stock in a region, as of one "
        "instant. Pass at (or omit it for now) and, for every stock with live coverage, "
        "the response carries the intraday short-interest estimate in effect at that "
        "instant, with the full instrument identity block so it joins straight onto your "
        "security master.\n"
        "\n"
        "This is the region-wide companion to the per-stock intraday timeseries. Built "
        "for enterprise consumers: the response is uncharged (no credits).",
        (
            ("region", "query", False, "str", "string", False, None, "US", 288),
            ("at", "query", False, "DateTimeLike", "datetime", False, None, None, 270),
            ("market_cap", "query", False, "str", "string", False, None, None, 43),
            ("market_cap_min", "query", False, "float", "number", False, None, None, 45),
            ("market_cap_max", "query", False, "float", "number", False, None, None, 44),
            ("cost_to_borrow", "query", False, "bool", "boolean", False, None, False, 55),
            ("split_adjusted", "query", False, "bool", "boolean", False, None, True, 284),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "bulk", "short"),
        "short_interest_intraday",
    ),
    (
        "enterprise_stock_activist_filings_retrieve",
        "GET",
        "/api/v11/enterprise/stock/{namespace}/{identifier}/activist/filings/",
        "enterprise",
        "Activist Filings.",
        "Schedule 13D and 13G filings (and their amendments) whose subject is the company"
        " behind one listing, newest first: who crossed 5% of a share class, with what "
        "stake and intent. Every listing of the company answers with the same filings.",
        (
            ("namespace", "path", True, "str", "string", False, None, None, 281),
            ("identifier", "path", True, "str", "string", False, None, None, 277),
            ("from_date", "query", True, "DateLike", "date", False, None, None, 40),
            ("to_date", "query", True, "DateLike", "date", False, None, None, 28),
            ("filing_type", "query", False, "str", "string", False, None, None, 255),
            ("filer_kind", "query", False, "str", "string", False, None, None, 0),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "stock", ("namespace", "identifier"), "activist"),
        "filings",
    ),
    (
        "enterprise_stock_altdata_ai_compute_capacity_retrieve",
        "GET",
        "/api/v11/enterprise/stock/{namespace}/{identifier}/altdata/ai_compute_capacity/",
        "enterprise",
        "AI compute capacity of a listed company: chip sales, clusters and data centers.",
        "The per-company view of Epoch AI's compute estimates: the AI chips a listed "
        "designer sells per quarter, and the GPU clusters and AI data centers a listed "
        "company owns, in units, megawatts, dollars and H100 equivalents.\n"
        "\n"
        "A row belongs to a company only where Epoch names it as the designer or the sole"
        " owner. A data center whose owner Epoch marks as likely or speculative, a "
        "cluster with joint owners, and everything owned by an unlisted company or a "
        "public laboratory belong to no listing.\n"
        "\n"
        "These are the same observations as in the full list, served by the market-level "
        "ai_compute_capacity endpoint, which also carries every unlisted owner and the "
        "all-owners total.",
        (
            ("namespace", "path", True, "str", "string", False, None, None, 281),
            ("identifier", "path", True, "str", "string", False, None, None, 277),
            ("from_date", "query", True, "DateLike", "date", False, None, None, 40),
            ("to_date", "query", True, "DateLike", "date", False, None, None, 28),
            ("market", "query", False, "str", "string", False, None, None, 71),
            ("series", "query", False, "str", "string", False, None, None, 102),
            ("source", "query", False, "str", "string", False, None, None, 192),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "stock", ("namespace", "identifier"), "altdata"),
        "ai_compute_capacity",
    ),
    (
        "enterprise_stock_altdata_air_traffic_retrieve",
        "GET",
        "/api/v11/enterprise/stock/{namespace}/{identifier}/altdata/air_traffic/",
        "enterprise",
        "Airline and airport traffic.",
        "Airline and airport traffic from the aviation authorities that collect it, in "
        "thirteen markets: passengers, capacity, load-factor inputs, cargo, fuel and "
        "punctuality per airline, and passengers, movements and freight per airport. The "
        "UK Civil Aviation Authority, Spain's Aena, France's DGAC, Turkey's DHMI, "
        "Eurostat, the US Bureau of Transportation Statistics, Statistics Canada, "
        "Mexico's AFAC, Brazil's ANAC, India's DGCA, Australia's BITRE, Taiwan's Civil "
        "Aeronautics Administration and Peru's Ministry of Transport and Communications.\n"
        "\n"
        "Every airline files these returns with its regulator, and most regulators "
        "publish them long before the airline's quarter is reported. Jet2 publishes no "
        "monthly traffic at all, and the CAA's table is the only monthly read on it. "
        "IndiGo's domestic passengers and seat-kilometres are out about two weeks after "
        "the month; Azul's and GOL's fuel burn is in ANAC's file, which almost no other "
        "regulator publishes. For an airport operator (Aena, TAV Havalimanlari) the "
        "traffic tables are close to the revenue line itself.\n"
        "\n"
        "Request it for one listing and you get every regulator that counts that company,"
        " each row naming its own source and market, so an airline flying into several of"
        " these markets is covered in one call.",
        (
            ("namespace", "path", True, "str", "string", False, None, None, 281),
            ("identifier", "path", True, "str", "string", False, None, None, 277),
            ("from_date", "query", True, "DateLike", "date", False, None, None, 40),
            ("to_date", "query", True, "DateLike", "date", False, None, None, 28),
            ("market", "query", False, "str", "string", False, None, None, 60),
            ("series", "query", False, "str", "string", False, None, None, 88),
            ("source", "query", False, "str", "string", False, None, None, 232),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "stock", ("namespace", "identifier"), "altdata"),
        "air_traffic",
    ),
    (
        "enterprise_stock_altdata_alcohol_sales_retrieve",
        "GET",
        "/api/v11/enterprise/stock/{namespace}/{identifier}/altdata/alcohol_sales/",
        "enterprise",
        "Restaurant and bar alcohol sales by operator.",
        "What a restaurant or bar operator took in alcohol sales in Texas each month, "
        "from the mixed beverage returns every permit holder files with the Texas "
        "Comptroller: liquor, wine and beer receipts, the locations reporting, and same-"
        "location growth against the year before.\n"
        "\n"
        "Texas is a tenth to a fifth of the restaurants of several listed casual-dining "
        "chains, the returns are due on the 20th of the following month, and every "
        "location is in them. So a chain's Texas same-store alcohol sales for the last "
        "month of a quarter are public about three weeks after the quarter ends, before "
        "the company reports it.\n"
        "\n"
        "A chain files under beverage subsidiaries, often one per brand: Darden files as "
        "Olive Garden, LongHorn, Cheddar's, Yard House and more. Request a listing and "
        "you get ORTEX's sum over every entity mapped to it "
        "(``ortex_texas_chain_alcohol_sales``, the row to read first) and each filing "
        "entity on its own (``texas_mixed_beverage``).",
        (
            ("namespace", "path", True, "str", "string", False, None, None, 281),
            ("identifier", "path", True, "str", "string", False, None, None, 277),
            ("from_date", "query", True, "DateLike", "date", False, None, None, 40),
            ("to_date", "query", True, "DateLike", "date", False, None, None, 28),
            ("market", "query", False, "str", "string", False, None, None, 84),
            ("series", "query", False, "str", "string", False, None, None, 156),
            ("source", "query", False, "str", "string", False, None, None, 220),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "stock", ("namespace", "identifier"), "altdata"),
        "alcohol_sales",
    ),
    (
        "enterprise_stock_altdata_autonomous_vehicles_retrieve",
        "GET",
        "/api/v11/enterprise/stock/{namespace}/{identifier}/altdata/autonomous_vehicles/",
        "enterprise",
        "Autonomous-vehicle crash reports and driverless trips by company.",
        "How often automated vehicles crash and how much driverless service they provide,"
        " from the three regulators that publish it. The US National Highway Traffic "
        "Safety Administration requires every crash with an automated driving system or a"
        " driver-assistance system in use to be reported, California's Public Utilities "
        "Commission requires every robotaxi permit holder to report its trips and miles, "
        "and California's Department of Motor Vehicles requires every manufacturer "
        "testing on its roads to report its autonomous miles.\n"
        "\n"
        "Robotaxi fleets are valued on how fast they scale and whether they can do it "
        "safely, and neither number is in a company's filings. Waymo's California "
        "deployment report shows 1.27 million paid driverless trips in July 2026 and 1.53"
        " million in September; the crash reports for the same months are the other half "
        "of the picture.\n"
        "\n"
        "Request it for Alphabet and you get Waymo, for Amazon Zoox, for General Motors "
        "Cruise and Super Cruise, for Tesla its driver-assistance and robotaxi reports, "
        "each row naming the reporting company.",
        (
            ("namespace", "path", True, "str", "string", False, None, None, 281),
            ("identifier", "path", True, "str", "string", False, None, None, 277),
            ("from_date", "query", True, "DateLike", "date", False, None, None, 40),
            ("to_date", "query", True, "DateLike", "date", False, None, None, 28),
            ("market", "query", False, "str", "string", False, None, None, 85),
            ("series", "query", False, "str", "string", False, None, None, 87),
            ("source", "query", False, "str", "string", False, None, None, 165),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "stock", ("namespace", "identifier"), "altdata"),
        "autonomous_vehicles",
    ),
    (
        "enterprise_stock_altdata_bank_fundamentals_retrieve",
        "GET",
        "/api/v11/enterprise/stock/{namespace}/{identifier}/altdata/bank_fundamentals/",
        "enterprise",
        "Bank balance sheets, fundamentals and enforcement actions.",
        "Bank balance sheets from the prudential regulators, per institution: quarterly "
        "call reports from every FDIC-insured bank in the United States, and the monthly "
        "returns every Australian deposit-taker files with APRA and every Canadian bank "
        "files with OSFI. Assets, deposits, loans, net income and returns for the US; "
        "housing loans split owner-occupied against investor, credit cards, lending and "
        "household deposits for Australia; insured against uninsured mortgages, personal "
        "and business lending and personal deposits for Canada.\n"
        "\n"
        "For a listed bank, that is the balance sheet ahead of the balance sheet. The US "
        "call report lands about 30 days after quarter end, before the holding company's "
        "earnings release describes the same quarter. The Australian and Canadian majors "
        "report twice a year and quarterly respectively, and their regulators publish the"
        " months in between: mortgage share, deposit growth and the investor lending mix "
        "are public weeks before a results presentation.\n"
        "\n"
        "Institutions map to the listed group that owns them, so a request for one ticker"
        " returns every filing entity ORTEX attributes to it. Read a bank's own book "
        "directly, or read its unlisted competitors' books, which is what tells you "
        "whether a move was idiosyncratic or the whole market.",
        (
            ("namespace", "path", True, "str", "string", False, None, None, 281),
            ("identifier", "path", True, "str", "string", False, None, None, 277),
            ("from_date", "query", True, "DateLike", "date", False, None, None, 40),
            ("to_date", "query", True, "DateLike", "date", False, None, None, 28),
            ("market", "query", False, "str", "string", False, None, None, 61),
            ("series", "query", False, "str", "string", False, None, None, 154),
            ("source", "query", False, "str", "string", False, None, None, 196),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "stock", ("namespace", "identifier"), "altdata"),
        "bank_fundamentals",
    ),
    (
        "enterprise_stock_altdata_capital_expenditure_retrieve",
        "GET",
        "/api/v11/enterprise/stock/{namespace}/{identifier}/altdata/capital_expenditure/",
        "enterprise",
        "Capital expenditure by company.",
        "Quarterly capital expenditure as filed with the SEC, for the companies building "
        "AI capacity: Microsoft, Alphabet, Amazon, Meta and Oracle, and twelve companies "
        "read beside them (chip makers, GPU clouds, data center operators, and Apple, "
        "Tesla and IBM). Taken from the XBRL facts in each company's 10-Q and 10-K.\n"
        "\n"
        "Cash capital expenditure understates a build-out that is partly leased, so the "
        "dataset also carries the finance lease assets added in the quarter and the two "
        "together - the figure Microsoft reports as capital expenditures including "
        "finance leases - wherever a company tags both.\n"
        "\n"
        "Every quarter is a discrete quarter. Companies file these lines cumulatively "
        "from the start of their fiscal year, and ORTEX differences consecutive year-to-"
        "date totals so that a fourth quarter is not a full year.",
        (
            ("namespace", "path", True, "str", "string", False, None, None, 281),
            ("identifier", "path", True, "str", "string", False, None, None, 277),
            ("from_date", "query", True, "DateLike", "date", False, None, None, 40),
            ("to_date", "query", True, "DateLike", "date", False, None, None, 28),
            ("market", "query", False, "str", "string", False, None, None, 86),
            ("series", "query", False, "str", "string", False, None, None, 98),
            ("source", "query", False, "str", "string", False, None, None, 241),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "stock", ("namespace", "identifier"), "altdata"),
        "capital_expenditure",
    ),
    (
        "enterprise_stock_altdata_captive_finance_retrieve",
        "GET",
        "/api/v11/enterprise/stock/{namespace}/{identifier}/altdata/captive_finance/",
        "enterprise",
        "Captive finance loan books.",
        "The loan books of the finance companies behind General Motors, Ford, Toyota, "
        "Honda, Caterpillar, Deere, PACCAR and CNH, from the 10-Q and 10-K each finance "
        "arm files with the SEC in its own name because its bonds are registered there.\n"
        "\n"
        "The parent folds its finance arm into one segment line. The arm's own filing "
        "itemises the book: receivables 30 and 60 days past due, write-offs and "
        "recoveries, the provision, how much new lending it bought in the quarter, and "
        "the vehicles and equipment it owns on lease. That is where a carmaker's or an "
        "equipment maker's credit cycle shows first, in public, alongside the parent's "
        "own quarterly report.\n"
        "\n"
        "Each arm maps to its listed parent, so a request for GM returns GM Financial's "
        "book.",
        (
            ("namespace", "path", True, "str", "string", False, None, None, 281),
            ("identifier", "path", True, "str", "string", False, None, None, 277),
            ("from_date", "query", True, "DateLike", "date", False, None, None, 40),
            ("to_date", "query", True, "DateLike", "date", False, None, None, 28),
            ("market", "query", False, "str", "string", False, None, None, 86),
            ("series", "query", False, "str", "string", False, None, None, 117),
            ("source", "query", False, "str", "string", False, None, None, 172),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "stock", ("namespace", "identifier"), "altdata"),
        "captive_finance",
    ),
    (
        "enterprise_stock_altdata_clinical_trials_retrieve",
        "GET",
        "/api/v11/enterprise/stock/{namespace}/{identifier}/altdata/clinical_trials/",
        "enterprise",
        "Clinical trial progress.",
        "Clinical trial progress for listed drug developers, taken from the public "
        "registry every sponsor is legally required to keep current. Status changes, "
        "phase, enrolment counts and - the one that moves a stock - the primary "
        "completion date, tracked as the sponsor edits it.\n"
        "\n"
        "A pharmaceutical company does not put out a press release when a trial slips. It"
        " quietly updates the completion date on the registry entry it is obliged to "
        "maintain, and the change is public the same day. The interesting event here is a"
        " date moving, not a trial existing: a primary completion date pushed out by six "
        "months is a readout pushed out by six months, and it is visible long before the "
        "guidance catches up.\n"
        "\n"
        "Trials map to the listed sponsor that runs them, so a request for one ticker "
        "returns every industry-sponsored trial ORTEX saw change for that company, plus "
        "the rolled-up counts of how many of its trials are active and how many are in "
        "phase 3 or later.",
        (
            ("namespace", "path", True, "str", "string", False, None, None, 281),
            ("identifier", "path", True, "str", "string", False, None, None, 277),
            ("from_date", "query", True, "DateLike", "date", False, None, None, 40),
            ("to_date", "query", True, "DateLike", "date", False, None, None, 28),
            ("market", "query", False, "str", "string", False, None, None, 71),
            ("series", "query", False, "str", "string", False, None, None, 158),
            ("source", "query", False, "str", "string", False, None, None, 178),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "stock", ("namespace", "identifier"), "altdata"),
        "clinical_trials",
    ),
    (
        "enterprise_stock_altdata_consumer_complaints_retrieve",
        "GET",
        "/api/v11/enterprise/stock/{namespace}/{identifier}/altdata/consumer_complaints/",
        "enterprise",
        "Consumer financial complaints.",
        "Complaints US consumers filed with the Consumer Financial Protection Bureau "
        "about the largest listed card issuers, banks, credit bureaus, student-loan "
        "servicers and fintech lenders, counted per company per day, by product, with the"
        " share the company answered on time and the share still unanswered.\n"
        "\n"
        "Complaints are how customers say they were treated, and a sustained rise in one "
        "product - mortgage servicing at a bank, cards at an issuer, a payment app - "
        "tends to come before enforcement actions, remediation costs and lost customers "
        "rather than after them. The Bureau publishes each complaint within 15 days of "
        "receiving it, long before any company reports on conduct.\n"
        "\n"
        "Companies map from the name the Bureau files them under - often a bank "
        "subsidiary such as Citibank, N.A. - to the listed parent.",
        (
            ("namespace", "path", True, "str", "string", False, None, None, 281),
            ("identifier", "path", True, "str", "string", False, None, None, 277),
            ("from_date", "query", True, "DateLike", "date", False, None, None, 40),
            ("to_date", "query", True, "DateLike", "date", False, None, None, 28),
            ("market", "query", False, "str", "string", False, None, None, 86),
            ("series", "query", False, "str", "string", False, None, None, 107),
            ("source", "query", False, "str", "string", False, None, None, 175),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "stock", ("namespace", "identifier"), "altdata"),
        "consumer_complaints",
    ),
    (
        "enterprise_stock_altdata_consumer_credit_retrieve",
        "GET",
        "/api/v11/enterprise/stock/{namespace}/{identifier}/altdata/consumer_credit/",
        "enterprise",
        "Consumer credit performance.",
        "Credit-card and auto-loan performance for the large US lenders, reported monthly"
        " by the securitisation trusts they fund those loans through. Delinquencies, "
        "charge-offs, payment rates, portfolio yield and excess spread - measured on the "
        "actual loan book, and filed with the SEC roughly six weeks before the lender's "
        "own earnings.\n"
        "\n"
        "A bank does not pre-announce a bad quarter. Its card trust files a Form 10-D "
        "every month regardless, because the bondholders require it, and that filing "
        "states what the receivables actually did. Consumer credit deteriorates in the "
        "trust data first, in public, on a monthly clock - while the issuer is still a "
        "quarter away from having to talk about it.\n"
        "\n"
        "Trusts map to the sponsoring lender, so a request for one ticker returns every "
        "trust ORTEX attributes to it. This is the dataset behind most credit-"
        "normalisation calls, and it is free, structured and public - it has simply never"
        " been collected, mapped to tickers and served.",
        (
            ("namespace", "path", True, "str", "string", False, None, None, 281),
            ("identifier", "path", True, "str", "string", False, None, None, 277),
            ("from_date", "query", True, "DateLike", "date", False, None, None, 40),
            ("to_date", "query", True, "DateLike", "date", False, None, None, 28),
            ("market", "query", False, "str", "string", False, None, None, 86),
            ("series", "query", False, "str", "string", False, None, None, 101),
            ("source", "query", False, "str", "string", False, None, None, 185),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "stock", ("namespace", "identifier"), "altdata"),
        "consumer_credit",
    ),
    (
        "enterprise_stock_altdata_defense_awards_retrieve",
        "GET",
        "/api/v11/enterprise/stock/{namespace}/{identifier}/altdata/defense_awards/",
        "enterprise",
        "US defense contract announcements and arms sale notifications.",
        "What the US government announced for each defense contractor, the day it was "
        "announced: the Pentagon's daily list of contracts worth $7.5 million or more, "
        "and the Defense Security Cooperation Agency's notifications to Congress of "
        "proposed foreign arms sales that name the company as principal contractor.\n"
        "\n"
        "Both arrive well before the money does. The Pentagon's own contract records "
        "reach the federal spending ledger 90 days after the award, and a foreign sale is"
        " notified a year or more before a contract is placed, so this is the earliest "
        "official read on new business for the defense primes, shipbuilders and "
        "government services firms.",
        (
            ("namespace", "path", True, "str", "string", False, None, None, 281),
            ("identifier", "path", True, "str", "string", False, None, None, 277),
            ("from_date", "query", True, "DateLike", "date", False, None, None, 40),
            ("to_date", "query", True, "DateLike", "date", False, None, None, 28),
            ("market", "query", False, "str", "string", False, None, None, 86),
            ("series", "query", False, "str", "string", False, None, None, 90),
            ("source", "query", False, "str", "string", False, None, None, 184),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "stock", ("namespace", "identifier"), "altdata"),
        "defense_awards",
    ),
    (
        "enterprise_stock_altdata_dilution_filings_retrieve",
        "GET",
        "/api/v11/enterprise/stock/{namespace}/{identifier}/altdata/dilution_filings/",
        "enterprise",
        "Shelf registrations, prospectus supplements and at-the-market programs.",
        "The SEC filings a US company makes before it can sell new shares, and the "
        "position they leave it in, one reading per company, kind and day: shelf "
        "registrations (Forms S-3 and F-3, and the automatic S-3ASR and F-3ASR of the "
        "largest issuers), the SEC declaring a shelf effective, prospectus supplements "
        "filed under Rule 424(b) to sell from it, and at-the-market programs, through "
        "which a company sells shares into the market a few at a time through a broker "
        "acting as its sales agent.\n"
        "\n"
        "Two series carry the standing state: ``shelf_open`` (the company's open shelves:"
        " effective, less than three years old and not replaced) and "
        "``atm_prospectus_on_file``. Each is a weekly reading, on the last trading day of"
        " each week while it holds, plus a reading on the trading day it starts or "
        "changes and a single 0 on the day it stops holding.",
        (
            ("namespace", "path", True, "str", "string", False, None, None, 281),
            ("identifier", "path", True, "str", "string", False, None, None, 277),
            ("from_date", "query", True, "DateLike", "date", False, None, None, 40),
            ("to_date", "query", True, "DateLike", "date", False, None, None, 28),
            ("market", "query", False, "str", "string", False, None, None, 86),
            ("series", "query", False, "str", "string", False, None, None, 149),
            ("source", "query", False, "str", "string", False, None, None, 186),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "stock", ("namespace", "identifier"), "altdata"),
        "dilution_filings",
    ),
    (
        "enterprise_stock_altdata_drug_prices_retrieve",
        "GET",
        "/api/v11/enterprise/stock/{namespace}/{identifier}/altdata/drug_prices/",
        "enterprise",
        "Generic drug acquisition prices by manufacturer.",
        "What US pharmacies pay for generic medicines, week by week, grouped by the "
        "company that makes them, from the National Average Drug Acquisition Cost survey "
        "the Centers for Medicare & Medicaid Services run across retail pharmacies: the "
        "median move in a manufacturer's generic prices against the week before, how many"
        " of its prices rose and how many fell, and how many of its products were priced."
        "\n"
        "\n"
        "Generic price deflation is the number that drives guidance cuts at Teva, "
        "Viatris, Sandoz and the Indian exporters, and here it is per manufacturer, "
        "weekly, from the buyer's side of the counter rather than the seller's. A "
        "manufacturer whose median keeps falling faster than the market index is losing "
        "pricing power on its portfolio months before it says so; a week with more "
        "increases than decreases is a shortage, or a supplier leaving a molecule.\n"
        "\n"
        "The all-manufacturer index the same survey produces is served by the market-"
        "level drug_prices endpoint, so a company's reading can be set against the "
        "market's for the same week.",
        (
            ("namespace", "path", True, "str", "string", False, None, None, 281),
            ("identifier", "path", True, "str", "string", False, None, None, 277),
            ("from_date", "query", True, "DateLike", "date", False, None, None, 40),
            ("to_date", "query", True, "DateLike", "date", False, None, None, 28),
            ("market", "query", False, "str", "string", False, None, None, 86),
            ("series", "query", False, "str", "string", False, None, None, 120),
            ("source", "query", False, "str", "string", False, None, None, 181),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "stock", ("namespace", "identifier"), "altdata"),
        "drug_prices",
    ),
    (
        "enterprise_stock_altdata_electricity_retail_share_retrieve",
        "GET",
        "/api/v11/enterprise/stock/{namespace}/{identifier}/altdata/electricity_retail_share/",
        "enterprise",
        "Electricity retail connections and market share by retailer.",
        "Every New Zealand electricity retailer's metered connections at month end and "
        "its share of the national total, at parent-company level, from the Electricity "
        "Authority's market information reports.\n"
        "\n"
        "Retail connection share is the central argument about New Zealand's four listed "
        "gentailers, Mercury, Genesis Energy, Contact Energy and Meridian Energy, and the"
        " Authority publishes it weeks before any of them reports a half.\n"
        "\n"
        "Each share is recomputed from the counts and checked against the share the "
        "Authority prints beside it, so a published value is one that reconciles.\n"
        "\n"
        "For Japan, the electricity each retail business supplied each month and the "
        "national total, from the Electric Power Survey of the Agency for Natural "
        "Resources and Energy: TEPCO's, Kansai's and Chubu's retail arms against Tokyo "
        "Gas, Osaka Gas, ENEOS and the telecom groups' retailers.",
        (
            ("namespace", "path", True, "str", "string", False, None, None, 281),
            ("identifier", "path", True, "str", "string", False, None, None, 277),
            ("from_date", "query", True, "DateLike", "date", False, None, None, 40),
            ("to_date", "query", True, "DateLike", "date", False, None, None, 28),
            ("market", "query", False, "str", "string", False, None, None, 76),
            ("series", "query", False, "str", "string", False, None, None, 148),
            ("source", "query", False, "str", "string", False, None, None, 211),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "stock", ("namespace", "identifier"), "altdata"),
        "electricity_retail_share",
    ),
    (
        "enterprise_stock_altdata_electricity_sales_retrieve",
        "GET",
        "/api/v11/enterprise/stock/{namespace}/{identifier}/altdata/electricity_sales/",
        "enterprise",
        "Retail electricity sales, revenue and customers by utility.",
        "What each US investor-owned electric utility sold to its own customers each "
        "month: megawatt-hours, revenue and customer counts for residential, commercial "
        "and industrial customers and in total, from the Energy Information "
        "Administration's monthly Form EIA-861M.\n"
        "\n"
        "A regulated utility's quarter is volumes times rates, and the volumes are here "
        "about eight weeks after each month ends: Florida Power & Light's September "
        "megawatt-hours are published in late November, against a fourth-quarter report "
        "in late January. Customer counts show service-territory growth, and in a state "
        "without retail choice commercial and industrial megawatt-hours show new large "
        "load, data centers included.\n"
        "\n"
        "Request it for one listing and you get every operating utility ORTEX attributes "
        "to that parent, each row naming the utility by its EIA number, so Duke Energy "
        "returns its Carolinas, Progress, Florida and Indiana utilities separately.",
        (
            ("namespace", "path", True, "str", "string", False, None, None, 281),
            ("identifier", "path", True, "str", "string", False, None, None, 277),
            ("from_date", "query", True, "DateLike", "date", False, None, None, 40),
            ("to_date", "query", True, "DateLike", "date", False, None, None, 28),
            ("market", "query", False, "str", "string", False, None, None, 86),
            ("series", "query", False, "str", "string", False, None, None, 147),
            ("source", "query", False, "str", "string", False, None, None, 191),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "stock", ("namespace", "identifier"), "altdata"),
        "electricity_sales",
    ),
    (
        "enterprise_stock_altdata_fda_regulatory_events_retrieve",
        "GET",
        "/api/v11/enterprise/stock/{namespace}/{identifier}/altdata/fda_regulatory_events/",
        "enterprise",
        "FDA complete response letters, warning letters and first generics.",
        "Regulatory events that happen to a named drug company on a named day, from the "
        "US Food and Drug Administration: Complete Response Letters refusing to approve "
        "an application as filed, warning letters about how a plant is run, and first "
        "generic approvals against a brand-name medicine, with the brand's exposure "
        "recorded against the company that loses exclusivity.\n"
        "\n"
        "A Complete Response Letter is the hardest single negative event a drug developer"
        " can receive, and until the FDA began publishing them in 2025 the only account "
        "of one was the sponsor's own press release. A warning letter precedes import "
        "alerts and delayed approvals at the named site. A first generic is the day a "
        "brand's US revenue starts to erode.\n"
        "\n"
        "Each reading is an event count on its date for the company named, so a request "
        "for one ticker is that company's regulatory history in a single call.",
        (
            ("namespace", "path", True, "str", "string", False, None, None, 281),
            ("identifier", "path", True, "str", "string", False, None, None, 277),
            ("from_date", "query", True, "DateLike", "date", False, None, None, 40),
            ("to_date", "query", True, "DateLike", "date", False, None, None, 28),
            ("market", "query", False, "str", "string", False, None, None, 86),
            ("series", "query", False, "str", "string", False, None, None, 108),
            ("source", "query", False, "str", "string", False, None, None, 195),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "stock", ("namespace", "identifier"), "altdata"),
        "fda_regulatory_events",
    ),
    (
        "enterprise_stock_altdata_federal_awards_retrieve",
        "GET",
        "/api/v11/enterprise/stock/{namespace}/{identifier}/altdata/federal_awards/",
        "enterprise",
        "US federal contract and grant awards.",
        "Federal money obligated to each corporate group every day, from USAspending.gov:"
        " net contract obligations and the number of new contracts, and separately net "
        "grant obligations and the number of new grants, summed across every subsidiary "
        "the government records under the same parent.\n"
        "\n"
        "An obligation is the government committing money to a contractor, which the "
        "contractor books as revenue as it performs. This is backlog arriving, weeks to a"
        " quarter before the company reports it, for defence primes, government IT and "
        "services firms, government health contractors and federal construction names.",
        (
            ("namespace", "path", True, "str", "string", False, None, None, 281),
            ("identifier", "path", True, "str", "string", False, None, None, 277),
            ("from_date", "query", True, "DateLike", "date", False, None, None, 40),
            ("to_date", "query", True, "DateLike", "date", False, None, None, 28),
            ("market", "query", False, "str", "string", False, None, None, 86),
            ("series", "query", False, "str", "string", False, None, None, 110),
            ("source", "query", False, "str", "string", False, None, None, 235),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "stock", ("namespace", "identifier"), "altdata"),
        "federal_awards",
    ),
    (
        "enterprise_stock_altdata_filing_red_flags_retrieve",
        "GET",
        "/api/v11/enterprise/stock/{namespace}/{identifier}/altdata/filing_red_flags/",
        "enterprise",
        "Late filings, SEC comment letters, delistings and red-flag 8-Ks.",
        "The filings a US company would rather not make, one reading per company, kind "
        "and day: notices that an annual or quarterly report will be late (Form 12b-25, "
        "NT 10-K and NT 10-Q), letters from the SEC's reviewers and the company's "
        "replies, exchange notices removing its shares from listing (Form 25-NSE), and "
        "8-Ks reporting an auditor change, financial statements that can no longer be "
        "relied on, a listing-standard notice, an accelerated debt obligation, an "
        "impairment, a cyber incident or a bankruptcy.\n"
        "\n"
        "A late-filing notice is the cleanest single warning in the set: companies that "
        "cannot file on time restate, and lose their listing, far more often than their "
        "peers, and the notice is public the day the deadline is missed.",
        (
            ("namespace", "path", True, "str", "string", False, None, None, 281),
            ("identifier", "path", True, "str", "string", False, None, None, 277),
            ("from_date", "query", True, "DateLike", "date", False, None, None, 40),
            ("to_date", "query", True, "DateLike", "date", False, None, None, 28),
            ("market", "query", False, "str", "string", False, None, None, 86),
            ("series", "query", False, "str", "string", False, None, None, 128),
            ("source", "query", False, "str", "string", False, None, None, 187),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "stock", ("namespace", "identifier"), "altdata"),
        "filing_red_flags",
    ),
    (
        "enterprise_stock_altdata_futures_broker_financials_retrieve",
        "GET",
        "/api/v11/enterprise/stock/{namespace}/{identifier}/altdata/futures_broker_financials/",
        "enterprise",
        "Futures broker capital and customer funds.",
        "What each registered US futures commission merchant holds, monthly, from the "
        "Commodity Futures Trading Commission: adjusted net capital and the excess over "
        "the regulatory minimum, customers' assets in segregation and the excess above "
        "what is required, the Part 30 secured amount for foreign futures, and cleared-"
        "swap customer collateral.\n"
        "\n"
        "Customers' assets in segregation is client money sitting in a broker's futures "
        "business, so this is a monthly, firm-level read on client balances at "
        "Interactive Brokers, Schwab's futures arm, StoneX and Marex weeks before any of "
        "them files a 10-Q.\n"
        "\n"
        "Excess net capital is the cushion over the regulatory minimum, and it is where a"
        " firm under strain shows first.",
        (
            ("namespace", "path", True, "str", "string", False, None, None, 281),
            ("identifier", "path", True, "str", "string", False, None, None, 277),
            ("from_date", "query", True, "DateLike", "date", False, None, None, 40),
            ("to_date", "query", True, "DateLike", "date", False, None, None, 28),
            ("market", "query", False, "str", "string", False, None, None, 86),
            ("series", "query", False, "str", "string", False, None, None, 112),
            ("source", "query", False, "str", "string", False, None, None, 177),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "stock", ("namespace", "identifier"), "altdata"),
        "futures_broker_financials",
    ),
    (
        "enterprise_stock_altdata_game_licenses_retrieve",
        "GET",
        "/api/v11/enterprise/stock/{namespace}/{identifier}/altdata/game_licenses/",
        "enterprise",
        "Online game license approvals by operator.",
        "Every online game approved for sale in mainland China, counted per operating "
        "company and per approval batch, from the National Press and Publication "
        "Administration's monthly approval lists. Domestic and imported titles are "
        "counted separately.\n"
        "\n"
        "An approval number is the legal prerequisite to monetize a game in China, so an "
        "operator's approvals are its launch pipeline: whether Tencent, NetEase, Bilibili"
        " or 37 Interactive had titles in this month's batch is public on the day the "
        "list is posted, quarters before any launch reaches revenue.\n"
        "\n"
        "Each batch's national count is the number of titles on the regulator's list, and"
        " a list is only read when its own row numbering runs without a gap.",
        (
            ("namespace", "path", True, "str", "string", False, None, None, 281),
            ("identifier", "path", True, "str", "string", False, None, None, 277),
            ("from_date", "query", True, "DateLike", "date", False, None, None, 40),
            ("to_date", "query", True, "DateLike", "date", False, None, None, 28),
            ("market", "query", False, "str", "string", False, None, None, 68),
            ("series", "query", False, "str", "string", False, None, None, 114),
            ("source", "query", False, "str", "string", False, None, None, 208),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "stock", ("namespace", "identifier"), "altdata"),
        "game_licenses",
    ),
    (
        "enterprise_stock_altdata_gaming_revenue_retrieve",
        "GET",
        "/api/v11/enterprise/stock/{namespace}/{identifier}/altdata/gaming_revenue/",
        "enterprise",
        "US sports betting and online casino revenue by operator.",
        "What each online sportsbook and online casino took from players, state by state,"
        " as the state regulators publish it: New Jersey's internet gaming win and online"
        " sportsbook revenue by brand, New York's weekly mobile sports handle and gross "
        "gaming revenue by operator, and Massachusetts's handle, revenue and taxable "
        "revenue by operator. Pennsylvania publishes by casino licence, not by brand, so "
        "its rows are served only by the market-level gaming_revenue endpoint (see "
        "coverage).\n"
        "\n"
        "A regulator prints these two to six weeks after the month, and New York every "
        "week, so DraftKings' and FanDuel's share of the two largest online states is "
        "public a quarter before either company's revenue line is. A brand maps to its "
        "listed parent: BetMGM to MGM Resorts and Entain in equal halves, FanDuel to "
        "Flutter, Caesars Sportsbook to Caesars; Fanatics, bet365 and Hard Rock have no "
        "listed parent and are left in the file under their own names.\n"
        "\n"
        "Request it for one listing and you get every state ORTEX counts that operator "
        "in, each row naming its own state in ``market`` (``US-NJ``, ``US-NY``, ``US-"
        "MA``) and the brand in ``entityRef``.",
        (
            ("namespace", "path", True, "str", "string", False, None, None, 281),
            ("identifier", "path", True, "str", "string", False, None, None, 277),
            ("from_date", "query", True, "DateLike", "date", False, None, None, 40),
            ("to_date", "query", True, "DateLike", "date", False, None, None, 28),
            ("market", "query", False, "str", "string", False, None, None, 82),
            ("series", "query", False, "str", "string", False, None, None, 136),
            ("source", "query", False, "str", "string", False, None, None, 234),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "stock", ("namespace", "identifier"), "altdata"),
        "gaming_revenue",
    ),
    (
        "enterprise_stock_altdata_holder_distribution_retrieve",
        "GET",
        "/api/v11/enterprise/stock/{namespace}/{identifier}/altdata/holder_distribution/",
        "enterprise",
        "Shareholder counts by holding size.",
        "Weekly shareholder distribution for every Taiwanese listed share: how many "
        "accounts hold it, how many hold fewer than 50 lots (50,000 shares) and what "
        "share of the stock they own, and how many hold over 400 and over 1,000 lots and "
        "what share those large holders own.\n"
        "\n"
        "It is the clearest public read on who is buying a Taiwanese stock. Accounts are "
        "counted once per holder, so a rising small-holder count is more people, not more"
        " trades: small holders adding while the price falls is retail buying the dip, "
        "and large holders adding week after week is accumulation.",
        (
            ("namespace", "path", True, "str", "string", False, None, None, 281),
            ("identifier", "path", True, "str", "string", False, None, None, 277),
            ("from_date", "query", True, "DateLike", "date", False, None, None, 40),
            ("to_date", "query", True, "DateLike", "date", False, None, None, 28),
            ("market", "query", False, "str", "string", False, None, None, 80),
            ("series", "query", False, "str", "string", False, None, None, 124),
            ("source", "query", False, "str", "string", False, None, None, 226),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "stock", ("namespace", "identifier"), "altdata"),
        "holder_distribution",
    ),
    (
        "enterprise_stock_altdata_insider_clusters_retrieve",
        "GET",
        "/api/v11/enterprise/stock/{namespace}/{identifier}/altdata/insider_clusters/",
        "enterprise",
        "Insider buying and selling clusters.",
        "The days on which two or more officers or directors of a US company had bought "
        "its shares, or sold them, within the previous 30 days: how many people, how many"
        " dollars, who they are, and whether any buyer is buying the company for the "
        "first time in four years.\n"
        "\n"
        "Several insiders spending their own money in the same few weeks is the insider "
        "pattern the research rates most highly, and it is rarer than a single large "
        "purchase. When UnitedHealth's shares fell in May 2025, five insiders bought "
        "between 14 and 16 May, the chief executive alone for $25.0m: this endpoint reads"
        " 2 insiders on the 14th, 3 on the 15th and 5, for $31.6m, on the 16th.",
        (
            ("namespace", "path", True, "str", "string", False, None, None, 281),
            ("identifier", "path", True, "str", "string", False, None, None, 277),
            ("from_date", "query", True, "DateLike", "date", False, None, None, 40),
            ("to_date", "query", True, "DateLike", "date", False, None, None, 28),
            ("market", "query", False, "str", "string", False, None, None, 86),
            ("series", "query", False, "str", "string", False, None, None, 97),
            ("source", "query", False, "str", "string", False, None, None, 199),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "stock", ("namespace", "identifier"), "altdata"),
        "insider_clusters",
    ),
    (
        "enterprise_stock_altdata_insurance_premiums_retrieve",
        "GET",
        "/api/v11/enterprise/stock/{namespace}/{identifier}/altdata/insurance_premiums/",
        "enterprise",
        "Insurance premiums by insurer.",
        "Monthly premium written by every insurer licensed in India, from the regulator's"
        " own two statements: first-year premium, policies sold, lives covered and sum "
        "assured for the life insurers, and gross direct premium for the general, health "
        "and specialized insurers, each with its year-to-date market share.\n"
        "\n"
        "It is the whole listed Indian insurance sector's top line, a month at a time, "
        "seven to seventeen days after the month closes. HDFC Life, SBI Life, ICICI "
        "Prudential, ICICI Lombard, Star Health and New India Assurance report quarterly;"
        " the Insurance Regulatory and Development Authority of India publishes their "
        "months in between.\n"
        "\n"
        "The industry total is stored beside the insurers, so a company's growth can be "
        "read against the market's in the same call.",
        (
            ("namespace", "path", True, "str", "string", False, None, None, 281),
            ("identifier", "path", True, "str", "string", False, None, None, 277),
            ("from_date", "query", True, "DateLike", "date", False, None, None, 40),
            ("to_date", "query", True, "DateLike", "date", False, None, None, 28),
            ("market", "query", False, "str", "string", False, None, None, 74),
            ("series", "query", False, "str", "string", False, None, None, 129),
            ("source", "query", False, "str", "string", False, None, None, 203),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "stock", ("namespace", "identifier"), "altdata"),
        "insurance_premiums",
    ),
    (
        "enterprise_stock_altdata_layoff_notices_retrieve",
        "GET",
        "/api/v11/enterprise/stock/{namespace}/{identifier}/altdata/layoff_notices/",
        "enterprise",
        "WARN Act layoff and plant-closure notices.",
        "Advance notices of mass layoffs and plant closures that US employers must file "
        "with a state workforce agency under the federal WARN Act: how many notices a "
        "company filed on a date, and how many employees they cover, with the site, "
        "whether it is a closure or a layoff, and the date the cuts take effect.\n"
        "\n"
        "A WARN notice is filed at least 60 days before the jobs go, so it arrives ahead "
        "of the layoff itself, the unemployment claims that follow and usually any "
        "mention on an earnings call. No federal database of these notices exists; each "
        "state publishes its own.\n"
        "\n"
        "Readings are kept per state, in ``entityRef`` as the state code and the "
        "employer's name as the state wrote it, so a company filing in two states on one "
        "day keeps both.",
        (
            ("namespace", "path", True, "str", "string", False, None, None, 281),
            ("identifier", "path", True, "str", "string", False, None, None, 277),
            ("from_date", "query", True, "DateLike", "date", False, None, None, 40),
            ("to_date", "query", True, "DateLike", "date", False, None, None, 28),
            ("market", "query", False, "str", "string", False, None, None, 86),
            ("series", "query", False, "str", "string", False, None, None, 162),
            ("source", "query", False, "str", "string", False, None, None, 239),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "stock", ("namespace", "identifier"), "altdata"),
        "layoff_notices",
    ),
    (
        "enterprise_stock_altdata_listing_risk_retrieve",
        "GET",
        "/api/v11/enterprise/stock/{namespace}/{identifier}/altdata/listing_risk/",
        "enterprise",
        "Listing risk: exchange deficiency lists, trading halts and ORTEX listing status.",
        "Where a US-listed security stands on the road to delisting. A company that falls"
        " below its exchange's continued-listing standards is notified and then listed "
        "publicly by Nasdaq or NYSE until it cures the deficiency or is removed; along "
        "the way its shares may be halted by the exchange or the SEC. This dataset holds "
        "each step: the deficiency notices by kind, the trading halts by kind, and "
        "ORTEX's combined listing status and event timeline for the security.\n"
        "\n"
        "It is the reverse-split and delisting watchlist. A share-price deficiency starts"
        " a clock that most companies stop with a reverse split, and a regulatory halt "
        "that runs for weeks usually ends in a Form 25. A halt is here within minutes of "
        "being called. A deficiency usually reaches the company's own 8-K first: Item "
        "3.01 is due within four business days of the notice, and Nasdaq lists a company "
        "five business days after it. What the lists add is the state day by day: who is "
        "still deficient, in what and for how long. Neither exchange keeps a history of "
        "its list, so that state exists only from the day ORTEX began capturing it.\n"
        "\n"
        "Start with ``listing_status``: 1 on a non-compliance list, 2 under an unresumed "
        "regulatory halt, 3 delisting notice filed by the exchange, with ``valueText`` "
        "stating every condition that holds. ``listing_risk_events`` is the timeline "
        "across the exchange lists, the halt feed and the company's SEC filings.",
        (
            ("namespace", "path", True, "str", "string", False, None, None, 281),
            ("identifier", "path", True, "str", "string", False, None, None, 277),
            ("from_date", "query", True, "DateLike", "date", False, None, None, 40),
            ("to_date", "query", True, "DateLike", "date", False, None, None, 28),
            ("market", "query", False, "str", "string", False, None, None, 86),
            ("series", "query", False, "str", "string", False, None, None, 130),
            ("source", "query", False, "str", "string", False, None, None, 217),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "stock", ("namespace", "identifier"), "altdata"),
        "listing_risk",
    ),
    (
        "enterprise_stock_altdata_llm_token_prices_retrieve",
        "GET",
        "/api/v11/enterprise/stock/{namespace}/{identifier}/altdata/llm_token_prices/",
        "enterprise",
        "LLM token prices of a listed company's own models.",
        "The per-company view of LLM token prices: the list price on OpenRouter, per "
        "million tokens, of the models a listed company authored. The input, output and "
        "cached-input price and the context window of each model on OpenRouter's public "
        "list, the company's median and cheapest price and its model count, and its own "
        "API's list prices from LiteLLM's open price file.\n"
        "\n"
        "A model belongs to a company only where the company is its author: Google, "
        "Microsoft, Amazon, Meta, NVIDIA, IBM, Alibaba, Baidu, Tencent and Xiaomi. "
        "OpenAI's and Anthropic's models belong to no listing, whatever a listed company "
        "owns of those labs.\n"
        "\n"
        "For a model the company sells itself the OpenRouter price is the company's own. "
        "For an open-weight model (Llama, Gemma, Phi, Nemotron, Granite, the open Qwen "
        "models) it is the price of the provider hosting it, not one the company set; the"
        " company's own API prices are the ``list_`` series.\n"
        "\n"
        "These are the same observations as in the full list, served by the market-level "
        "llm_token_prices endpoint, which also carries every private lab's models, the "
        "price tiers and the ORTEX token price index. Use that endpoint for the market "
        "and this one for a company.",
        (
            ("namespace", "path", True, "str", "string", False, None, None, 281),
            ("identifier", "path", True, "str", "string", False, None, None, 277),
            ("from_date", "query", True, "DateLike", "date", False, None, None, 40),
            ("to_date", "query", True, "DateLike", "date", False, None, None, 28),
            ("market", "query", False, "str", "string", False, None, None, 71),
            ("series", "query", False, "str", "string", False, None, None, 142),
            ("source", "query", False, "str", "string", False, None, None, 204),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "stock", ("namespace", "identifier"), "altdata"),
        "llm_token_prices",
    ),
    (
        "enterprise_stock_altdata_llm_token_volume_retrieve",
        "GET",
        "/api/v11/enterprise/stock/{namespace}/{identifier}/altdata/llm_token_volume/",
        "enterprise",
        "LLM token volume of a listed company's own models.",
        "The per-company view of LLM token volume: tokens processed through OpenRouter "
        "each day by a listed company's own models, per model and for the company as "
        "author.\n"
        "\n"
        "A model belongs to a company only where the company is its author (Google, "
        "Microsoft, Amazon, Meta, NVIDIA, IBM, Alibaba, Baidu, Tencent, Xiaomi). These "
        "are the same observations as in the full list, served by the market-level "
        "llm_token_volume endpoint, which also carries every private lab's models and the"
        " day's total.",
        (
            ("namespace", "path", True, "str", "string", False, None, None, 281),
            ("identifier", "path", True, "str", "string", False, None, None, 277),
            ("from_date", "query", True, "DateLike", "date", False, None, None, 40),
            ("to_date", "query", True, "DateLike", "date", False, None, None, 28),
            ("market", "query", False, "str", "string", False, None, None, 71),
            ("series", "query", False, "str", "string", False, None, None, 92),
            ("source", "query", False, "str", "string", False, None, None, 214),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "stock", ("namespace", "identifier"), "altdata"),
        "llm_token_volume",
    ),
    (
        "enterprise_stock_altdata_medical_devices_retrieve",
        "GET",
        "/api/v11/enterprise/stock/{namespace}/{identifier}/altdata/medical_devices/",
        "enterprise",
        "Medical device clearances and recalls.",
        "FDA medical device clearances and recalls, weekly, by manufacturer. A 510(k) "
        "clearance is a product entering the US market; a recall is one leaving it, or "
        "being corrected in the field. Both are published by the regulator on its own "
        "schedule and neither waits for the company to mention it.\n"
        "\n"
        "Clearance counts are a forward read on a device maker's product cycle - "
        "approvals precede revenue by quarters. Recalls are the opposite: a cluster on "
        "one manufacturer is a quality problem that has already happened and will show up"
        " later as returns, litigation or a pulled product line.\n"
        "\n"
        "Devices map to the manufacturer named on the filing, so a request for one ticker"
        " returns the clearances and recalls ORTEX attributes to that company.",
        (
            ("namespace", "path", True, "str", "string", False, None, None, 281),
            ("identifier", "path", True, "str", "string", False, None, None, 277),
            ("from_date", "query", True, "DateLike", "date", False, None, None, 40),
            ("to_date", "query", True, "DateLike", "date", False, None, None, 28),
            ("market", "query", False, "str", "string", False, None, None, 86),
            ("series", "query", False, "str", "string", False, None, None, 113),
            ("source", "query", False, "str", "string", False, None, None, 213),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "stock", ("namespace", "identifier"), "altdata"),
        "medical_devices",
    ),
    (
        "enterprise_stock_altdata_mine_production_retrieve",
        "GET",
        "/api/v11/enterprise/stock/{namespace}/{identifier}/altdata/mine_production/",
        "enterprise",
        "Copper and molybdenum production by mine, and US mine output and safety by company.",
        "Copper produced at each Chilean mine every month since January 2014, and "
        "molybdenum at each producer every month since January 2000, as reported to "
        "Cochilco, the Chilean state copper commission.\n"
        "\n"
        "Chile is roughly a quarter of world mined copper, and this is the only place its"
        " output is published mine by mine. That is a monthly read on the operating "
        "assets behind BHP, Anglo American, Glencore, Antofagasta, Lundin, Teck and "
        "Freeport, six to fourteen weeks before any of them reports the quarter.\n"
        "\n"
        "Molybdenum is here because it is the by-product credit that moves Antofagasta's "
        "and Freeport's unit costs.\n"
        "\n"
        "Brazil is here through its mining royalty, the CFEM: every listed miner's "
        "royalty payments each month since 2002, in total and per mineral with the tonnes"
        " it was paid on, from the mining agency ANM. The royalty is a fixed share of "
        "gross sales, so it reads as monthly sales for Vale, CSN Mineração, Usiminas, "
        "Anglo American's Minas-Rio and the other miners months before they report.",
        (
            ("namespace", "path", True, "str", "string", False, None, None, 281),
            ("identifier", "path", True, "str", "string", False, None, None, 277),
            ("from_date", "query", True, "DateLike", "date", False, None, None, 40),
            ("to_date", "query", True, "DateLike", "date", False, None, None, 28),
            ("market", "query", False, "str", "string", False, None, None, 62),
            ("series", "query", False, "str", "string", False, None, None, 104),
            ("source", "query", False, "str", "string", False, None, None, 182),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "stock", ("namespace", "identifier"), "altdata"),
        "mine_production",
    ),
    (
        "enterprise_stock_altdata_monthly_revenue_retrieve",
        "GET",
        "/api/v11/enterprise/stock/{namespace}/{identifier}/altdata/monthly_revenue/",
        "enterprise",
        "Monthly revenue disclosures.",
        "Monthly revenue disclosures from Taiwan-listed companies. Taiwanese rules "
        "require every issuer to publish its revenue for the prior month within ten days "
        "of month end - so a quarter's top line is knowable in three instalments, the "
        "first of which lands roughly seven weeks before any quarterly report.\n"
        "\n"
        "The value is mostly in the read-through. A large share of these issuers are "
        "contract manufacturers and component suppliers to much bigger non-Taiwanese "
        "companies, and their monthly revenue is a direct measurement of their customers'"
        " build rates. The Taiwan tape is where a supply chain shows its hand.\n"
        "\n"
        "Served with the reported level plus the year-on-year, month-on-month and "
        "cumulative-to-date figures, so the seasonality can be handled without "
        "recomputing it.",
        (
            ("namespace", "path", True, "str", "string", False, None, None, 281),
            ("identifier", "path", True, "str", "string", False, None, None, 277),
            ("from_date", "query", True, "DateLike", "date", False, None, None, 40),
            ("to_date", "query", True, "DateLike", "date", False, None, None, 28),
            ("market", "query", False, "str", "string", False, None, None, 80),
            ("series", "query", False, "str", "string", False, None, None, 135),
            ("source", "query", False, "str", "string", False, None, None, 225),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "stock", ("namespace", "identifier"), "altdata"),
        "monthly_revenue",
    ),
    (
        "enterprise_stock_altdata_mortgage_originations_retrieve",
        "GET",
        "/api/v11/enterprise/stock/{namespace}/{identifier}/altdata/mortgage_originations/",
        "enterprise",
        "VA home-loan volume by lender.",
        "Home loans guaranteed by the US Department of Veterans Affairs each month, per "
        "lender, split into purchase loans, cash-out refinances and interest-rate "
        "reduction refinances (IRRRL), with the dollar volume alongside.\n"
        "\n"
        "The VA publishes about eight days after the month closes, five to seven weeks "
        "before Rocket, UWM, loanDepot and the other listed originators report the same "
        "quarter, which makes it the earliest per-company read on US origination volume "
        "there is.\n"
        "\n"
        "The IRRRL column is the interesting one. A streamline refinance needs no "
        "appraisal and no income documents, so its volume spikes within weeks of rates "
        "falling far enough, before it shows up in anyone's guidance.",
        (
            ("namespace", "path", True, "str", "string", False, None, None, 281),
            ("identifier", "path", True, "str", "string", False, None, None, 277),
            ("from_date", "query", True, "DateLike", "date", False, None, None, 40),
            ("to_date", "query", True, "DateLike", "date", False, None, None, 28),
            ("market", "query", False, "str", "string", False, None, None, 86),
            ("series", "query", False, "str", "string", False, None, None, 131),
            ("source", "query", False, "str", "string", False, None, None, 237),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "stock", ("namespace", "identifier"), "altdata"),
        "mortgage_originations",
    ),
    (
        "enterprise_stock_altdata_nuclear_output_retrieve",
        "GET",
        "/api/v11/enterprise/stock/{namespace}/{identifier}/altdata/nuclear_output/",
        "enterprise",
        "Nuclear power output.",
        "Daily operating power of every commercial nuclear reactor in the United States, "
        "as reported by the Nuclear Regulatory Commission each morning for the previous "
        "day, mapped to the utility that operates it.\n"
        "\n"
        "A utility does not announce an outage. The regulator publishes the reactor's "
        "output every morning regardless, as a percentage of rated capacity - so a unit "
        "dropping to zero is public the next day, months before it appears in a quarterly"
        " generation figure. Unplanned outages are the signal; scheduled refuelling, "
        "which happens on a known cadence in spring and autumn, is not.\n"
        "\n"
        "Reactors map to their operating utility, so several units roll up to one listed "
        "company and a request for one ticker returns the whole fleet.",
        (
            ("namespace", "path", True, "str", "string", False, None, None, 281),
            ("identifier", "path", True, "str", "string", False, None, None, 277),
            ("from_date", "query", True, "DateLike", "date", False, None, None, 40),
            ("to_date", "query", True, "DateLike", "date", False, None, None, 28),
            ("market", "query", False, "str", "string", False, None, None, 86),
            ("series", "query", False, "str", "string", False, None, None, 160),
            ("source", "query", False, "str", "string", False, None, None, 209),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "stock", ("namespace", "identifier"), "altdata"),
        "nuclear_output",
    ),
    (
        "enterprise_stock_altdata_observations_retrieve",
        "GET",
        "/api/v11/enterprise/stock/{namespace}/{identifier}/altdata/observations/",
        "enterprise",
        "Alt Data observations.",
        "Raw alternative-data observations for one instrument and one series.",
        (
            ("namespace", "path", True, "str", "string", False, None, None, 281),
            ("identifier", "path", True, "str", "string", False, None, None, 277),
            ("from_date", "query", True, "DateLike", "date", False, None, None, 40),
            ("to_date", "query", True, "DateLike", "date", False, None, None, 28),
            ("series", "query", True, "str", "string", False, None, None, 275),
            ("source", "query", False, "str", "string", False, None, None, 273),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "stock", ("namespace", "identifier"), "altdata"),
        "observations",
    ),
    (
        "enterprise_stock_altdata_oil_gas_production_retrieve",
        "GET",
        "/api/v11/enterprise/stock/{namespace}/{identifier}/altdata/oil_gas_production/",
        "enterprise",
        "Oil and gas production by operator and field.",
        "Monthly oil and gas production per operated asset, from two petroleum regulators"
        " that publish it: the US Bureau of Safety and Environmental Enforcement for the "
        "Gulf of Mexico, from the Form OGOR-A returns every operator files, and Norway's "
        "Offshore Directorate (Sodir) for every producing field on the Norwegian shelf.\n"
        "\n"
        "For Equinor, Aker BP, Var Energi and the other Norwegian producers this is close"
        " to revenue itself, field by field and monthly, against quarterly reporting. For"
        " Shell, BP, Chevron, Occidental, Talos and Murphy it is Gulf of Mexico volumes "
        "about two months after the month, including storm shut-ins, before any of them "
        "reports the quarter.\n"
        "\n"
        "Sodir's field production is attributed to the company that operated each field "
        "in that month from Sodir's own operator history, so a change of operator moves "
        "the volumes on the right date.",
        (
            ("namespace", "path", True, "str", "string", False, None, None, 281),
            ("identifier", "path", True, "str", "string", False, None, None, 277),
            ("from_date", "query", True, "DateLike", "date", False, None, None, 40),
            ("to_date", "query", True, "DateLike", "date", False, None, None, 28),
            ("market", "query", False, "str", "string", False, None, None, 79),
            ("series", "query", False, "str", "string", False, None, None, 96),
            ("source", "query", False, "str", "string", False, None, None, 168),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "stock", ("namespace", "identifier"), "altdata"),
        "oil_gas_production",
    ),
    (
        "enterprise_stock_altdata_operating_previews_retrieve",
        "GET",
        "/api/v11/enterprise/stock/{namespace}/{identifier}/altdata/operating_previews/",
        "enterprise",
        "Brazilian issuers' operating previews, material facts and results releases.",
        "The day each B3-listed company filed an operating preview, a material fact or a "
        "results release with Brazil's securities regulator, CVM, with a link to the "
        "document. Brazilian homebuilders publish sales and launch previews, oil "
        "producers monthly barrels, toll-road and airline operators traffic, insurers a "
        "monthly sector report, all through the same filing system and weeks before the "
        "quarter.\n"
        "\n"
        "When a company files is itself the signal: a preview that is late, early or "
        "missing breaks a rhythm the company set.",
        (
            ("namespace", "path", True, "str", "string", False, None, None, 281),
            ("identifier", "path", True, "str", "string", False, None, None, 277),
            ("from_date", "query", True, "DateLike", "date", False, None, None, 40),
            ("to_date", "query", True, "DateLike", "date", False, None, None, 28),
            ("market", "query", False, "str", "string", False, None, None, 64),
            ("series", "query", False, "str", "string", False, None, None, 93),
            ("source", "query", False, "str", "string", False, None, None, 183),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "stock", ("namespace", "identifier"), "altdata"),
        "operating_previews",
    ),
    (
        "enterprise_stock_altdata_power_generation_retrieve",
        "GET",
        "/api/v11/enterprise/stock/{namespace}/{identifier}/altdata/power_generation/",
        "enterprise",
        "Power plant generation and emissions by owner and operator.",
        "What power plants actually produced each month, in two of the largest "
        "electricity markets. For Brazil, the electricity generated by every plant the "
        "grid operator dispatches, in megawatt-hours, and the same totaled by the company"
        " that owns each plant, from the Operador Nacional do Sistema Eletrico's "
        "verified-generation data joined to ANEEL's plant registry. For the United "
        "States, the gross load, operating hours, fuel burned and carbon dioxide, sulphur"
        " dioxide and nitrogen oxides emitted by every fossil-fuelled generating unit "
        "above 25 MW, and gross load, carbon dioxide and capacity factor totaled by the "
        "company operating each unit, from the Environmental Protection Agency's Clean "
        "Air Markets Program Data.\n"
        "\n"
        "Brazil's is the earliest public read on hydro dispatch and thermal call-ups, the"
        " two things that decide a Brazilian generator's quarter, months before "
        "Eletrobras, Engie Brasil, CPFL, Copel and the other listed generators report. "
        "The EPA's is unit-level output for essentially the whole US thermal fleet, which"
        " no utility's own reporting breaks out: how hard Vistra's, NRG's or Duke "
        "Energy's gas and coal units ran, and whether a fleet is switching between them.\n"
        "\n"
        "For Japan, the electricity every licensed generator produced each month across "
        "its whole fleet, with the national total, from the Agency for Natural Resources "
        "and Energy's Electric Power Survey: a utility's jump is usually a nuclear unit "
        "restarting or returning from inspection.\n"
        "\n"
        "Brazilian ownership comes from the regulator's own registry rather than a hand-"
        "written list, so a plant's output attaches to the company that holds it. US "
        "units attach to the company operating them for the whole month, from that year's"
        " EPA register.",
        (
            ("namespace", "path", True, "str", "string", False, None, None, 281),
            ("identifier", "path", True, "str", "string", False, None, None, 277),
            ("from_date", "query", True, "DateLike", "date", False, None, None, 40),
            ("to_date", "query", True, "DateLike", "date", False, None, None, 28),
            ("market", "query", False, "str", "string", False, None, None, 63),
            ("series", "query", False, "str", "string", False, None, None, 144),
            ("source", "query", False, "str", "string", False, None, None, 212),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "stock", ("namespace", "identifier"), "altdata"),
        "power_generation",
    ),
    (
        "enterprise_stock_altdata_prescription_volumes_retrieve",
        "GET",
        "/api/v11/enterprise/stock/{namespace}/{identifier}/altdata/prescription_volumes/",
        "enterprise",
        "Medicaid prescription volumes by manufacturer.",
        "What US state Medicaid programs actually paid for, per drug manufacturer, every "
        "quarter: prescriptions, units dispensed and dollars reimbursed, from the Centers"
        " for Medicare & Medicaid Services' State Drug Utilization Data.\n"
        "\n"
        "The first five digits of a national drug code identify the labeler, the company "
        "that puts the product on the market, so the file aggregates cleanly to "
        "manufacturers. It is the largest free, product-level quantity-and-price view of "
        "the US drug market, and it front-runs GLP-1 volume, insulin share, biosimilar "
        "uptake and generic erosion for companies that report the same volumes much "
        "later.\n"
        "\n"
        "The all-manufacturer prescription total is published from the same file, so a "
        "company's Medicaid share is one division away.",
        (
            ("namespace", "path", True, "str", "string", False, None, None, 281),
            ("identifier", "path", True, "str", "string", False, None, None, 277),
            ("from_date", "query", True, "DateLike", "date", False, None, None, 40),
            ("to_date", "query", True, "DateLike", "date", False, None, None, 28),
            ("market", "query", False, "str", "string", False, None, None, 86),
            ("series", "query", False, "str", "string", False, None, None, 134),
            ("source", "query", False, "str", "string", False, None, None, 205),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "stock", ("namespace", "identifier"), "altdata"),
        "prescription_volumes",
    ),
    (
        "enterprise_stock_altdata_private_offerings_retrieve",
        "GET",
        "/api/v11/enterprise/stock/{namespace}/{identifier}/altdata/private_offerings/",
        "enterprise",
        "Private placements from Form D, Regulation A and crowdfunding notices.",
        "Private placements by listed US companies, from the Form D, Regulation A and "
        "crowdfunding notices they file with the SEC: how much the company set out to "
        "raise, how much it had sold and to how many investors when it filed.\n"
        "\n"
        "A Form D is due within 15 days of the first sale, so it often surfaces a "
        "registered direct offering or a warrant placement before the dilution is widely "
        "priced. Can-Fite BioPharma's notice of 10 September 2026 reports $8.3m of "
        "warrants sold to one investor, first sold on 2 September.",
        (
            ("namespace", "path", True, "str", "string", False, None, None, 281),
            ("identifier", "path", True, "str", "string", False, None, None, 277),
            ("from_date", "query", True, "DateLike", "date", False, None, None, 40),
            ("to_date", "query", True, "DateLike", "date", False, None, None, 28),
            ("market", "query", False, "str", "string", False, None, None, 86),
            ("series", "query", False, "str", "string", False, None, None, 139),
            ("source", "query", False, "str", "string", False, None, None, 188),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "stock", ("namespace", "identifier"), "altdata"),
        "private_offerings",
    ),
    (
        "enterprise_stock_altdata_retail_positioning_retrieve",
        "GET",
        "/api/v11/enterprise/stock/{namespace}/{identifier}/altdata/retail_positioning/",
        "enterprise",
        "Retail positioning.",
        "ORTEX Retail Positioning for one instrument, one row per trading day: how retail"
        " investors and traders are leaning on the stock, combined into one consensus, "
        "beside how retail traders are positioned.\n"
        "\n"
        "The consensus brings together how retail traders are positioned, whether the "
        "number of retail holders and the margin borrowed to hold the stock are growing "
        "faster than usual, and whether it is among the most bought or sold, each against"
        " its own history. Every figure is ORTEX's own: a consensus, a score, a rank or a"
        " blend of several sources, never one source's number.",
        (
            ("namespace", "path", True, "str", "string", False, None, None, 281),
            ("identifier", "path", True, "str", "string", False, None, None, 277),
            ("from_date", "query", True, "DateLike", "date", False, None, None, 40),
            ("to_date", "query", True, "DateLike", "date", False, None, None, 28),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "stock", ("namespace", "identifier"), "altdata"),
        "retail_positioning",
    ),
    (
        "enterprise_stock_altdata_retail_power_prices_retrieve",
        "GET",
        "/api/v11/enterprise/stock/{namespace}/{identifier}/altdata/retail_power_prices/",
        "enterprise",
        "Retail electricity plan prices by provider.",
        "What each Texas retail electricity provider is offering households today: the "
        "median plan price at 500, 1,000 and 2,000 kWh of monthly use, the lowest at "
        "1,000 kWh, a 12-month fixed-rate benchmark, the renewable share and the number "
        "of plans, captured every day from Power to Choose, the Public Utility Commission"
        " of Texas's own comparison site.\n"
        "\n"
        "Texas is the largest competitive retail power market in the United States, and "
        "its retailers are brands of listed companies: Reliant, Green Mountain, Cirro and"
        " Direct Energy are NRG, TXU Energy and TriEagle are Vistra, and Constellation "
        "and NextEra's Gexa and Frontier sell beside them. Their posted prices show who "
        "is pricing for growth and who for margin, weeks before retail margins are "
        "reported.\n"
        "\n"
        "The site keeps no history, so the series is ORTEX's own daily captures. Before "
        "them it holds the Internet Archive's 31 captures of the same export, from "
        "October 2014 to October 2019, each dated by its capture time, with nothing in "
        "between.",
        (
            ("namespace", "path", True, "str", "string", False, None, None, 281),
            ("identifier", "path", True, "str", "string", False, None, None, 277),
            ("from_date", "query", True, "DateLike", "date", False, None, None, 40),
            ("to_date", "query", True, "DateLike", "date", False, None, None, 28),
            ("market", "query", False, "str", "string", False, None, None, 84),
            ("series", "query", False, "str", "string", False, None, None, 145),
            ("source", "query", False, "str", "string", False, None, None, 229),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "stock", ("namespace", "identifier"), "altdata"),
        "retail_power_prices",
    ),
    (
        "enterprise_stock_altdata_rideshare_trips_retrieve",
        "GET",
        "/api/v11/enterprise/stock/{namespace}/{identifier}/altdata/rideshare_trips/",
        "enterprise",
        "Ride-hail trips, fares and driver pay by company.",
        "What Uber and Lyft did in New York City each month, from the trip records the "
        "city's Taxi and Limousine Commission makes them file: trips, miles and hours "
        "with a passenger, the fares passengers paid, what drivers were paid, tips, and "
        "the number of vehicles that took at least one dispatch.\n"
        "\n"
        "New York is the largest ride-hail market in the United States and the only one "
        "whose regulator publishes the trips with the company named, so it is the one "
        "place the two companies can be compared on the same count. A month is published "
        "one to two months after it ends, ahead of the quarter it belongs to: in August "
        "2026 the records hold 14.8 million Uber trips and 5.7 million Lyft trips.\n"
        "\n"
        "Request it for Uber or Lyft and each row is that company's month.",
        (
            ("namespace", "path", True, "str", "string", False, None, None, 281),
            ("identifier", "path", True, "str", "string", False, None, None, 277),
            ("from_date", "query", True, "DateLike", "date", False, None, None, 40),
            ("to_date", "query", True, "DateLike", "date", False, None, None, 28),
            ("market", "query", False, "str", "string", False, None, None, 83),
            ("series", "query", False, "str", "string", False, None, None, 159),
            ("source", "query", False, "str", "string", False, None, None, 210),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "stock", ("namespace", "identifier"), "altdata"),
        "rideshare_trips",
    ),
    (
        "enterprise_stock_altdata_securities_broker_financials_retrieve",
        "GET",
        "/api/v11/enterprise/stock/{namespace}/{identifier}/altdata/securities_broker_financials/",
        "enterprise",
        "Securities broker balance sheets and income.",
        "The monthly trial balance every Taiwanese securities firm files with the Taiwan "
        "Stock Exchange: current and non-current assets and liabilities, share capital, "
        "and the income accounts a broker's quarter is made of - brokerage fees, "
        "securities lending, underwriting, dealing gains and futures commissions.\n"
        "\n"
        "The securities arms of Yuanta, Fubon, KGI, SinoPac, Taishin and the other "
        "financial holding companies file monthly while their parents report quarterly, "
        "so the month's brokerage fee income is a firm-level read on Taiwanese trading "
        "commissions weeks before the group reports.\n"
        "\n"
        "A different dataset from ``futures_broker_financials``, which is the US futures "
        "regulator's capital return: this is the exchange's own ledger of what each "
        "securities firm holds and earns.",
        (
            ("namespace", "path", True, "str", "string", False, None, None, 281),
            ("identifier", "path", True, "str", "string", False, None, None, 277),
            ("from_date", "query", True, "DateLike", "date", False, None, None, 40),
            ("to_date", "query", True, "DateLike", "date", False, None, None, 28),
            ("market", "query", False, "str", "string", False, None, None, 80),
            ("series", "query", False, "str", "string", False, None, None, 95),
            ("source", "query", False, "str", "string", False, None, None, 231),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "stock", ("namespace", "identifier"), "altdata"),
        "securities_broker_financials",
    ),
    (
        "enterprise_stock_altdata_share_buybacks_retrieve",
        "GET",
        "/api/v11/enterprise/stock/{namespace}/{identifier}/altdata/share_buybacks/",
        "enterprise",
        "Share buybacks.",
        "US share repurchases as actually executed: dollars spent, shares bought and "
        "authorization remaining, taken from the XBRL facts in each company's 10-Q and "
        "10-K rather than from a buyback announcement.\n"
        "\n"
        "That distinction is the whole dataset. An announcement is a statement of intent,"
        " frequently never acted on and rarely retracted; a filed repurchase figure is "
        "money that left the company. Screening on announcements measures corporate "
        "messaging. Screening on this measures corporate behaviour - and the remaining-"
        "authorization series tells you how much capacity is left before the board has to"
        " say something new.\n"
        "\n"
        "Filers map by CIK to the listed company, and the series runs from roughly 2009, "
        "so there is enough history to ask whether a company does what it says.",
        (
            ("namespace", "path", True, "str", "string", False, None, None, 281),
            ("identifier", "path", True, "str", "string", False, None, None, 277),
            ("from_date", "query", True, "DateLike", "date", False, None, None, 40),
            ("to_date", "query", True, "DateLike", "date", False, None, None, 28),
            ("market", "query", False, "str", "string", False, None, None, 75),
            ("series", "query", False, "str", "string", False, None, None, 146),
            ("source", "query", False, "str", "string", False, None, None, 221),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "stock", ("namespace", "identifier"), "altdata"),
        "share_buybacks",
    ),
    (
        "enterprise_stock_altdata_signals_retrieve",
        "GET",
        "/api/v11/enterprise/stock/{namespace}/{identifier}/altdata/signals/",
        "enterprise",
        "Alt Data signals.",
        "Derived alternative-data signals for one instrument and one series - the "
        "comparable form of the underlying data.\n"
        "\n"
        "Raw values are frequently not comparable. Receivables of $10.9bn against $4.9bn "
        "say nothing without each book's size; a 5.3% charge-off rate means something "
        "different on a subprime book than a prime one. A signal states what the value "
        "was compared against, which is the part that makes it usable in a screen.",
        (
            ("namespace", "path", True, "str", "string", False, None, None, 281),
            ("identifier", "path", True, "str", "string", False, None, None, 277),
            ("from_date", "query", True, "DateLike", "date", False, None, None, 40),
            ("to_date", "query", True, "DateLike", "date", False, None, None, 28),
            ("series", "query", True, "str", "string", False, None, None, 275),
            ("source", "query", False, "str", "string", False, None, None, 273),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "stock", ("namespace", "identifier"), "altdata"),
        "signals",
    ),
    (
        "enterprise_stock_altdata_solar_interconnections_retrieve",
        "GET",
        "/api/v11/enterprise/stock/{namespace}/{identifier}/altdata/solar_interconnections/",
        "enterprise",
        "Solar interconnections by equipment maker and installer.",
        "How many rooftop solar and storage systems were connected to the grid in "
        "California each month, and how much capacity, per inverter maker, module maker "
        "and installer, counted from the project-level interconnection records of Pacific"
        " Gas and Electric, Southern California Edison and San Diego Gas & Electric.\n"
        "\n"
        "California is the largest US residential solar and storage market, and every "
        "system names its equipment. Enphase's and SolarEdge's share of the month's "
        "inverters and Sunrun's and Tesla's installations are counted here about six "
        "weeks after the month, a quarter or two before the companies report shipments "
        "and deployments.\n"
        "\n"
        "Request a listing and each row says which role it counts: ``inverter_systems``, "
        "``module_systems`` or ``installer_systems``, with the capacity beside each.",
        (
            ("namespace", "path", True, "str", "string", False, None, None, 281),
            ("identifier", "path", True, "str", "string", False, None, None, 277),
            ("from_date", "query", True, "DateLike", "date", False, None, None, 40),
            ("to_date", "query", True, "DateLike", "date", False, None, None, 28),
            ("market", "query", False, "str", "string", False, None, None, 81),
            ("series", "query", False, "str", "string", False, None, None, 127),
            ("source", "query", False, "str", "string", False, None, None, 171),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "stock", ("namespace", "identifier"), "altdata"),
        "solar_interconnections",
    ),
    (
        "enterprise_stock_altdata_space_launches_retrieve",
        "GET",
        "/api/v11/enterprise/stock/{namespace}/{identifier}/altdata/space_launches/",
        "enterprise",
        "Orbital launches by provider and satellites in orbit by constellation.",
        "Orbital launches per launch provider each month, with how many succeeded and "
        "failed, and for the large satellite constellations the satellites launched, "
        "reentered and in orbit, from Jonathan McDowell's General Catalog of Artificial "
        "Space Objects (GCAT).\n"
        "\n"
        "Launch cadence is the number rocket companies guide on and are valued on, and it"
        " is public the day a rocket flies, weeks before the quarter is reported. The "
        "count of satellites in orbit is the capacity a constellation operator has to "
        "sell. Rocket Lab flew 19 orbital launches in the first eleven months of 2026; "
        "Amazon Leo, the constellation Amazon called Kuiper until November 2025, stood at"
        " 428 satellites in orbit.\n"
        "\n"
        "Request it for Rocket Lab or SpaceX and you get its launches (and for SpaceX the"
        " Starlink constellation), for Amazon the Amazon Leo constellation, for AST "
        "SpaceMobile, Iridium, Globalstar, Planet Labs or Spire their satellites.",
        (
            ("namespace", "path", True, "str", "string", False, None, None, 281),
            ("identifier", "path", True, "str", "string", False, None, None, 277),
            ("from_date", "query", True, "DateLike", "date", False, None, None, 40),
            ("to_date", "query", True, "DateLike", "date", False, None, None, 28),
            ("market", "query", False, "str", "string", False, None, None, 71),
            ("series", "query", False, "str", "string", False, None, None, 141),
            ("source", "query", False, "str", "string", False, None, None, 222),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "stock", ("namespace", "identifier"), "altdata"),
        "space_launches",
    ),
    (
        "enterprise_stock_altdata_telecom_subscribers_retrieve",
        "GET",
        "/api/v11/enterprise/stock/{namespace}/{identifier}/altdata/telecom_subscribers/",
        "enterprise",
        "Telecom subscribers and number portability.",
        "Subscribers per telecom operator and the number-portability counts that are a "
        "regulator's public churn number, from the Telecom Regulatory Authority of India "
        "and Spain's competition and markets regulator, the CNMC.\n"
        "\n"
        "India's monthly release carries broadband subscribers for Reliance Jio, Bharti "
        "Airtel and Vodafone Idea four to eight weeks before their quarterly subscriber "
        "and ARPU disclosures. The CNMC file states, per operator, how many mobile "
        "numbers were ported in and out each month since 2007: net ports are what a price"
        " war looks like before it reaches a quarterly report, for Telefonica, the "
        "MasOrange joint venture, Vodafone Spain and Digi.\n"
        "\n"
        "Whole-market line counts are published beside the operators, so a line count can"
        " be read as a share of its market in one call.",
        (
            ("namespace", "path", True, "str", "string", False, None, None, 281),
            ("identifier", "path", True, "str", "string", False, None, None, 277),
            ("from_date", "query", True, "DateLike", "date", False, None, None, 40),
            ("to_date", "query", True, "DateLike", "date", False, None, None, 28),
            ("market", "query", False, "str", "string", False, None, None, 70),
            ("series", "query", False, "str", "string", False, None, None, 94),
            ("source", "query", False, "str", "string", False, None, None, 230),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "stock", ("namespace", "identifier"), "altdata"),
        "telecom_subscribers",
    ),
    (
        "enterprise_stock_altdata_transit_ridership_retrieve",
        "GET",
        "/api/v11/enterprise/stock/{namespace}/{identifier}/altdata/transit_ridership/",
        "enterprise",
        "Public transport passenger journeys by operator.",
        "Passenger journeys carried each month by every public transport operator in Hong"
        " Kong, from the Transport Department's Monthly Traffic and Transport Digest: the"
        " franchised bus companies, the MTR lines, the Airport Express and Light Rail, "
        "the tram and the ferries.\n"
        "\n"
        "Two listed companies sit behind it. MTR Corporation runs the railway, the "
        "Airport Express, Light Rail and its feeder buses in the north-west New "
        "Territories; Transport International Holdings owns Kowloon Motor Bus and Long "
        "Win Bus outright. Both report half-yearly, and the department publishes their "
        "patronage every month.\n"
        "\n"
        "Request it for MTR Corporation and you get its journeys in total and for each "
        "line group separately, so airport traffic can be read apart from the domestic "
        "railway.",
        (
            ("namespace", "path", True, "str", "string", False, None, None, 281),
            ("identifier", "path", True, "str", "string", False, None, None, 277),
            ("from_date", "query", True, "DateLike", "date", False, None, None, 40),
            ("to_date", "query", True, "DateLike", "date", False, None, None, 28),
            ("market", "query", False, "str", "string", False, None, None, 73),
            ("series", "query", False, "str", "string", False, None, None, 143),
            ("source", "query", False, "str", "string", False, None, None, 201),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "stock", ("namespace", "identifier"), "altdata"),
        "transit_ridership",
    ),
    (
        "enterprise_stock_altdata_vehicle_registrations_retrieve",
        "GET",
        "/api/v11/enterprise/stock/{namespace}/{identifier}/altdata/vehicle_registrations/",
        "enterprise",
        "New vehicle registrations by manufacturer.",
        "New-car registrations by manufacturer, from the national authority that licenses"
        " the vehicle, across 30 markets. Every car sold has to be registered before it "
        "can be driven, the registry records who made it, and most registries publish "
        "that breakdown within weeks of the month closing. It is the closest thing to a "
        "unit-sales tape the automotive sector has - and none of it comes from the "
        "carmaker.\n"
        "\n"
        "That is where the lead comes from. Volkswagen's German registrations for July "
        "are a count of actual cars, published by the Kraftfahrt-Bundesamt in August, "
        "against a Q3 statement that lands in late October. When a marque turns in six "
        "European registers at once, the turn is in this data a quarter before it is in "
        "an earnings call.\n"
        "\n"
        "Request it for one listing and you get every market ORTEX counts that company in"
        " - Germany, the UK, Spain, Italy, Poland, Japan, India, Australia and more - "
        "with each row naming its own register, so a single call is enough to build the "
        "whole picture. Registrations map by exposure rather than by name: a marque's "
        "volumes attach to the listed parent that owns it, so Skoda and SEAT count "
        "towards Volkswagen Group where the series is reported at group level.",
        (
            ("namespace", "path", True, "str", "string", False, None, None, 281),
            ("identifier", "path", True, "str", "string", False, None, None, 277),
            ("from_date", "query", True, "DateLike", "date", False, None, None, 40),
            ("to_date", "query", True, "DateLike", "date", False, None, None, 28),
            ("market", "query", False, "str", "string", False, None, None, 59),
            ("series", "query", False, "str", "string", False, None, None, 99),
            ("source", "query", False, "str", "string", False, None, None, 164),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "stock", ("namespace", "identifier"), "altdata"),
        "vehicle_registrations",
    ),
    (
        "enterprise_stock_altdata_vehicle_safety_retrieve",
        "GET",
        "/api/v11/enterprise/stock/{namespace}/{identifier}/altdata/vehicle_safety/",
        "enterprise",
        "Vehicle safety complaints, recalls and investigations.",
        "Vehicle safety complaints, recall campaigns and defect investigations from the "
        "US National Highway Traffic Safety Administration, daily, by vehicle make and "
        "mapped to the listed group that owns the brand. Owners file complaints with the "
        "regulator directly, manufacturers must file every safety recall with it, and it "
        "publishes both the next morning.\n"
        "\n"
        "The sequence is the edge. A defect shows up first as owner complaints - above "
        "all complaints reporting a crash, a fire or an injury - then as an investigation"
        " the regulator opens, and often months later as a recall and a warranty charge "
        "in the company's results. Each step is public here the day it happens.\n"
        "\n"
        "Makes map to their group, so a request for General Motors returns Chevrolet, "
        "GMC, Cadillac and Buick together, each row naming its make.",
        (
            ("namespace", "path", True, "str", "string", False, None, None, 281),
            ("identifier", "path", True, "str", "string", False, None, None, 277),
            ("from_date", "query", True, "DateLike", "date", False, None, None, 40),
            ("to_date", "query", True, "DateLike", "date", False, None, None, 28),
            ("market", "query", False, "str", "string", False, None, None, 86),
            ("series", "query", False, "str", "string", False, None, None, 106),
            ("source", "query", False, "str", "string", False, None, None, 206),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "stock", ("namespace", "identifier"), "altdata"),
        "vehicle_safety",
    ),
    (
        "enterprise_stock_availability_retrieve",
        "GET",
        "/api/v11/enterprise/stock/{namespace}/{identifier}/short/availability/",
        "enterprise",
        "Availability history.",
        "Short-availability timeseries for a single instrument, served from the same "
        "daily dataset as the enterprise bulk endpoint - a timeseries row is identical to"
        " the bulk row for the same listing and date, so the two access patterns can be "
        "mixed freely.\n"
        "\n"
        "Built for enterprise consumers: the response is uncharged (no credits). "
        "Instrument identity is stated once in the envelope's instrument block; data rows"
        " carry only the date and the measures.",
        (
            ("namespace", "path", True, "str", "string", False, None, None, 281),
            ("identifier", "path", True, "str", "string", False, None, None, 277),
            ("from_date", "query", True, "DateLike", "date", False, None, None, 40),
            ("to_date", "query", True, "DateLike", "date", False, None, None, 28),
            ("split_adjusted", "query", False, "bool", "boolean", False, None, True, 284),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "stock", ("namespace", "identifier"), "short"),
        "availability",
    ),
    (
        "enterprise_stock_average_volume_retrieve",
        "GET",
        "/api/v11/enterprise/stock/{namespace}/{identifier}/volume/average/",
        "enterprise",
        "Average Volume.",
        "Average traded volume for a single stock over a date window: the volume the "
        "instrument traded on each date alongside its trailing average daily volume over "
        "two short windows.\n"
        "\n"
        "The windows count trading sessions, not calendar days. A 5-day average is the "
        "mean of the last five sessions the instrument actually traded, so a week "
        "containing a market holiday still averages five real sessions rather than four "
        "sessions and a gap. This is the convention volume vendors quote average daily "
        "volume on, and it is what makes the figure comparable across markets whose "
        "holiday calendars differ.",
        (
            ("namespace", "path", True, "str", "string", False, None, None, 281),
            ("identifier", "path", True, "str", "string", False, None, None, 277),
            ("from_date", "query", True, "DateLike", "date", False, None, None, 40),
            ("to_date", "query", True, "DateLike", "date", False, None, None, 28),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "stock", ("namespace", "identifier"), "volume"),
        "average",
    ),
    (
        "enterprise_stock_bond_holders_retrieve",
        "GET",
        "/api/v11/enterprise/stock/{namespace}/{identifier}/bonds/fund_holders/",
        "enterprise",
        "Bond fund holders.",
        "Who owns a company's bonds: the holdings of every US mutual fund and ETF, bond "
        "by bond, from the portfolios they file with the SEC on Form N-PORT. One row per "
        "bond and quarter, with the number of funds holding it, the par and value they "
        "hold, the share of the issue that is, how much of it the funds have lent out, "
        "and the ten largest holders.\n"
        "\n"
        "Funds file up to 60 days after each quarter and the SEC publishes the quarter "
        "after that, so this is a quarterly ownership picture: asOf is the latest fund "
        "report date in the row. Rows whose asOf falls in the requested window are "
        "returned.\n"
        "\n"
        "Covers bonds issued by the company and by subsidiaries GLEIF consolidates into "
        "it, such as finance vehicles. The response is uncharged (no credits).",
        (
            ("namespace", "path", True, "str", "string", False, None, None, 281),
            ("identifier", "path", True, "str", "string", False, None, None, 277),
            ("from_date", "query", True, "DateLike", "date", False, None, None, 40),
            ("to_date", "query", True, "DateLike", "date", False, None, None, 28),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "stock", ("namespace", "identifier"), "bonds"),
        "fund_holders",
    ),
    (
        "enterprise_stock_bond_lending_retrieve",
        "GET",
        "/api/v11/enterprise/stock/{namespace}/{identifier}/bonds/lending/",
        "enterprise",
        "Bond lending.",
        "Daily securities lending on a company's bonds, for the same instrument path as "
        "our equity short interest endpoints, so you can read what the credit market pays"
        " to borrow a company's debt beside what it pays to borrow its shares.\n"
        "\n"
        "A balance on loan is not the same as a short position: much bond borrowing "
        "finances dealer inventory. Read the fee beside the balance; specialBonds counts "
        "the bonds whose fee is in the top 5% of that day's bonds while at least half of "
        "the lendable supply is out.\n"
        "\n"
        "Covers bonds issued by the company and by subsidiaries GLEIF consolidates into "
        "it, such as finance vehicles. The response is uncharged (no credits).",
        (
            ("namespace", "path", True, "str", "string", False, None, None, 281),
            ("identifier", "path", True, "str", "string", False, None, None, 277),
            ("from_date", "query", True, "DateLike", "date", False, None, None, 40),
            ("to_date", "query", True, "DateLike", "date", False, None, None, 28),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "stock", ("namespace", "identifier"), "bonds"),
        "lending",
    ),
    (
        "enterprise_stock_bonds_short_interest_retrieve",
        "GET",
        "/api/v11/enterprise/stock/{namespace}/{identifier}/bonds/short_interest/",
        "enterprise",
        "Bond short interest.",
        "Daily estimated short interest on a company's bonds, one row per bond per date, "
        "for the same instrument path as our equity endpoints, so you can read the credit"
        " market beside the shares.\n"
        "\n"
        "Bond short interest at ORTEX is an estimate: the face value of a bond on loan as"
        " a share of the amount issued, from the daily securities lending data ORTEX "
        "receives. It is not modeled like our equity short interest estimate. No "
        "regulator publishes bond short interest to calibrate a model against: FINRA "
        "short interest covers equities only, and TRACE reports trades, not positions. "
        "Bond borrowing also finances dealer inventory, so the estimate overstates "
        "outright short positions. Read isSpecial beside it.\n"
        "\n"
        "Covers bonds issued by the company and by subsidiaries rolled up to it "
        "(parentOrtexCid), such as finance vehicles, including bonds that have since "
        "matured or been called. History starts on 2012-01-03. One request covers at most"
        " a year (from_date to to_date at most 366 days apart); for longer history, "
        "request consecutive windows.\n"
        "\n"
        "This is a bond dataset, separate from the equity short interest endpoints: the "
        "figures here are never part of an equity short interest estimate, and the equity"
        " estimates are never derived from them.",
        (
            ("namespace", "path", True, "str", "string", False, None, None, 281),
            ("identifier", "path", True, "str", "string", False, None, None, 277),
            ("from_date", "query", True, "DateLike", "date", False, None, None, 40),
            ("to_date", "query", True, "DateLike", "date", False, None, None, 28),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "stock", ("namespace", "identifier"), "bonds"),
        "short_interest",
    ),
    (
        "enterprise_stock_buybacks_retrieve",
        "GET",
        "/api/v11/enterprise/stock/{namespace}/{identifier}/buybacks/executions/",
        "enterprise",
        "Buybacks.",
        "API to retrieve executed share buybacks for a given ticker on a given exchange.\n"
        "\n"
        "This API returns what a company actually spent repurchasing its own stock, per "
        "fiscal quarter, together with the number of shares repurchased and how much "
        "repurchase authorization remains. Figures are read from the company's own "
        "filings.\n"
        "\n"
        "This is executed activity, not an announcement. A buyback authorization is a "
        "statement of intent, and a large share of announced programmes are never fully "
        "executed, so a company with a large announced programme may appear here with "
        "little or no spend. Announced programmes are served by the Corporate Actions "
        "events endpoint.",
        (
            ("namespace", "path", True, "str", "string", False, None, None, 281),
            ("identifier", "path", True, "str", "string", False, None, None, 277),
            ("from_date", "query", True, "DateLike", "date", False, None, None, 40),
            ("to_date", "query", True, "DateLike", "date", False, None, None, 28),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "stock", ("namespace", "identifier"), "buybacks"),
        "executions",
    ),
    (
        "enterprise_stock_closing_prices_retrieve",
        "GET",
        "/api/v11/enterprise/stock/{namespace}/{identifier}/reference/closing_prices/",
        "enterprise",
        "Closing Prices.",
        "Daily open, high, low and close prices with traded volume for a listed equity - "
        "the foundation for backtests, technical indicators and your own return "
        "calculations. One row is returned per trading day in your requested window.\n"
        "\n"
        "The ticker in the path names the listing that held it on from_date, so a reused "
        "or renamed ticker returns the instrument that traded under it in your window. "
        "The envelope's instrument block says which listing that is.\n"
        "\n"
        "Prices and volume are restated into today's terms by default, so a price from "
        "before a split is directly comparable with a current one. Pass "
        "split_adjusted=false to receive them as they actually traded on the day.\n"
        "\n"
        "Volume is the requested listing's own by default. Pass "
        "volume_from_all_exchanges=true for the total traded across every listing of the "
        "same security; prices always come from the requested listing.",
        (
            ("namespace", "path", True, "str", "string", False, None, None, 281),
            ("identifier", "path", True, "str", "string", False, None, None, 277),
            ("from_date", "query", True, "DateLike", "date", False, None, None, 40),
            ("to_date", "query", True, "DateLike", "date", False, None, None, 28),
            ("split_adjusted", "query", False, "bool", "boolean", False, None, True, 284),
            ("volume_from_all_exchanges", "query", False, "bool", "boolean", False, None, False, 285),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "stock", ("namespace", "identifier"), "reference"),
        "closing_prices",
    ),
    (
        "enterprise_stock_corporate_actions_retrieve",
        "GET",
        "/api/v11/enterprise/stock/{namespace}/{identifier}/corporate_actions/events/",
        "enterprise",
        "Corporate Actions.",
        "API to retrieve a typed corporate-actions event timeline for a given ticker on a"
        " given exchange.\n"
        "\n"
        "This API merges every corporate-action family ORTEX tracks into one feed, sorted"
        " by event date (most recent first): stock splits (with lifecycle dates and "
        "ratio), dividends (including specials), M&A deals, spin-offs, buyback programs, "
        "index constituent changes, and lock-up expiries. Announced future events are "
        "included, so upcoming ex-dates appear alongside the historical record.",
        (
            ("namespace", "path", True, "str", "string", False, None, None, 281),
            ("identifier", "path", True, "str", "string", False, None, None, 277),
            ("from_date", "query", True, "DateLike", "date", False, None, None, 40),
            ("to_date", "query", True, "DateLike", "date", False, None, None, 28),
            ("types", "query", False, "str", "string", False, None, None, 7),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "stock", ("namespace", "identifier"), "corporate_actions"),
        "events",
    ),
    (
        "enterprise_stock_ctb_retrieve",
        "GET",
        "/api/v11/enterprise/stock/{namespace}/{identifier}/short/ctb/",
        "enterprise",
        "CTB history.",
        "Cost-to-borrow timeseries for a single instrument, served from the same daily "
        "dataset as the enterprise bulk endpoint - a timeseries row is identical to the "
        "bulk row for the same listing and date, so the two access patterns can be mixed "
        "freely. Every row carries both the all-loans and new-loans rates.\n"
        "\n"
        "Built for enterprise consumers: the response is uncharged (no credits). "
        "Instrument identity is stated once in the envelope's instrument block; data rows"
        " carry only the date and the measures.\n"
        "\n"
        "Either rate (``costToBorrowAll``, ``costToBorrowNew``) can be ``null`` on a date"
        " the other is available for.",
        (
            ("namespace", "path", True, "str", "string", False, None, None, 281),
            ("identifier", "path", True, "str", "string", False, None, None, 277),
            ("from_date", "query", True, "DateLike", "date", False, None, None, 40),
            ("to_date", "query", True, "DateLike", "date", False, None, None, 28),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "stock", ("namespace", "identifier"), "short"),
        "ctb",
    ),
    (
        "enterprise_stock_dividends_forecast_history_retrieve",
        "GET",
        "/api/v11/enterprise/stock/{namespace}/{identifier}/dividends/forecast_history/",
        "enterprise",
        "Dividend forecast history.",
        "Past ORTEX dividend forecasts for one listing, each beside what the company then"
        " declared. Every row is one event: the forecast as we made it at the chosen "
        "horizon, the declaration that resolved it, and whether the forecast was right. "
        "The rows equal the retail forecast history endpoint's for the same listing.",
        (
            ("namespace", "path", True, "str", "string", False, None, None, 281),
            ("identifier", "path", True, "str", "string", False, None, None, 277),
            ("from_date", "query", True, "DateLike", "date", False, None, None, 40),
            ("to_date", "query", True, "DateLike", "date", False, None, None, 28),
            (
                "horizon",
                "query",
                False,
                "Literal['d1', 'd30', 'd7', 'd90', 'first']",
                "string",
                False,
                (
                    "d1",
                    "d30",
                    "d7",
                    "d90",
                    "first",
                ),
                "d30",
                268,
            ),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "stock", ("namespace", "identifier"), "dividends"),
        "forecast_history",
    ),
    (
        "enterprise_stock_dividends_forecast_retrieve",
        "GET",
        "/api/v11/enterprise/stock/{namespace}/{identifier}/dividends/forecast/",
        "enterprise",
        "Dividend forecast.",
        "An ORTEX dividend forecast is our expectation for one future dividend of one "
        "listing: when it will be declared, its ex-date, record date and pay date, and "
        "how much it will be. ORTEX forecasts every dividend-paying listing it covers and"
        " updates the forecasts every day from the listing's own payment history, its "
        "reported results and the market it trades in. Once the company declares the "
        "dividend, the row shows the declared amount, and the forecast it replaced in "
        "forecastBeforeDeclaration.\n"
        "\n"
        "This endpoint returns the listing's next events, nearest first: four by default,"
        " up to 24 with num_events. Declared events stay in the list until their ex-date "
        "has passed. The rows equal the retail forecast endpoint's for the same listing.",
        (
            ("namespace", "path", True, "str", "string", False, None, None, 281),
            ("identifier", "path", True, "str", "string", False, None, None, 277),
            ("num_events", "query", False, "int", "integer", False, None, 4, 17),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "stock", ("namespace", "identifier"), "dividends"),
        "forecast",
    ),
    (
        "enterprise_stock_dividends_retrieve",
        "GET",
        "/api/v11/enterprise/stock/{namespace}/{identifier}/dividends/history/",
        "enterprise",
        "Dividends.",
        "API to retrieve dividend events for a given ticker on a given exchange.\n"
        "\n"
        "This API returns the full dividend history for the instrument - ex-date, pay "
        "date, record date, announcement date, the dividend amount (with net and gross "
        "amounts where reported), the payment currency, the payment frequency, and the "
        "dividend type. Announced future dividends are included, so upcoming ex-dates and"
        " pay dates appear alongside the historical record.",
        (
            ("namespace", "path", True, "str", "string", False, None, None, 281),
            ("identifier", "path", True, "str", "string", False, None, None, 277),
            ("from_date", "query", True, "DateLike", "date", False, None, None, 40),
            ("to_date", "query", True, "DateLike", "date", False, None, None, 28),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "stock", ("namespace", "identifier"), "dividends"),
        "history",
    ),
    (
        "enterprise_stock_dtc_retrieve",
        "GET",
        "/api/v11/enterprise/stock/{namespace}/{identifier}/short/dtc/",
        "enterprise",
        "Days to Cover.",
        "Days-to-cover timeseries for a single instrument. Days to Cover (DTC) estimates "
        "how many trading days it would take, based on average daily volume, for all "
        "short positions to be covered (i.e., bought back).\n"
        "\n"
        "Built for enterprise consumers: the response is uncharged (no credits). "
        "Instrument identity is stated once in the envelope's instrument block; data rows"
        " carry only the date and the measure.",
        (
            ("namespace", "path", True, "str", "string", False, None, None, 281),
            ("identifier", "path", True, "str", "string", False, None, None, 277),
            ("from_date", "query", True, "DateLike", "date", False, None, None, 40),
            ("to_date", "query", True, "DateLike", "date", False, None, None, 28),
            (
                "period",
                "query",
                False,
                "Literal['1m', '1w', '2w', '3m']",
                "string",
                False,
                (
                    "1m",
                    "1w",
                    "2w",
                    "3m",
                ),
                "3m",
                56,
            ),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "stock", ("namespace", "identifier"), "short"),
        "dtc",
    ),
    (
        "enterprise_stock_earnings_retrieve",
        "GET",
        "/api/v11/enterprise/stock/{namespace}/{identifier}/events/earnings/",
        "enterprise",
        "Company Earnings.",
        "Earnings announcements for the company behind one instrument - past results and "
        "scheduled upcoming dates - with the announcement time where the company has "
        "published one.",
        (
            ("namespace", "path", True, "str", "string", False, None, None, 281),
            ("identifier", "path", True, "str", "string", False, None, None, 277),
            ("from_date", "query", True, "DateLike", "date", False, None, None, 40),
            ("to_date", "query", True, "DateLike", "date", False, None, None, 28),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "stock", ("namespace", "identifier"), "events"),
        "earnings",
    ),
    (
        "enterprise_stock_esma_positions_retrieve",
        "GET",
        "/api/v11/enterprise/stock/{namespace}/{identifier}/short/esma_positions/",
        "enterprise",
        "ESMA positions history.",
        "Disclosed short positions for a single instrument, for enterprise keys: the same"
        " rows as the retail endpoint, uncharged.\n"
        "\n"
        "Under the European short-selling regime, a holder whose net short position in a "
        "company reaches 0.5% of its issued share capital must disclose it publicly, and "
        "disclose again at every 0.1% step until it falls back below 0.5%. These are "
        "those public disclosures, one row per holder per position - disclosed figures, "
        "not a model, and not the ORTEX short-interest estimate.\n"
        "\n"
        "Positions below the 0.5% threshold are never disclosed, so the sum of these "
        "positions is a floor on the short interest in a stock, not the total.\n"
        "\n"
        "Since 13 July 2026 the UK regulator publishes a single aggregated net short "
        "position per issuer instead of per-holder positions; UK listings therefore show "
        'one "All Holders (Aggregate)" position.',
        (
            ("namespace", "path", True, "str", "string", False, None, None, 281),
            ("identifier", "path", True, "str", "string", False, None, None, 277),
            ("from_date", "query", True, "DateLike", "date", False, None, None, 40),
            ("to_date", "query", True, "DateLike", "date", False, None, None, 28),
            ("split_adjusted", "query", False, "bool", "boolean", False, None, True, 284),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "stock", ("namespace", "identifier"), "short"),
        "esma_positions",
    ),
    (
        "enterprise_stock_estimates_analyst_actions_retrieve",
        "GET",
        "/api/v11/enterprise/stock/{namespace}/{identifier}/estimates/analyst_actions/",
        "enterprise",
        "Analyst Actions.",
        "Individual analyst actions published by contributing brokers on one stock: "
        "upgrades, downgrades, initiations of coverage, reiterations and price-target "
        "changes, from the ORTEX analyst archive (US listings, history from February "
        "2012).",
        (
            ("namespace", "path", True, "str", "string", False, None, None, 281),
            ("identifier", "path", True, "str", "string", False, None, None, 277),
            ("from_date", "query", True, "DateLike", "date", False, None, None, 40),
            ("to_date", "query", True, "DateLike", "date", False, None, None, 28),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "stock", ("namespace", "identifier"), "estimates"),
        "analyst_actions",
    ),
    (
        "enterprise_stock_estimates_analyst_consensus_retrieve",
        "GET",
        "/api/v11/enterprise/stock/{namespace}/{identifier}/estimates/analyst_consensus/",
        "enterprise",
        "Analyst Consensus.",
        "Consensus analyst recommendations and price target for a single stock over a "
        "date window: for each weekday, how many contributing brokers' analysts rate the "
        "stock buy, outperform, hold, underperform or sell (or hold no opinion), the mean"
        " recommendation score, and the consensus 12-month price target with its spread. "
        "Each row is the value as of the end of its date: a revision made during the day "
        "counts toward that day's row.\n"
        "\n"
        "Weekends carry no rows. A weekday on which nothing was revised repeats the "
        "previous one's consensus, so the series is dense and a change can be read off by"
        " comparing consecutive dates.",
        (
            ("namespace", "path", True, "str", "string", False, None, None, 281),
            ("identifier", "path", True, "str", "string", False, None, None, 277),
            ("from_date", "query", True, "DateLike", "date", False, None, None, 40),
            ("to_date", "query", True, "DateLike", "date", False, None, None, 28),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "stock", ("namespace", "identifier"), "estimates"),
        "analyst_consensus",
    ),
    (
        "enterprise_stock_estimates_consensus_retrieve",
        "GET",
        "/api/v11/enterprise/stock/{namespace}/{identifier}/estimates/consensus/",
        "enterprise",
        "Consensus Estimates.",
        "Analyst consensus estimates for a single stock over a date window: for each "
        "weekday, the consensus EPS, revenue and EBITDA for each open forecast period as "
        "it stood that day. Weekends carry no rows (consensus is observed on weekdays); a"
        " weekday on which no estimate was revised repeats the previous one's consensus, "
        "so the series is dense and a change can be read off by comparing consecutive "
        "dates.\n"
        "\n"
        "A response holds several rows per date, one per open forecast period - up to "
        "four fiscal years, eight fiscal quarters and four calendar years ahead, and any "
        "period that has ended but is not yet reported. Every row states its period on "
        "both the fiscal and the calendar basis, because the two disagree for most "
        "companies: the quarter ending 31 December 2026 is Apple's fiscal FY27 Q1 and "
        "Microsoft's fiscal FY27 Q2. Use the calendar columns to compare across companies"
        " and the fiscal ones to line up against a company's own reporting; the period "
        "end date is the unambiguous key either way.",
        (
            ("namespace", "path", True, "str", "string", False, None, None, 281),
            ("identifier", "path", True, "str", "string", False, None, None, 277),
            ("from_date", "query", True, "DateLike", "date", False, None, None, 40),
            ("to_date", "query", True, "DateLike", "date", False, None, None, 28),
            (
                "period_type",
                "query",
                False,
                "Literal['annual', 'calendar_year', 'quarterly']",
                "string",
                False,
                (
                    "annual",
                    "calendar_year",
                    "quarterly",
                ),
                None,
                290,
            ),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "stock", ("namespace", "identifier"), "estimates"),
        "consensus",
    ),
    (
        "enterprise_stock_estimates_reported_results_retrieve",
        "GET",
        "/api/v11/enterprise/stock/{namespace}/{identifier}/estimates/reported_results/",
        "enterprise",
        "Reported Results.",
        "Reported results for a single stock: one row for each fiscal period the company "
        "reported inside the date window, with its reported EPS, revenue and EBITDA and "
        "the time the results were published.\n"
        "\n"
        "The figures are on the same basis as the Consensus Estimates endpoint (EPS "
        "normalized, not GAAP, and adjusted for later share splits), so a reported figure"
        " and the consensus for its period can be compared directly to measure an "
        "earnings surprise.",
        (
            ("namespace", "path", True, "str", "string", False, None, None, 281),
            ("identifier", "path", True, "str", "string", False, None, None, 277),
            ("from_date", "query", True, "DateLike", "date", False, None, None, 40),
            ("to_date", "query", True, "DateLike", "date", False, None, None, 28),
            (
                "period_type",
                "query",
                False,
                "Literal['annual', 'calendar_year', 'quarterly']",
                "string",
                False,
                (
                    "annual",
                    "calendar_year",
                    "quarterly",
                ),
                None,
                290,
            ),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "stock", ("namespace", "identifier"), "estimates"),
        "reported_results",
    ),
    (
        "enterprise_stock_etf_implied_demand_retrieve",
        "GET",
        "/api/v11/enterprise/stock/{namespace}/{identifier}/etf/implied_demand/",
        "enterprise",
        "ETF implied demand.",
        "Flow-implied passive demand: the buying or selling of a stock that ETF creations"
        " and redemptions implied on each date. When an ETF creates units it buys its "
        "basket and when it redeems it sells it, so each fund's daily flow (NAV times the"
        " change in units, in USD) times the stock's weight in that fund, summed over "
        "every ETF holding the stock, is the passive demand for it that day, in USD, in "
        "shares, and as a share of average daily volume and of shares outstanding.\n"
        "\n"
        "One row per date with ETF flows into or out of the stock, over a date window. "
        "Uncharged.",
        (
            ("namespace", "path", True, "str", "string", False, None, None, 281),
            ("identifier", "path", True, "str", "string", False, None, None, 277),
            ("from_date", "query", True, "DateLike", "date", False, None, None, 40),
            ("to_date", "query", True, "DateLike", "date", False, None, None, 28),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "stock", ("namespace", "identifier"), "etf"),
        "implied_demand",
    ),
    (
        "enterprise_stock_free_float_retrieve",
        "GET",
        "/api/v11/enterprise/stock/{namespace}/{identifier}/reference/free_float/",
        "enterprise",
        "Free Float.",
        "Track how a company's share capital has changed over time. This endpoint returns"
        " the total shares outstanding alongside the portion of them that actually trades"
        " freely, so you can size a position against the shares genuinely available "
        "rather than against the whole issued capital.\n"
        "\n"
        "One row is returned per change. Each row states the values that took effect on "
        "its date and held until the next row, so a quiet period produces no rows rather "
        "than repeated identical ones. The first row is dated at the start of your "
        "requested window and carries the values that were already in effect when it "
        "opened.\n"
        "\n"
        "Share counts are restated into today's capital structure by default, so a figure"
        " from before a split is directly comparable with a current one. Pass "
        "split_adjusted=false to receive the counts as they stood on the day, which is "
        "what you need to reconcile against a historical filing. The free float "
        "percentage is a ratio of two share counts, so a split moves both sides equally "
        "and it is unaffected either way.\n"
        "\n"
        "Much of the older history comes from quarterly reports: each figure is dated at "
        "the end of the quarter it describes, but it was only published weeks later. That"
        " is the right date for reading the history, and the wrong one for a backtest, "
        "which would see each figure before the market could. Pass point_in_time=true to "
        "date every figure from when it could first have been known: the first report the"
        " company filed for a period covering that date, or 180 days after that date "
        "where no such report is on record. A figure that was overtaken by a newer one "
        "before it became known is left out, so the series never steps back to older "
        "information. Figures captured on the day they were published keep their date. "
        "Add min_lag_days to require a longer minimum delay on the late-published "
        "figures.",
        (
            ("namespace", "path", True, "str", "string", False, None, None, 281),
            ("identifier", "path", True, "str", "string", False, None, None, 277),
            ("from_date", "query", True, "DateLike", "date", False, None, None, 40),
            ("to_date", "query", True, "DateLike", "date", False, None, None, 28),
            ("split_adjusted", "query", False, "bool", "boolean", False, None, True, 284),
            ("point_in_time", "query", False, "bool", "boolean", False, None, False, 256),
            ("min_lag_days", "query", False, "int", "integer", False, None, 0, 292),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "stock", ("namespace", "identifier"), "reference"),
        "free_float",
    ),
    (
        "enterprise_stock_ftd_retrieve",
        "GET",
        "/api/v11/enterprise/stock/{namespace}/{identifier}/short/ftd/",
        "enterprise",
        "Fails to Deliver.",
        "Fails to deliver (FTDs) are shares sold that the seller did not deliver to the "
        "buyer by the settlement date. The SEC publishes them for US-listed securities "
        "twice a month, roughly two weeks after each half-month closes, back to 2004. "
        "Persistent or rising fails can point to settlement stress, hard-to-borrow stock "
        "or aggressive short selling.\n"
        "\n"
        "Inside the period the SEC files cover, a trading day with no reported fails is "
        "returned as zero, because the files list every security with reportable fails. "
        "Outside that period nothing is returned. Before 16 September 2008 the SEC "
        "reported only fails of 10,000 shares or more, so a zero before then means below "
        "that threshold.\n"
        "\n"
        "Each row carries the date its file is taken to have been published, so you can "
        "avoid look-ahead in a backtest: settlement dates from the 1st to the 15th are "
        "published on the last day of that month, and settlement dates from the 16th "
        "onwards on the 15th of the following month.\n"
        "\n"
        "Fails and price are restated into today's share terms by default, so a count "
        "from before a split is comparable with a current one. Pass split_adjusted=false "
        "to receive them as reported. The USD value and the percentage of free float do "
        "not change either way.\n"
        "\n"
        "US listings only: the SEC files cover US-listed securities, so a request for any"
        " other listing or region is rejected with a message saying so.",
        (
            ("namespace", "path", True, "str", "string", False, None, None, 281),
            ("identifier", "path", True, "str", "string", False, None, None, 277),
            ("from_date", "query", True, "DateLike", "date", False, None, None, 40),
            ("to_date", "query", True, "DateLike", "date", False, None, None, 28),
            ("split_adjusted", "query", False, "bool", "boolean", False, None, True, 284),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "stock", ("namespace", "identifier"), "short"),
        "ftd",
    ),
    (
        "enterprise_stock_fundamentals_balance_retrieve",
        "GET",
        "/api/v11/enterprise/stock/{namespace}/{identifier}/fundamentals/balance/",
        "enterprise",
        "Balance Statement.",
        "The balance sheet for one reporting period: assets, liabilities and equity.",
        (
            ("namespace", "path", True, "str", "string", False, None, None, 281),
            ("identifier", "path", True, "str", "string", False, None, None, 277),
            ("period", "query", True, "str", "string", False, None, None, 274),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "stock", ("namespace", "identifier"), "fundamentals"),
        "balance",
    ),
    (
        "enterprise_stock_fundamentals_cash_retrieve",
        "GET",
        "/api/v11/enterprise/stock/{namespace}/{identifier}/fundamentals/cash/",
        "enterprise",
        "Cash Flow Statement.",
        "The cash flow statement for one reporting period: operating, investing and financing activity.",
        (
            ("namespace", "path", True, "str", "string", False, None, None, 281),
            ("identifier", "path", True, "str", "string", False, None, None, 277),
            ("period", "query", True, "str", "string", False, None, None, 274),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "stock", ("namespace", "identifier"), "fundamentals"),
        "cash",
    ),
    (
        "enterprise_stock_fundamentals_income_retrieve",
        "GET",
        "/api/v11/enterprise/stock/{namespace}/{identifier}/fundamentals/income/",
        "enterprise",
        "Income Statement.",
        "The income statement for one reporting period: revenue down to earnings per share.",
        (
            ("namespace", "path", True, "str", "string", False, None, None, 281),
            ("identifier", "path", True, "str", "string", False, None, None, 277),
            ("period", "query", True, "str", "string", False, None, None, 274),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "stock", ("namespace", "identifier"), "fundamentals"),
        "income",
    ),
    (
        "enterprise_stock_fundamentals_ratios_retrieve",
        "GET",
        "/api/v11/enterprise/stock/{namespace}/{identifier}/fundamentals/ratios/",
        "enterprise",
        "Financial Ratios.",
        "Margin, return, efficiency and leverage ratios derived from a company's financials for one reporting period.",
        (
            ("namespace", "path", True, "str", "string", False, None, None, 281),
            ("identifier", "path", True, "str", "string", False, None, None, 277),
            ("period", "query", True, "str", "string", False, None, None, 274),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "stock", ("namespace", "identifier"), "fundamentals"),
        "ratios",
    ),
    (
        "enterprise_stock_fundamentals_summary_retrieve",
        "GET",
        "/api/v11/enterprise/stock/{namespace}/{identifier}/fundamentals/summary/",
        "enterprise",
        "Summary.",
        "A one-page snapshot of a company's core financials for one reporting period: "
        "growth, margins, valuation multiples, leverage and cash flow.",
        (
            ("namespace", "path", True, "str", "string", False, None, None, 281),
            ("identifier", "path", True, "str", "string", False, None, None, 277),
            ("period", "query", True, "str", "string", False, None, None, 274),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "stock", ("namespace", "identifier"), "fundamentals"),
        "summary",
    ),
    (
        "enterprise_stock_fundamentals_valuation_retrieve",
        "GET",
        "/api/v11/enterprise/stock/{namespace}/{identifier}/fundamentals/valuation/",
        "enterprise",
        "Valuation Metrics.",
        "Valuation multiples for one reporting period, comparing market value to financial performance.",
        (
            ("namespace", "path", True, "str", "string", False, None, None, 281),
            ("identifier", "path", True, "str", "string", False, None, None, 277),
            ("period", "query", True, "str", "string", False, None, None, 274),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "stock", ("namespace", "identifier"), "fundamentals"),
        "valuation",
    ),
    (
        "enterprise_stock_government_trades_retrieve",
        "GET",
        "/api/v11/enterprise/stock/{namespace}/{identifier}/events/government_trades/",
        "enterprise",
        "US Government Trades.",
        "Public securities transactions in one stock disclosed by members of the US "
        "government - congressional STOCK Act filings, executive-branch OGE Form 278-T "
        "reports and federal judges' periodic transaction reports.",
        (
            ("namespace", "path", True, "str", "string", False, None, None, 281),
            ("identifier", "path", True, "str", "string", False, None, None, 277),
            ("from_date", "query", True, "DateLike", "date", False, None, None, 40),
            ("to_date", "query", True, "DateLike", "date", False, None, None, 28),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "stock", ("namespace", "identifier"), "events"),
        "government_trades",
    ),
    (
        "enterprise_stock_historic_volatility_retrieve",
        "GET",
        "/api/v11/enterprise/stock/{namespace}/{identifier}/volatility/historic/",
        "enterprise",
        "Historic Volatility.",
        "Track how much a stock has actually been moving, day by day. Historic volatility"
        " - also called realized volatility - is the annualized standard deviation of "
        "daily logarithmic returns over a trailing window of trading days, quoted in "
        "percent.\n"
        "\n"
        "Six windows are returned on every row, from 5 trading days out to 90. The short "
        "windows react within days of a move and are the ones to compare against short-"
        "dated implied volatility; the long windows say whether that reading is unusual "
        "for the stock. Because a 5-day window holds only five returns it is expected to "
        "be spiky - that responsiveness is the point of it, not noise in the data.",
        (
            ("namespace", "path", True, "str", "string", False, None, None, 281),
            ("identifier", "path", True, "str", "string", False, None, None, 277),
            ("from_date", "query", True, "DateLike", "date", False, None, None, 40),
            ("to_date", "query", True, "DateLike", "date", False, None, None, 28),
            ("adjust_for_split", "query", False, "bool", "boolean", False, None, True, 283),
            ("adjust_for_dividend", "query", False, "bool", "boolean", False, None, False, 282),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "stock", ("namespace", "identifier"), "volatility"),
        "historic",
    ),
    (
        "enterprise_stock_implied_volatility_retrieve",
        "GET",
        "/api/v11/enterprise/stock/{namespace}/{identifier}/volatility/implied/",
        "enterprise",
        "Implied Volatility.",
        "Track what the options market expects a stock to do. Implied volatility is the "
        "volatility that, put into an option pricing model, reproduces the market price "
        "of the stock's listed options. It is annualized and quoted in percent, so it "
        "compares directly with historic (realized) volatility.\n"
        "\n"
        "Every row carries at-the-money implied volatility at three constant maturities "
        "(30, 60 and 90 calendar days) and four readings of the 30-day smile: the "
        "25-delta put and call volatilities, their difference (the 25-delta skew), and "
        "the volatility at strikes of 90% and 110% of the stock price.",
        (
            ("namespace", "path", True, "str", "string", False, None, None, 281),
            ("identifier", "path", True, "str", "string", False, None, None, 277),
            ("from_date", "query", True, "DateLike", "date", False, None, None, 40),
            ("to_date", "query", True, "DateLike", "date", False, None, None, 28),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "stock", ("namespace", "identifier"), "volatility"),
        "implied",
    ),
    (
        "enterprise_stock_insider_transactions_retrieve",
        "GET",
        "/api/v11/enterprise/stock/{namespace}/{identifier}/insiders/transactions/",
        "enterprise",
        "Insider transactions.",
        "The US insider transactions of one issuer over a filed-date window, from SEC "
        "Form 3, 4 and 5 filings - the same transaction lines as the insider transactions"
        " feed.\n"
        "\n"
        "A Form 4 is filed at the issuer level, so any listing of the company returns the"
        " same transactions. The response's instrument block identifies the listing you "
        "asked for, once; the rows carry no issuer identity columns of their own.",
        (
            ("namespace", "path", True, "str", "string", False, None, None, 281),
            ("identifier", "path", True, "str", "string", False, None, None, 277),
            ("from_date", "query", True, "DateLike", "date", False, None, None, 40),
            ("to_date", "query", True, "DateLike", "date", False, None, None, 28),
            ("transaction_code", "query", False, "str", "string", False, None, None, 254),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "stock", ("namespace", "identifier"), "insiders"),
        "transactions",
    ),
    (
        "enterprise_stock_insiders_form144_retrieve",
        "GET",
        "/api/v11/enterprise/stock/{namespace}/{identifier}/insiders/form144/",
        "enterprise",
        "Form 144 proposed sales.",
        "SEC Form 144 notices of proposed sales on one issuer over a filed-date window, "
        "newest filing first.\n"
        "\n"
        "A Form 144 names the issuer, so every listing of the company returns the same "
        "notices. The response's instrument block identifies the listing you asked for, "
        "once; the rows carry no issuer columns of their own.",
        (
            ("namespace", "path", True, "str", "string", False, None, None, 281),
            ("identifier", "path", True, "str", "string", False, None, None, 277),
            ("from_date", "query", True, "DateLike", "date", False, None, None, 40),
            ("to_date", "query", True, "DateLike", "date", False, None, None, 28),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "stock", ("namespace", "identifier"), "insiders"),
        "form144",
    ),
    (
        "enterprise_stock_insiders_global_transactions_retrieve",
        "GET",
        "/api/v11/enterprise/stock/{namespace}/{identifier}/insiders/global_transactions/",
        "enterprise",
        "Global insider transactions.",
        "Insider transactions from official registers outside the US and Canada on the "
        "company behind one listing, over a date window - the same rows as the global "
        "insider transactions feed.\n"
        "\n"
        "Every listing of the company answers with the same rows. The response's "
        "instrument block identifies the listing you asked for, once; the rows keep the "
        "register's own ISIN and LEI (the ISIN of the instrument traded, which may be an "
        "option or a bond) but no issuer identity columns.\n"
        "\n"
        "The rows are matched on the company, not the listing, so a region-restricted key"
        " allowed one listing (a US listing of a foreign issuer, say) receives the "
        "company's rows from its home register.",
        (
            ("namespace", "path", True, "str", "string", False, None, None, 281),
            ("identifier", "path", True, "str", "string", False, None, None, 277),
            ("from_date", "query", True, "DateLike", "date", False, None, None, 40),
            ("to_date", "query", True, "DateLike", "date", False, None, None, 28),
            ("transaction_type", "query", False, "str", "string", False, None, None, 49),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "stock", ("namespace", "identifier"), "insiders"),
        "global_transactions",
    ),
    (
        "enterprise_stock_insiders_holdings_retrieve",
        "GET",
        "/api/v11/enterprise/stock/{namespace}/{identifier}/insiders/holdings/",
        "enterprise",
        "Insider holdings.",
        "Insiders' stated positions in the company behind one listing, from official "
        "registers outside the US and Canada: the latest statement per insider by default"
        " - the same rows as the holdings feed. Every listing of the company answers with"
        " the same rows.\n"
        "\n"
        "The response's instrument block identifies the listing you asked for, once; the "
        "rows keep the register's own ISIN but no issuer identity columns.\n"
        "\n"
        "The rows are matched on the company, not the listing, so a region-restricted key"
        " allowed one listing (a US listing of a foreign issuer, say) receives the "
        "company's rows from its home register.",
        (
            ("namespace", "path", True, "str", "string", False, None, None, 281),
            ("identifier", "path", True, "str", "string", False, None, None, 277),
            ("date", "query", False, "DateLike", "date", False, None, None, 252),
            ("history", "query", False, "bool", "boolean", False, None, None, 293),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "stock", ("namespace", "identifier"), "insiders"),
        "holdings",
    ),
    (
        "enterprise_stock_institutional_holders_retrieve",
        "GET",
        "/api/v11/enterprise/stock/{namespace}/{identifier}/institutional/holders/",
        "enterprise",
        "Institutional holders.",
        "The investment managers holding a stock at one quarter end, from their SEC Form "
        "13F reports, with each manager's change from the previous quarter end. "
        "Uncharged.\n"
        "\n"
        "The response's instrument block identifies the listing you asked for, once; the "
        "rows describe the managers.",
        (
            ("namespace", "path", True, "str", "string", False, None, None, 281),
            ("identifier", "path", True, "str", "string", False, None, None, 277),
            ("report_period", "query", False, "DateLike", "date", False, None, None, 259),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "stock", ("namespace", "identifier"), "institutional"),
        "holders",
    ),
    (
        "enterprise_stock_isin_history_retrieve",
        "GET",
        "/api/v11/enterprise/stock/{namespace}/{identifier}/reference/isin_history/",
        "enterprise",
        "ISIN History.",
        "See every ISIN a security has carried and the dates each one applied. An ISIN "
        "changes on a reverse split, a redomiciliation or a reorganization, and a system "
        "keyed on ISIN needs the full list to join today's holdings to yesterday's "
        "history.\n"
        "\n"
        "One row is returned per ISIN span. Rows carry their real dates: from_date is the"
        " day the ISIN took effect even when that is before your requested window, and "
        "to_date is null while the ISIN still applies. Your window selects which rows are"
        " returned (any row that overlaps it), it does not re-date them. A change that "
        "has been announced but is not yet effective has a from_date in the future and is"
        " only returned when your to_date reaches it.\n"
        "\n"
        "An ISIN belongs to the security, not to a listing, so every listing of the same "
        "security returns the same rows, and identifying the stock by security id "
        "(stock/sid/3001547/isin_history) is the direct way in. The from_date you pass "
        "still anchors which listing is resolved, exactly as on every other stock "
        "endpoint.",
        (
            ("namespace", "path", True, "str", "string", False, None, None, 281),
            ("identifier", "path", True, "str", "string", False, None, None, 277),
            ("from_date", "query", True, "DateLike", "date", False, None, None, 40),
            ("to_date", "query", True, "DateLike", "date", False, None, None, 28),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "stock", ("namespace", "identifier"), "reference"),
        "isin_history",
    ),
    (
        "enterprise_stock_listings_retrieve",
        "GET",
        "/api/v11/enterprise/stock/{namespace}/{identifier}/reference/listings/",
        "enterprise",
        "Listings.",
        "See every listing of the security behind a stock path: each exchange it trades "
        "on, with the ticker, MICs, currency and identifiers of that line. Call it with "
        "any form of stock path, for example stock/isin/GB00BH4HKS39/reference/listings "
        "to find every line of the security holding that ISIN, or "
        "stock/LSE/VOD/reference/listings to find the other venues of a ticker you "
        "already have.\n"
        "\n"
        "A stock path that names a security rather than a listing (an ISIN, an ortexSid, "
        "an ortexCid or a share-class FIGI) answers every other stock endpoint for the "
        "security's main listing only. To get another listing's data, take its ortexTid, "
        "or its exchangeSymbol and ticker, from a row here and use it as the stock path: "
        "stock/tid/{ortexTid}/... or stock/{exchangeSymbol}/{ticker}/....\n"
        "\n"
        "Rows are the active listings of one security that carry a ticker: the primary "
        "listing first, then by exchange importance, then by exchange symbol. On a "
        "company path (cid) the company's primary security is used; the company's other "
        "share classes have their own ISINs and their own listings. There is no date "
        "window: the listing set is as it stands today.",
        (
            ("namespace", "path", True, "str", "string", False, None, None, 281),
            ("identifier", "path", True, "str", "string", False, None, None, 277),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "stock", ("namespace", "identifier"), "reference"),
        "listings",
    ),
    (
        "enterprise_stock_market_cap_retrieve",
        "GET",
        "/api/v11/enterprise/stock/{namespace}/{identifier}/reference/market_cap/",
        "enterprise",
        "Market Cap.",
        "Follow a company's total market value day by day. Market capitalisation is "
        "reported in the instrument's own trading currency and, where an exchange rate is"
        " available, converted to US dollars so you can compare listings across markets "
        "on one scale.\n"
        "\n"
        "Market cap needs no split adjustment. A split multiplies the share count and "
        "divides the price by the same factor, so the value they multiply out to is "
        "unchanged and a figure from before a split is already comparable with a current "
        "one.",
        (
            ("namespace", "path", True, "str", "string", False, None, None, 281),
            ("identifier", "path", True, "str", "string", False, None, None, 277),
            ("from_date", "query", True, "DateLike", "date", False, None, None, 40),
            ("to_date", "query", True, "DateLike", "date", False, None, None, 28),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "stock", ("namespace", "identifier"), "reference"),
        "market_cap",
    ),
    (
        "enterprise_stock_market_intelligence_content_retrieve",
        "GET",
        "/api/v11/enterprise/stock/{namespace}/{identifier}/market_intelligence/content/",
        "enterprise",
        "Content for a Stock.",
        "ORTEX Market Intelligence content about one instrument - pulses, weekly digests,"
        " trader notes, earnings previews, convergence reports and market commentary - "
        "published inside a date window, newest first.\n"
        "\n"
        "Content matches when the instrument is its primary subject or when its body "
        "mentions the instrument, so digests and commentary that referenced it in passing"
        " are included. Each row names its own primary instrument, which is not always "
        "the one you asked for.",
        (
            ("namespace", "path", True, "str", "string", False, None, None, 281),
            ("identifier", "path", True, "str", "string", False, None, None, 277),
            ("from_date", "query", True, "DateLike", "date", False, None, None, 40),
            ("to_date", "query", True, "DateLike", "date", False, None, None, 28),
            ("content_type", "query", False, "str", "string", False, None, None, 247),
            ("pulse_type", "query", False, "str", "string", False, None, None, 248),
            ("content_theme", "query", False, "str", "string", False, None, None, 246),
            ("severity", "query", False, "str", "string", False, None, None, 245),
            ("topics", "query", False, "str", "string", False, None, None, 9),
            ("q", "query", False, "str", "string", False, None, None, 14),
            ("include", "query", False, "str", "string", False, None, None, 8),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "stock", ("namespace", "identifier"), "market_intelligence"),
        "content",
    ),
    (
        "enterprise_stock_official_short_interest_retrieve",
        "GET",
        "/api/v11/enterprise/stock/{namespace}/{identifier}/short/official_short_interest/",
        "enterprise",
        "Official short interest history.",
        "Official short-interest history for a single instrument, for enterprise keys: "
        "the same rows as the retail endpoint, uncharged.\n"
        "\n"
        "Official short interest is the short position reported by the exchange or "
        "regulator for a settlement date - FINRA in the United States, and the equivalent"
        " official feeds for Canada, Australia and Hong Kong. It is a disclosed figure, "
        "not a model.\n"
        "\n"
        "It is not the ORTEX short-interest estimate served by the Short Interest "
        "endpoint. The estimate is daily and current; the official figure is published "
        "only on the market's reporting schedule (twice a month in the United States and "
        "Canada) and reaches the public roughly a week or more after the settlement date "
        "it describes. The two routinely differ, and a gap between them is information, "
        "not an error.",
        (
            ("namespace", "path", True, "str", "string", False, None, None, 281),
            ("identifier", "path", True, "str", "string", False, None, None, 277),
            ("from_date", "query", True, "DateLike", "date", False, None, None, 40),
            ("to_date", "query", True, "DateLike", "date", False, None, None, 28),
            ("split_adjusted", "query", False, "bool", "boolean", False, None, True, 284),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "stock", ("namespace", "identifier"), "short"),
        "official_short_interest",
    ),
    (
        "enterprise_stock_options_chain_retrieve",
        "GET",
        "/api/v11/enterprise/stock/{namespace}/{identifier}/options/chain/",
        "enterprise",
        "Option Chain.",
        "Retrieve the complete option chain for a ticker on one expiry date.",
        (
            ("namespace", "path", True, "str", "string", False, None, None, 281),
            ("identifier", "path", True, "str", "string", False, None, None, 277),
            ("expiry", "query", True, "DateLike", "date", False, None, None, 264),
            ("date", "query", False, "DateLike", "date", False, None, None, 252),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "stock", ("namespace", "identifier"), "options"),
        "chain",
    ),
    (
        "enterprise_stock_options_details_retrieve",
        "GET",
        "/api/v11/enterprise/stock/{namespace}/{identifier}/options/details/",
        "enterprise",
        "Option Details.",
        "Retrieve one option-data field for a ticker, listed by expiry date and then "
        "strike price. Select the field with the required 'parameter_name' query "
        "parameter.",
        (
            ("namespace", "path", True, "str", "string", False, None, None, 281),
            ("identifier", "path", True, "str", "string", False, None, None, 277),
            (
                "parameter_name",
                "query",
                True,
                "Literal['ask_price', 'ask_size', 'bid_price', 'bid_size', 'delta', 'gamma', "
                "'implied_vol', 'last_price', 'last_size', 'oi', 'put_call_oi_ratio', "
                "'put_call_volume_ratio', 'rho', 'theta', 'vega', 'volume']",
                "string",
                False,
                (
                    "ask_price",
                    "ask_size",
                    "bid_price",
                    "bid_size",
                    "delta",
                    "gamma",
                    "implied_vol",
                    "last_price",
                    "last_size",
                    "oi",
                    "put_call_oi_ratio",
                    "put_call_volume_ratio",
                    "rho",
                    "theta",
                    "vega",
                    "volume",
                ),
                None,
                271,
            ),
            ("date", "query", False, "DateLike", "date", False, None, None, 252),
            ("num_strikes", "query", False, "int", "integer", False, None, None, 51),
            ("all_data", "query", False, "bool", "boolean", False, None, None, 257),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "stock", ("namespace", "identifier"), "options"),
        "details",
    ),
    (
        "enterprise_stock_options_expiries_retrieve",
        "GET",
        "/api/v11/enterprise/stock/{namespace}/{identifier}/options/expiries/",
        "enterprise",
        "Option Expiries.",
        "Retrieve every tradeable option expiry date for a ticker. Two kinds of date are "
        "left out: expiries backed by only a strike or two, which are a data artifact "
        "rather than a real listing, and expiries whose contracts are all unquoted - they"
        " carry open interest but have no bid or ask, so no chain, price or implied "
        "volatility exists for them.",
        (
            ("namespace", "path", True, "str", "string", False, None, None, 281),
            ("identifier", "path", True, "str", "string", False, None, None, 277),
            ("from_date", "query", True, "DateLike", "date", False, None, None, 40),
            ("to_date", "query", True, "DateLike", "date", False, None, None, 28),
            ("date", "query", False, "DateLike", "date", False, None, None, 252),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "stock", ("namespace", "identifier"), "options"),
        "expiries",
    ),
    (
        "enterprise_stock_options_flow_retrieve",
        "GET",
        "/api/v11/enterprise/stock/{namespace}/{identifier}/options/flow/",
        "enterprise",
        "Options Flow.",
        "Every options flow print on one underlying - sweeps, blocks and large prints - "
        "with the quote it traded against and whether the buyer or the seller initiated "
        "it.\n"
        "\n"
        "Use from_date and to_date to select the US/Eastern sessions (at most 31 days per"
        " request); rows are oldest first. The rows are the region endpoint's rows for "
        "this listing, without the identity block (the envelope's instrument block "
        "identifies the listing once).",
        (
            ("namespace", "path", True, "str", "string", False, None, None, 281),
            ("identifier", "path", True, "str", "string", False, None, None, 277),
            ("from_date", "query", True, "DateLike", "date", False, None, None, 40),
            ("to_date", "query", True, "DateLike", "date", False, None, None, 28),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "stock", ("namespace", "identifier"), "options"),
        "flow",
    ),
    (
        "enterprise_stock_options_flow_summary_retrieve",
        "GET",
        "/api/v11/enterprise/stock/{namespace}/{identifier}/options/flow_summary/",
        "enterprise",
        "Options Flow Summary.",
        "One row per session summarizing the options flow on one underlying: how many "
        "sweeps, blocks and large prints, how much premium, how much of it the buyer or "
        "the seller initiated, and the ORTEX directional flow score.\n"
        "\n"
        "Use from_date and to_date to select the US/Eastern sessions (at most 92 days per"
        " request). The rows are the region endpoint's rows for this listing, without the"
        " identity block.",
        (
            ("namespace", "path", True, "str", "string", False, None, None, 281),
            ("identifier", "path", True, "str", "string", False, None, None, 277),
            ("from_date", "query", True, "DateLike", "date", False, None, None, 40),
            ("to_date", "query", True, "DateLike", "date", False, None, None, 28),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "stock", ("namespace", "identifier"), "options"),
        "flow_summary",
    ),
    (
        "enterprise_stock_options_moneyness_ts_retrieve",
        "GET",
        "/api/v11/enterprise/stock/{namespace}/{identifier}/options/moneyness_ts/",
        "enterprise",
        "Option Moneyness.",
        "Track the out-of-the-money (OTM) share of a ticker's options open interest and "
        "volume, day by day.\n"
        "\n"
        "A call is out-of-the-money when its strike is above the closing price on that "
        "date; a put when its strike is below it. All expiries are included, and each "
        "percentage is measured against that side's total open interest (or volume) for "
        "the same date.\n"
        "\n"
        "The ticker in the path names the listing that held it on from_date (or to_date "
        "when from_date is omitted), so a reused or renamed ticker returns the instrument"
        " that traded under it in your window.",
        (
            ("namespace", "path", True, "str", "string", False, None, None, 281),
            ("identifier", "path", True, "str", "string", False, None, None, 277),
            ("from_date", "query", True, "DateLike", "date", False, None, None, 40),
            ("to_date", "query", True, "DateLike", "date", False, None, None, 28),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "stock", ("namespace", "identifier"), "options"),
        "moneyness_ts",
    ),
    (
        "enterprise_stock_options_open_interest_ts_retrieve",
        "GET",
        "/api/v11/enterprise/stock/{namespace}/{identifier}/options/open_interest_ts/",
        "enterprise",
        "Option Open Interest.",
        "Track a ticker's options open interest day by day: total open interest across "
        "all of its listed calls, all of its listed puts, and the two together.\n"
        "\n"
        "History runs from January 2012 for US-listed options, with a gap from July 2012 "
        "to March 2013 where the source chains are missing. The last three months are "
        "recalculated several times a day, so recent rows can be revised.",
        (
            ("namespace", "path", True, "str", "string", False, None, None, 281),
            ("identifier", "path", True, "str", "string", False, None, None, 277),
            ("from_date", "query", True, "DateLike", "date", False, None, None, 40),
            ("to_date", "query", True, "DateLike", "date", False, None, None, 28),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "stock", ("namespace", "identifier"), "options"),
        "open_interest_ts",
    ),
    (
        "enterprise_stock_options_pcr_retrieve",
        "GET",
        "/api/v11/enterprise/stock/{namespace}/{identifier}/options/pcr/",
        "enterprise",
        "Option PCR Sentiment.",
        "Compare a ticker's put/call ratio, by open interest and by volume, across the "
        "most recent option-data snapshot, the trading day before it, and a week before "
        "that.",
        (
            ("namespace", "path", True, "str", "string", False, None, None, 281),
            ("identifier", "path", True, "str", "string", False, None, None, 277),
            ("date", "query", False, "DateLike", "date", False, None, None, 252),
            ("days_fwd", "query", False, "int", "integer", False, None, None, 54),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "stock", ("namespace", "identifier"), "options"),
        "pcr",
    ),
    (
        "enterprise_stock_options_pcr_ts_retrieve",
        "GET",
        "/api/v11/enterprise/stock/{namespace}/{identifier}/options/pcr_ts/",
        "enterprise",
        "Option PCR.",
        "Track a ticker's put/call ratio, by open interest and by volume, day by day.",
        (
            ("namespace", "path", True, "str", "string", False, None, None, 281),
            ("identifier", "path", True, "str", "string", False, None, None, 277),
            ("from_date", "query", True, "DateLike", "date", False, None, None, 40),
            ("to_date", "query", True, "DateLike", "date", False, None, None, 28),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "stock", ("namespace", "identifier"), "options"),
        "pcr_ts",
    ),
    (
        "enterprise_stock_peers_retrieve",
        "GET",
        "/api/v11/enterprise/stock/{namespace}/{identifier}/peers/ranked/",
        "enterprise",
        "Peers.",
        "Identify a stock's peer companies, with each peer's latest price moves next to "
        "the stock's own. Two kinds of peer are served. Business peers (the default) are "
        "the company's closest listed competitors and comparable businesses, ranked by "
        "how close the businesses are: use them to see who a company competes with. "
        "Price-correlation peers (source=price_correlation, or source=market where "
        "enabled) are the companies whose share prices have historically moved most "
        "closely with the stock, ranked by price correlation: use them for trading and "
        "risk work. The Peers page of the ORTEX platform offers the same choice with the "
        "same default.\n"
        "\n"
        "The Peer Rating is the strength of the relationship, 0 to 100, higher being "
        "closer. For business peers it is how close the two businesses are, raised when "
        "each company counts the other as a peer; for price_correlation and market peers "
        "it is the historical price correlation. The Effect Score combines the Peer "
        "Rating with the peer's one-week price move, to spot the most significant peer "
        "moves over the last week.",
        (
            ("namespace", "path", True, "str", "string", False, None, None, 281),
            ("identifier", "path", True, "str", "string", False, None, None, 277),
            ("country", "query", False, "str", "string", False, None, None, 47),
            ("num_peers", "query", False, "int", "integer", False, None, 100, 50),
            (
                "model",
                "query",
                False,
                "Literal['linear', 'power', 'softmax']",
                "string",
                False,
                (
                    "linear",
                    "power",
                    "softmax",
                ),
                "linear",
                15,
            ),
            (
                "source",
                "query",
                False,
                "Literal['business', 'market', 'price_correlation']",
                "string",
                False,
                (
                    "business",
                    "market",
                    "price_correlation",
                ),
                None,
                289,
            ),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "stock", ("namespace", "identifier"), "peers"),
        "ranked",
    ),
    (
        "enterprise_stock_reports_retrieve",
        "GET",
        "/api/v11/enterprise/bulk/market_intelligence/stock_reports/",
        "enterprise",
        "Stock Reports.",
        "Weekly per-company Stock Reports - long-form analytical write-ups generated from"
        " ORTEX data, delivered as Markdown. Returns the published feed, newest first. "
        "One company's report is "
        "/api/v11/enterprise/stock/{namespace}/{identifier}/market_intelligence/stock_reports/."
        "\n"
        "\n"
        "Enterprise keys receive the full article body. There is no premium gate and no "
        "truncation on this surface.",
        (
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "bulk", "market_intelligence"),
        "stock_reports",
    ),
    (
        "enterprise_stock_scores_retrieve",
        "GET",
        "/api/v11/enterprise/bulk/scores/stock_scores/",
        "enterprise",
        "Stock Scores.",
        "Region-wide ORTEX Stock Scores for a single date. One request returns the five "
        "scores for every covered company listed in the requested region, so a single "
        "call replaces a per-ticker fan-out. The response is uncharged, and every row "
        "carries the company's ORTEX Company ID so it can be joined onto any other ORTEX "
        "dataset.\n"
        "\n"
        "ORTEX Stock Scores condense a wide set of fundamental and market indicators into"
        " five scores from 0 to 100, so you can see at a glance how a stock stands on "
        "quality, value, momentum and growth, and overall. Each score is built from "
        "factor percentiles (a stock's rank on each underlying metric against the rest of"
        " the covered universe), weighted within its family and normalized so that 100 is"
        " the best.\n"
        "\n"
        "The date resolves to the latest score computation on or before it, and each "
        "row's date is that computation's date; the envelope's scope.date echoes the date"
        " you asked for. Scores describe a company, not a listing, so there is one row "
        "per company however many of its listings trade in the region, and no listing or "
        "security ids. A company not scored in that computation is absent; a company "
        "scored with no component data carries null scores.\n"
        "\n"
        "Scores are computed each weekday, around 14:00 UTC. Each row carries the most "
        "recent computation on or before its date, so values hold steady until the next "
        "computation lands. Because a computation dated D is published during D's US "
        "session, a backtest should treat the scores dated D as usable from about 14:00 "
        "UTC on D, not from D's open.\n"
        "\n"
        "By default the scores use ORTEX's standard weight set. Pass weights to score "
        "with your own: a comma-separated list of metric:weight pairs (for example "
        "quality:50,momentum:65,roa:100); metric names are case-sensitive and lower case."
        " Any component metric you leave out is weighted 0, so a custom weight set scores"
        " only on what you name; a family key (quality, growth, momentum, value) you "
        "leave out keeps its standard weight. At least one component must be weighted "
        "above 0: family keys scale a family and cannot be used alone.",
        (
            ("region", "query", False, "str", "string", False, None, "US", 288),
            ("date", "query", False, "DateLike", "date", False, None, None, 276),
            ("weights", "query", False, "str", "string", False, None, None, 10),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "bulk", "scores"),
        "stock_scores",
    ),
    (
        "enterprise_stock_short_interest_intraday_retrieve",
        "GET",
        "/api/v11/enterprise/stock/{namespace}/{identifier}/short/short_interest_intraday/",
        "enterprise",
        "Intraday short interest history.",
        "Track short interest as it moves through the session, not once a day. This "
        "endpoint returns ORTEX's intraday short-interest series for one instrument, so "
        "you can see positioning build and unwind in near real time instead of waiting "
        "for the next daily estimate.\n"
        "\n"
        "The series is a run of half-open [startAt, endAt) intervals in UTC. Each "
        "interval carries the short interest in effect from its start until its end; "
        "endAt is null for the interval that is still open. The series starts each "
        "session from the daily short-interest estimate and moves intraday as soon as "
        "market data indicates a change in short interest.\n"
        "\n"
        "from_date and to_date select calendar days (UTC, inclusive). Every interval that"
        " overlaps the window is returned whole, so the first interval may start before "
        "from_date and the last may end after to_date. Both bounds are required on this "
        "endpoint. The response is uncharged, and the instrument block carries the full "
        "identifier set.",
        (
            ("namespace", "path", True, "str", "string", False, None, None, 281),
            ("identifier", "path", True, "str", "string", False, None, None, 277),
            ("from_date", "query", True, "DateLike", "date", False, None, None, 40),
            ("to_date", "query", True, "DateLike", "date", False, None, None, 28),
            ("split_adjusted", "query", False, "bool", "boolean", False, None, True, 284),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "stock", ("namespace", "identifier"), "short"),
        "short_interest_intraday",
    ),
    (
        "enterprise_stock_short_interest_live_retrieve",
        "GET",
        "/api/v11/enterprise/stock/{namespace}/{identifier}/short/short_interest_live/",
        "enterprise",
        "Live Short Interest.",
        "The live intraday short-interest estimate for one instrument, as it stands right"
        " now.\n"
        "\n"
        "The response is a single row combining the daily short-interest estimate the day"
        " started from, the live estimate and its change against that baseline, and the "
        "live ORTEX composite cost to borrow, which is seeded from the daily cost to "
        "borrow and kept live through the trading day, converging on the session's daily "
        "value.\n"
        "\n"
        "An instrument with no live record right now, or outside the countries served, "
        "returns an empty result (meta.emptyReason noDataAvailableForInstrument), not an "
        "error.",
        (
            ("namespace", "path", True, "str", "string", False, None, None, 281),
            ("identifier", "path", True, "str", "string", False, None, None, 277),
            ("split_adjusted", "query", False, "bool", "boolean", False, None, True, 284),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "stock", ("namespace", "identifier"), "short"),
        "short_interest_live",
    ),
    (
        "enterprise_stock_short_interest_retrieve",
        "GET",
        "/api/v11/enterprise/stock/{namespace}/{identifier}/short/short_interest/",
        "enterprise",
        "Short interest history.",
        "Short-interest estimate timeseries for a single instrument, served from the same"
        " daily dataset as the enterprise bulk endpoint - a timeseries row is identical "
        "to the bulk row for the same listing and date, so the two access patterns can be"
        " mixed freely.\n"
        "\n"
        "Built for enterprise consumers: the response is uncharged (no credits). "
        "Instrument identity is stated once in the envelope's instrument block; data rows"
        " carry only the date and the measures.",
        (
            ("namespace", "path", True, "str", "string", False, None, None, 281),
            ("identifier", "path", True, "str", "string", False, None, None, 277),
            ("from_date", "query", True, "DateLike", "date", False, None, None, 40),
            ("to_date", "query", True, "DateLike", "date", False, None, None, 28),
            ("split_adjusted", "query", False, "bool", "boolean", False, None, True, 284),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "stock", ("namespace", "identifier"), "short"),
        "short_interest",
    ),
    (
        "enterprise_stock_short_score_retrieve",
        "GET",
        "/api/v11/enterprise/stock/{namespace}/{identifier}/short/short_score/",
        "enterprise",
        "Short score history.",
        "Short-score timeseries for a single instrument, served from the same daily "
        "dataset as the enterprise bulk endpoint - a timeseries row is identical to the "
        "bulk row for the same listing and date, so the two access patterns can be mixed "
        "freely.\n"
        "\n"
        "Built for enterprise consumers: the response is uncharged (no credits). "
        "Instrument identity is stated once in the envelope's instrument block; data rows"
        " carry only the date and the measure.",
        (
            ("namespace", "path", True, "str", "string", False, None, None, 281),
            ("identifier", "path", True, "str", "string", False, None, None, 277),
            ("from_date", "query", True, "DateLike", "date", False, None, None, 40),
            ("to_date", "query", True, "DateLike", "date", False, None, None, 28),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "stock", ("namespace", "identifier"), "short"),
        "short_score",
    ),
    (
        "enterprise_stock_stock_reports_retrieve",
        "GET",
        "/api/v11/enterprise/stock/{namespace}/{identifier}/market_intelligence/stock_reports/",
        "enterprise",
        "Stock Report for a Stock.",
        "The published Stock Report for the company behind one listing: a weekly long-"
        "form analytical write-up generated from ORTEX data, delivered as Markdown. Name "
        "the company by any of its listings; every listing of a company answers with the "
        "same report.\n"
        "\n"
        "Enterprise keys receive the full article body.",
        (
            ("namespace", "path", True, "str", "string", False, None, None, 281),
            ("identifier", "path", True, "str", "string", False, None, None, 277),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "stock", ("namespace", "identifier"), "market_intelligence"),
        "stock_reports",
    ),
    (
        "enterprise_stock_stock_scores_retrieve",
        "GET",
        "/api/v11/enterprise/stock/{namespace}/{identifier}/scores/stock_scores/",
        "enterprise",
        "Stock Scores.",
        "ORTEX Stock Scores condense a wide set of fundamental and market indicators into"
        " five scores from 0 to 100, so you can see at a glance how a stock stands on "
        "quality, value, momentum and growth, and overall. Each score is built from "
        "factor percentiles (a stock's rank on each underlying metric against the rest of"
        " the covered universe), weighted within its family and normalized so that 100 is"
        " the best.\n"
        "\n"
        "Scores are computed each weekday, around 14:00 UTC. Each row carries the most "
        "recent computation on or before its date, so values hold steady until the next "
        "computation lands. Because a computation dated D is published during D's US "
        "session, a backtest should treat the scores dated D as usable from about 14:00 "
        "UTC on D, not from D's open.\n"
        "\n"
        "By default the scores use ORTEX's standard weight set. Pass weights to score "
        "with your own: a comma-separated list of metric:weight pairs (for example "
        "quality:50,momentum:65,roa:100); metric names are case-sensitive and lower case."
        " Any component metric you leave out is weighted 0, so a custom weight set scores"
        " only on what you name; a family key (quality, growth, momentum, value) you "
        "leave out keeps its standard weight. At least one component must be weighted "
        "above 0: family keys scale a family and cannot be used alone.",
        (
            ("namespace", "path", True, "str", "string", False, None, None, 281),
            ("identifier", "path", True, "str", "string", False, None, None, 277),
            ("from_date", "query", True, "DateLike", "date", False, None, None, 40),
            ("to_date", "query", True, "DateLike", "date", False, None, None, 28),
            ("weights", "query", False, "str", "string", False, None, None, 10),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "stock", ("namespace", "identifier"), "scores"),
        "stock_scores",
    ),
    (
        "enterprise_stock_themes_company_retrieve",
        "GET",
        "/api/v11/enterprise/stock/{namespace}/{identifier}/themes/company/",
        "enterprise",
        "Company themes.",
        "The business themes ORTEX has tagged the requested company with: what the "
        "company actually does, read from the business segments it reports and mapped "
        "onto a curated taxonomy (semiconductors, cloud, ev, public_safety, ...). These "
        "themes are what the Peers endpoint's source=market set is built from, so this "
        "endpoint explains why a company has the market peers it has.\n"
        "\n"
        "Each row names the theme, how strongly the company's segments support it, and "
        "whether it was derived from the segments or set by an ORTEX override. Rows are "
        "ordered by score, highest first.",
        (
            ("namespace", "path", True, "str", "string", False, None, None, 281),
            ("identifier", "path", True, "str", "string", False, None, None, 277),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "stock", ("namespace", "identifier"), "themes"),
        "company",
    ),
    (
        "enterprise_stock_threshold_list_retrieve",
        "GET",
        "/api/v11/enterprise/stock/{namespace}/{identifier}/short/threshold_list/",
        "enterprise",
        "Reg SHO Threshold List.",
        "A security goes on a Reg SHO threshold list when fails to deliver in it stay "
        "large (at least 10,000 shares and 0.5% of shares outstanding) for five "
        "consecutive settlement days. US venues publish their lists every trading "
        "evening. A long stay on the list signals persistent settlement stress, and after"
        " 13 consecutive settlement days Reg SHO requires brokers to close out the fails."
        "\n"
        "\n"
        "One row is returned for each date a threshold list was published. On those dates"
        " a listing that is not on any venue's list is reported as off the list. Dates "
        "with no list, such as weekends and market holidays, are not returned.\n"
        "\n"
        "Lists are published the evening of the date they are for, so each row's "
        "published date is its list date.\n"
        "\n"
        "Consecutive days counts the list dates in a row, up to and including this one, "
        "that the listing was on the list, including days before your window. It is zero "
        "when the listing is off the list.\n"
        "\n"
        "US listings only: the lists cover US-listed securities, so a request for any "
        "other listing or region is rejected with a message saying so.",
        (
            ("namespace", "path", True, "str", "string", False, None, None, 281),
            ("identifier", "path", True, "str", "string", False, None, None, 277),
            ("from_date", "query", True, "DateLike", "date", False, None, None, 40),
            ("to_date", "query", True, "DateLike", "date", False, None, None, 28),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "stock", ("namespace", "identifier"), "short"),
        "threshold_list",
    ),
    (
        "enterprise_stock_ticker_history_retrieve",
        "GET",
        "/api/v11/enterprise/stock/{namespace}/{identifier}/reference/ticker_history/",
        "enterprise",
        "Ticker History.",
        "See every ticker a listing has traded under and every venue it has traded on, "
        "with the dates each combination held. Tickers get reused and listings move "
        "between exchanges, so the same symbol can name different companies in different "
        "years; this endpoint tells you which one you are looking at and what it was "
        "called before.\n"
        "\n"
        "One row is returned per period over which both the ticker and the venue were "
        "unchanged, so a rename or an exchange move starts a new row and nothing else "
        "does. Rows carry their real dates: from_date is the day the ticker was adopted "
        "on that venue even when that is before your requested window, and to_date is "
        "null while the row still applies. The last row of a delisted listing has an end "
        "date, and a period in which the listing had no ticker (the weekend between an "
        "old ticker and a new one, for example) falls in no row. Where the first date of "
        "a long-retired listing is not known, from_date is null. Your window selects "
        "which rows are returned (any row that overlaps it), it does not re-date them.\n"
        "\n"
        "The from_date you pass also decides which listing you get, because a ticker can "
        "have belonged to different companies over time: US/FB with a 2019 from_date is "
        "Meta's listing, and the history returned is Meta's. To ask for a specific "
        "listing regardless of what it is called today, identify it by ORTEX id instead, "
        "for example stock/tid/6696628/ticker_history. On this endpoint from_date and "
        "to_date are required on every path, including tid: state a wide window to read "
        "the listing's whole history.\n"
        "\n"
        "This is the history of one listing. A company with several listings has a "
        "history per listing; when you identify the stock by security id, company id or "
        "ISIN you get its primary listing as at from_date. ISIN changes are not part of "
        "this history because an ISIN belongs to the security rather than to the listing;"
        " use the isin_history endpoint.",
        (
            ("namespace", "path", True, "str", "string", False, None, None, 281),
            ("identifier", "path", True, "str", "string", False, None, None, 277),
            ("from_date", "query", True, "DateLike", "date", False, None, None, 40),
            ("to_date", "query", True, "DateLike", "date", False, None, None, 28),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("enterprise",),
        (),
        False,
        False,
        ("enterprise", "stock", ("namespace", "identifier"), "reference"),
        "ticker_history",
    ),
    (
        "etf_flows_retrieve",
        "GET",
        "/api/v11/bulk/etf/flows/",
        "retail",
        "ETF flows.",
        "The ETF money-flow aggregate: for every day in the window, the inflow, outflow, "
        "net flow, assets under management and fund count of each category within a "
        "classification group (asset class, geography, sector, size or strategy), for a "
        "region. This is the series the ORTEX money-flow page charts, served as rows.\n"
        "\n"
        "One call returns a whole window, and every figure is in USD, so groups and "
        "regions compare directly. Rows describe groups of funds, not one fund or stock, "
        "so they carry no ORTEX identifiers.\n"
        "\n"
        "A fund's daily flow is its NAV times the change in its shares outstanding, "
        "converted to USD on the day. Flows are summed per category over the share "
        "classes that carry the label; share-class assets are counted once, never "
        "alongside their parent fund. A day is written the morning after, and late-"
        "reporting funds keep landing for a day or two, so the most recent dates can "
        "still be filling in.",
        (
            ("from_date", "query", True, "DateLike", "date", False, None, None, 38),
            ("region", "query", False, "str", "string", False, None, "US", 288),
            ("to_date", "query", False, "DateLike", "date", False, None, None, 27),
            (
                "group",
                "query",
                False,
                "Literal['asset_class', 'geography', 'sector', 'size', 'strategy']",
                "string",
                False,
                (
                    "asset_class",
                    "geography",
                    "sector",
                    "size",
                    "strategy",
                ),
                None,
                263,
            ),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("trader", "quant", "developer"),
        (),
        True,
        True,
        ("bulk", "etf"),
        "flows",
    ),
    (
        "etf_holders_retrieve",
        "GET",
        "/api/v11/stock/{namespace}/{identifier}/etf/holders/",
        "retail",
        "ETF holders.",
        "The exchange-traded funds that hold a stock on a date, largest position first, "
        "with each fund's share count as a percentage of the stock's shares outstanding.\n"
        "\n"
        "A fund is listed when its holdings file on the date (see below) contains the "
        "stock; a fund that sold it in its latest file is not reported from an older one."
        " ``date`` defaults to today.",
        (
            ("namespace", "path", True, "str", "string", False, None, None, 281),
            ("identifier", "path", True, "str", "string", False, None, None, 277),
            ("date", "query", False, "DateLike", "date", False, None, None, 252),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("trader", "quant", "developer"),
        (),
        True,
        True,
        ("stock", ("namespace", "identifier"), "etf"),
        "holders",
    ),
    (
        "etf_holdings_retrieve",
        "GET",
        "/api/v11/stock/{namespace}/{identifier}/etf/holdings/",
        "retail",
        "ETF holdings.",
        "One exchange-traded fund's holdings on a date: every line of the fund's "
        "published holdings file, largest weight first.\n"
        "\n"
        "Name the fund in the path and the date with ``date`` (default: today, which "
        "serves the fund's latest file).",
        (
            ("namespace", "path", True, "str", "string", False, None, None, 281),
            ("identifier", "path", True, "str", "string", False, None, None, 277),
            ("date", "query", False, "DateLike", "date", False, None, None, 252),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("trader", "quant", "developer"),
        (),
        True,
        True,
        ("stock", ("namespace", "identifier"), "etf"),
        "holdings",
    ),
    (
        "etf_implied_demand_retrieve",
        "GET",
        "/api/v11/stock/{namespace}/{identifier}/etf/implied_demand/",
        "retail",
        "ETF implied demand.",
        "Flow-implied passive demand: the buying or selling of a stock that ETF creations"
        " and redemptions implied on each date. When an ETF creates units it buys its "
        "basket and when it redeems it sells it, so each fund's daily flow (NAV times the"
        " change in units, in USD) times the stock's weight in that fund, summed over "
        "every ETF holding the stock, is the passive demand for it that day, in USD, in "
        "shares, and as a share of average daily volume and of shares outstanding.\n"
        "\n"
        "One row per date with ETF flows into or out of the stock, over a date window.",
        (
            ("namespace", "path", True, "str", "string", False, None, None, 281),
            ("identifier", "path", True, "str", "string", False, None, None, 277),
            ("from_date", "query", True, "DateLike", "date", False, None, None, 39),
            ("to_date", "query", False, "DateLike", "date", False, None, None, 27),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("trader", "quant", "developer"),
        (),
        True,
        True,
        ("stock", ("namespace", "identifier"), "etf"),
        "implied_demand",
    ),
    (
        "events_earnings_retrieve",
        "GET",
        "/api/v11/bulk/events/earnings/",
        "retail",
        "Earnings Calendar.",
        "Upcoming and recent earnings announcements across the ORTEX US earnings "
        "universe, with the announcement time where the company has published one.\n"
        "\n"
        "Use it as an earnings calendar: the default window runs from a week ago to a "
        "month ahead, so one call answers both what has just reported and what reports "
        "next.",
        (
            ("from_date", "query", False, "DateLike", "date", False, None, None, 18),
            ("to_date", "query", False, "DateLike", "date", False, None, None, 29),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("trader", "quant", "developer"),
        (),
        True,
        True,
        ("bulk", "events"),
        "earnings",
    ),
    (
        "events_government_trades_retrieve",
        "GET",
        "/api/v11/bulk/events/government_trades/",
        "retail",
        "US Government Trades.",
        "Public securities transactions disclosed by members of the US government: "
        "congressional STOCK Act filings by members of the House and Senate, executive-"
        "branch OGE Form 278-T periodic transaction reports filed by senior officials "
        "(cabinet members, agency heads and other presidential appointees), and federal "
        "judges' and justices' periodic transaction reports from the JEFS database.\n"
        "\n"
        "Each row identifies the stock, the official who filed, their party, chamber and "
        "branch, the committees they sit on, the transaction type and its disclosed "
        "dollar band, and when the transaction happened, was reported and became public.",
        (
            ("from_date", "query", False, "DateLike", "date", False, None, None, 24),
            ("to_date", "query", False, "DateLike", "date", False, None, None, 35),
            ("party", "query", False, "str", "string", False, None, None, 267),
            ("chamber", "query", False, "str", "string", False, None, None, 266),
            ("branch", "query", False, "str", "string", False, None, None, 2),
            ("transaction_type", "query", False, "str", "string", False, None, None, 278),
            ("filer_name", "query", False, "str", "string", False, None, None, 48),
            ("committees", "query", False, "str", "string", False, None, None, 4),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("trader", "quant", "developer"),
        (),
        True,
        True,
        ("bulk", "events"),
        "government_trades",
    ),
    (
        "institutional_holders_retrieve",
        "GET",
        "/api/v11/stock/{namespace}/{identifier}/institutional/holders/",
        "retail",
        "Institutional holders.",
        "The investment managers holding a stock at one quarter end, from their SEC Form "
        "13F reports, with each manager's change from the previous quarter end.\n"
        "\n"
        "One row per manager: shares held and their reported value, shares held a quarter"
        " earlier, the change, and whether the manager opened, added to, trimmed or "
        "exited the position.",
        (
            ("namespace", "path", True, "str", "string", False, None, None, 281),
            ("identifier", "path", True, "str", "string", False, None, None, 277),
            ("report_period", "query", False, "DateLike", "date", False, None, None, 259),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("trader", "quant", "developer"),
        (),
        True,
        True,
        ("stock", ("namespace", "identifier"), "institutional"),
        "holders",
    ),
    (
        "market_altdata_ai_compute_capacity_retrieve",
        "GET",
        "/api/v11/market/altdata/ai_compute_capacity/",
        "retail",
        "AI compute capacity, full list: GPU clusters, chip sales and data centers.",
        "Who owns AI compute and how fast it is being built, as the research institute "
        "Epoch AI estimates it: the AI chips each designer sells per quarter in units, "
        "computing power and approximate dollars; the computing power of known GPU "
        "clusters per owner; and the power, computing power and capital cost of about a "
        "hundred of the largest AI data centers at each dated stage of their build-out.\n"
        "\n"
        "Computing power is stated in H100 equivalents, a chip's or a site's performance "
        "as a number of NVIDIA H100s, which is what makes NVIDIA's shipments comparable "
        "with Google's and Amazon's own chips.\n"
        "\n"
        "These are estimates, compiled from company statements, analyst reports, permits "
        "and satellite imagery, and revised without notice. No filing reports any of it. "
        "This is the full list; the per-instrument ai_compute_capacity endpoint serves a "
        "listed company's rows of it.",
        (
            ("from_date", "query", True, "DateLike", "date", False, None, None, 38),
            ("market", "query", False, "str", "string", False, None, None, 71),
            ("to_date", "query", False, "DateLike", "date", False, None, None, 27),
            ("series", "query", False, "str", "string", False, None, None, 102),
            ("source", "query", False, "str", "string", False, None, None, 193),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("trader", "quant", "developer"),
        (),
        True,
        True,
        ("market", "altdata"),
        "ai_compute_capacity",
    ),
    (
        "market_altdata_air_traffic_retrieve",
        "GET",
        "/api/v11/market/altdata/air_traffic/",
        "retail",
        "Market-wide air traffic and capacity.",
        "Japanese air traffic and capacity for the whole market: passengers carried, "
        "revenue passenger-kilometres, seat-kilometres and cargo on Japanese airlines, "
        "with domestic and international flying counted separately, from the Ministry of "
        "Land, Infrastructure, Transport and Tourism's monthly preliminary survey.\n"
        "\n"
        "It is the monthly read on the demand ANA and Japan Airlines are flying into, and"
        " on whether Japanese international capacity is keeping up with the traffic "
        "returning to it, about two months after the month closes and well before either "
        "group reports the quarter.\n"
        "\n"
        "The preliminary release aggregates every Japanese carrier and names none of "
        "them, which is why it is served here rather than on the per-instrument "
        "air_traffic endpoint alongside the regulators that do name airlines.\n"
        "\n"
        "Air passengers for the five European countries that report nothing to Eurostat's"
        " airport tables, from each national statistics office: Albania (INSTAT), Kosovo "
        "(the Kosovo Agency of Statistics, with arrivals, departures and flights at "
        "Prishtina), Moldova (the National Bureau of Statistics), Belarus (Belstat) and "
        "Ukraine (the State Statistics Service).",
        (
            ("from_date", "query", True, "DateLike", "date", False, None, None, 38),
            ("market", "query", False, "str", "string", False, None, None, 58),
            ("to_date", "query", False, "DateLike", "date", False, None, None, 27),
            ("series", "query", False, "str", "string", False, None, None, 89),
            ("source", "query", False, "str", "string", False, None, None, 169),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("trader", "quant", "developer"),
        (),
        True,
        True,
        ("market", "altdata"),
        "air_traffic",
    ),
    (
        "market_altdata_alcohol_sales_retrieve",
        "GET",
        "/api/v11/market/altdata/alcohol_sales/",
        "retail",
        "Restaurant and bar alcohol sales, Texas state totals.",
        "What every restaurant, bar, hotel and venue in Texas with a mixed beverage "
        "permit took in alcohol sales each month, in total: liquor, wine and beer "
        "receipts, the locations reporting, and same-location growth against the year "
        "before, summed from the returns filed with the Texas Comptroller.\n"
        "\n"
        "It is the market a Texas restaurant operator is measured against. An operator "
        "whose same-location growth is above the state's is taking share; one below it is"
        " losing it. The returns are due on the 20th of the following month, so the state"
        " figure for a month is public about three weeks after it ends.",
        (
            ("from_date", "query", True, "DateLike", "date", False, None, None, 38),
            ("market", "query", False, "str", "string", False, None, None, 84),
            ("to_date", "query", False, "DateLike", "date", False, None, None, 27),
            ("series", "query", False, "str", "string", False, None, None, 151),
            ("source", "query", False, "str", "string", False, None, None, 227),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("trader", "quant", "developer"),
        (),
        True,
        True,
        ("market", "altdata"),
        "alcohol_sales",
    ),
    (
        "market_altdata_capital_expenditure_retrieve",
        "GET",
        "/api/v11/market/altdata/capital_expenditure/",
        "retail",
        "Hyperscaler capital expenditure, five-company total.",
        "The combined quarterly capital expenditure of Microsoft, Alphabet, Amazon, Meta "
        "and Oracle: the headline figure of the AI build-out, summed from what each files"
        " with the SEC.\n"
        "\n"
        "It is the demand side of AI hardware. The five companies' spending on data "
        "centers and the chips inside them becomes the revenue of their suppliers one to "
        "two quarters later. The per-company figures behind the total are served by the "
        "per-instrument capital_expenditure endpoint.",
        (
            ("from_date", "query", True, "DateLike", "date", False, None, None, 38),
            ("market", "query", False, "str", "string", False, None, None, 86),
            ("to_date", "query", False, "DateLike", "date", False, None, None, 27),
            ("series", "query", False, "str", "string", False, None, None, 125),
            ("source", "query", False, "str", "string", False, None, None, 240),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("trader", "quant", "developer"),
        (),
        True,
        True,
        ("market", "altdata"),
        "capital_expenditure",
    ),
    (
        "market_altdata_computing_cost_retrieve",
        "GET",
        "/api/v11/market/altdata/computing_cost/",
        "retail",
        "Cloud compute rental prices, memory spot prices and chip billings.",
        "What it costs to rent a GPU, a CPU and a gigabyte of memory in the cloud, and "
        "what the chips behind them sell for. The ORTEX GPU, CPU and Arm CPU price "
        "indexes; every provider's own on-demand and spot price per GPU model; two "
        "independent GPU price datasets; DRAM and NAND flash spot prices per part; and "
        "worldwide semiconductor billings by region since 1986.\n"
        "\n"
        "GPU rental prices are the revenue line of the GPU clouds and the cost line of "
        "everyone training or serving a model. They set the payback period on an "
        "accelerator, and they turn before an earnings call says so: the price of an "
        "NVIDIA H100 hour fell through 2024 and 2025 and rose through 2026, and AWS cut "
        "its H100 instances by 44% on one day in June 2025.\n"
        "\n"
        "AWS, Azure and Oracle sell a GPU inside an instance, so their price per GPU "
        "carries the instance's CPUs and memory. ORTEX solves each provider's own vCPU "
        "and memory rates and prices them out, so the index compares a hyperscaler's GPU-"
        "hour with a GPU cloud's on the same basis. Both figures are served: "
        "``gpu_on_demand_index`` is GPU-only, ``gpu_on_demand_list_index`` is as listed.",
        (
            ("from_date", "query", True, "DateLike", "date", False, None, None, 38),
            ("market", "query", False, "str", "string", False, None, None, 71),
            ("to_date", "query", False, "DateLike", "date", False, None, None, 27),
            ("series", "query", False, "str", "string", False, None, None, 122),
            ("source", "query", False, "str", "string", False, None, None, 216),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("trader", "quant", "developer"),
        (),
        True,
        True,
        ("market", "altdata"),
        "computing_cost",
    ),
    (
        "market_altdata_construction_spending_retrieve",
        "GET",
        "/api/v11/market/altdata/construction_spending/",
        "retail",
        "Construction spending by type of construction.",
        "What is being spent on private construction in the United States each month, by "
        "what is being built, from the Census Bureau's Value of Construction Put in Place"
        " survey: housing, offices, data centers, warehouses, factories, power, health "
        "care and more, in millions of dollars at a seasonally adjusted annual rate.\n"
        "\n"
        "Data centers are a line of their own. The survey separates them from general "
        "office buildings, so the pace of data-center construction is a published monthly"
        " number: ``data_center`` beside ``office_general``, both inside ``office``.\n"
        "\n"
        "It is the only monthly dollar measure of the building cycles that drive "
        "equipment makers, contractors, building-products companies and the utilities "
        "that connect the sites, released about a month after the month ends and before "
        "those companies report the quarter.",
        (
            ("from_date", "query", True, "DateLike", "date", False, None, None, 38),
            ("market", "query", False, "str", "string", False, None, None, 86),
            ("to_date", "query", False, "DateLike", "date", False, None, None, 27),
            ("series", "query", False, "str", "string", False, None, None, 155),
            ("source", "query", False, "str", "string", False, None, None, 173),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("trader", "quant", "developer"),
        (),
        True,
        True,
        ("market", "altdata"),
        "construction_spending",
    ),
    (
        "market_altdata_degree_days_retrieve",
        "GET",
        "/api/v11/market/altdata/degree_days/",
        "retail",
        "US heating and cooling degree days by state and census region.",
        "How much heating and cooling the weather called for across the United States, "
        "every week and every month, from NOAA's Climate Prediction Center: heating and "
        "cooling degree days for each state, each of the nine census regions and the "
        "nation, weighted by where people live, with how far each was from normal and "
        "from a year earlier.\n"
        "\n"
        "Weather is the largest swing factor in a utility's or a gas distributor's "
        "quarter, and a week 40 heating degree days colder than normal is more gas burned"
        " and more power sold than the same week in an average year. The weekly summary "
        "appears the Monday after the week ends, so the quarter's weather is known before"
        " the quarter is.\n"
        "\n"
        "Weather rather than an activity index, which is why it is its own dataset rather"
        " than part of economic_output: a customer modelling gas demand asks for degree "
        "days by name.",
        (
            ("from_date", "query", True, "DateLike", "date", False, None, None, 38),
            ("market", "query", False, "str", "string", False, None, None, 86),
            ("to_date", "query", False, "DateLike", "date", False, None, None, 27),
            ("series", "query", False, "str", "string", False, None, None, 123),
            ("source", "query", False, "str", "string", False, None, None, 207),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("trader", "quant", "developer"),
        (),
        True,
        True,
        ("market", "altdata"),
        "degree_days",
    ),
    (
        "market_altdata_drug_prices_retrieve",
        "GET",
        "/api/v11/market/altdata/drug_prices/",
        "retail",
        "US generic drug price index.",
        "A weekly index of what US pharmacies pay for generic medicines, built by ORTEX "
        "from every generic product in the National Average Drug Acquisition Cost survey "
        "the Centers for Medicare & Medicaid Services publish: the chained index level, "
        "its week-on-week change, the median change across all manufacturers, how many "
        "prices rose and fell, and how brand prices moved alongside.\n"
        "\n"
        "This is the benchmark for generic price deflation. The US generic market "
        "typically loses a few percent a year; a flattening or rising index means "
        "shortages, exits and supplier consolidation are handing manufacturers pricing "
        "back, and that shows here before it reaches company guidance.\n"
        "\n"
        "The per-manufacturer readings from the same survey are served by the per-"
        "instrument drug_prices endpoint, so a company's own median change can be set "
        "against this index for the same week.",
        (
            ("from_date", "query", True, "DateLike", "date", False, None, None, 38),
            ("market", "query", False, "str", "string", False, None, None, 86),
            ("to_date", "query", False, "DateLike", "date", False, None, None, 27),
            ("series", "query", False, "str", "string", False, None, None, 121),
            ("source", "query", False, "str", "string", False, None, None, 180),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("trader", "quant", "developer"),
        (),
        True,
        True,
        ("market", "altdata"),
        "drug_prices",
    ),
    (
        "market_altdata_economic_output_retrieve",
        "GET",
        "/api/v11/market/altdata/economic_output/",
        "retail",
        "Economic output and retail sales.",
        "Industrial production for the euro area, the EU and seven member states, "
        "alongside the UK's monthly GDP index, manufacturing output and retail sales "
        "volume. The activity side of the macro picture, on the same row shape as the "
        "labour and inflation datasets.\n"
        "\n"
        "Industrial production is the series that tells you whether a manufacturer's "
        "order book is a company story or a cycle story, and the UK's monthly GDP index "
        "is one of the few genuinely monthly GDP measures any statistics office "
        "publishes.\n"
        "\n"
        "Retail sales volume is included because it is the demand-side counterpart: "
        "volumes rather than values, so it is not flattered by the inflation dataset next"
        " door.",
        (
            ("from_date", "query", True, "DateLike", "date", False, None, None, 38),
            ("market", "query", False, "str", "string", False, None, None, 69),
            ("to_date", "query", False, "DateLike", "date", False, None, None, 27),
            ("series", "query", False, "str", "string", False, None, None, 126),
            ("source", "query", False, "str", "string", False, None, None, 194),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("trader", "quant", "developer"),
        (),
        True,
        True,
        ("market", "altdata"),
        "economic_output",
    ),
    (
        "market_altdata_electricity_sales_retrieve",
        "GET",
        "/api/v11/market/altdata/electricity_sales/",
        "retail",
        "Retail electricity sales, customers and prices by US state.",
        "Retail electricity sold in each US state each month, with customer counts and "
        "the average price, for commercial, residential and industrial customers and in "
        "total, from the Energy Information Administration's monthly Form EIA-861M.\n"
        "\n"
        "Commercial sales by state are the closest thing to a monthly read on data-center"
        " load: a data center is a commercial customer, so a state whose commercial "
        "megawatt-hours are growing faster than its commercial customer count is adding "
        "large load. Virginia, Texas, Arizona, Georgia and Ohio are where that shows "
        "first, and it shows here about eight weeks after the month.\n"
        "\n"
        "The state figures are EIA's estimates for every seller in the state, not only "
        "the utilities it samples, so they are the denominator for a utility's share of "
        "its state and the load picture for the power producers that sell into it.",
        (
            ("from_date", "query", True, "DateLike", "date", False, None, None, 38),
            ("market", "query", False, "str", "string", False, None, None, 86),
            ("to_date", "query", False, "DateLike", "date", False, None, None, 27),
            ("series", "query", False, "str", "string", False, None, None, 105),
            ("source", "query", False, "str", "string", False, None, None, 190),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("trader", "quant", "developer"),
        (),
        True,
        True,
        ("market", "altdata"),
        "electricity_sales",
    ),
    (
        "market_altdata_freight_capacity_retrieve",
        "GET",
        "/api/v11/market/altdata/freight_capacity/",
        "retail",
        "US trucking capacity.",
        "US trucking capacity, monthly: how many motor carriers are active, how many went"
        " inactive, and the net change - from the Federal Motor Carrier Safety "
        "Administration's own registration data.\n"
        "\n"
        "Truckload is a capacity-cycle business, and capacity is exactly what this "
        "counts. Carriers leaving the market in size is the leading indicator of the rate"
        " cycle turning up; a surge of new registrations is the opposite. The listed "
        "truckers report the consequence a quarter or two later.\n"
        "\n"
        "Net carrier change is one of the cleanest sector-level signals in the alt-data "
        "catalogue, and it is a public registration file nobody had bothered to turn into"
        " a time series.",
        (
            ("from_date", "query", True, "DateLike", "date", False, None, None, 38),
            ("market", "query", False, "str", "string", False, None, None, 86),
            ("to_date", "query", False, "DateLike", "date", False, None, None, 27),
            ("series", "query", False, "str", "string", False, None, None, 100),
            ("source", "query", False, "str", "string", False, None, None, 198),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("trader", "quant", "developer"),
        (),
        True,
        True,
        ("market", "altdata"),
        "freight_capacity",
    ),
    (
        "market_altdata_futures_positioning_retrieve",
        "GET",
        "/api/v11/market/altdata/futures_positioning/",
        "retail",
        "Futures positioning by trader class (CFTC Commitments of Traders).",
        "The CFTC's Commitments of Traders: how many futures contracts each class of "
        "trader holds long and short in every US futures market, as of each Tuesday. "
        "Speculators and hedgers in the legacy report; producers, swap dealers and "
        "managed money in physical commodities; dealers, asset managers and leveraged "
        "funds in equity-index, rate and currency futures.\n"
        "\n"
        "It is the standard weekly read on positioning. A record net long among leveraged"
        " funds or managed money is a crowded trade, and the week it starts to shrink is "
        "usually the week the price turns. Equity-index and Treasury futures positioning "
        "says how funds are leaning before any 13F does.\n"
        "\n"
        "Each row is one futures market, identified by its CFTC contract market code "
        "(``13874A`` is the E-mini S&P 500, ``067651`` WTI crude, ``088691`` gold), with "
        "the market's name as the CFTC printed it that week.",
        (
            ("from_date", "query", True, "DateLike", "date", False, None, None, 38),
            ("market", "query", False, "str", "string", False, None, None, 86),
            ("to_date", "query", False, "DateLike", "date", False, None, None, 27),
            ("series", "query", False, "str", "string", False, None, None, 140),
            ("source", "query", False, "str", "string", False, None, None, 176),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("trader", "quant", "developer"),
        (),
        True,
        True,
        ("market", "altdata"),
        "futures_positioning",
    ),
    (
        "market_altdata_gaming_revenue_retrieve",
        "GET",
        "/api/v11/market/altdata/gaming_revenue/",
        "retail",
        "Macau gross gaming revenue and US state gaming totals.",
        "What whole gaming markets took from players, as their regulators print it, with "
        "no operator dimension: Macau's gross gaming revenue from the DICJ, and the "
        "statewide totals four US regulators publish for New Jersey, Pennsylvania, New "
        "York and Nevada.\n"
        "\n"
        "Macau: the monthly total from games of fortune with its year-on-year change, and"
        " the quarterly split by game type, VIP baccarat, mass-market baccarat, slot "
        "machines and the rest. It is one of very few numbers a regulator releases before"
        " any operator does, on the first working day after the month ends, and six "
        "listed concessionaires report against it: Sands China, Galaxy Entertainment, "
        "Wynn Macau, MGM China, Melco and SJM. The print itself is the event.\n"
        "\n"
        "United States: New Jersey's casino, online casino and sportsbook revenue, "
        "Pennsylvania's sports wagering and online casino totals, New York's weekly "
        "mobile sports handle and revenue, and Nevada's monthly gaming win statewide and "
        "for the Las Vegas Strip, downtown, the Boulder Strip and the two largest "
        "counties. Each series names its own market (``MO``, ``US-NJ``, ``US-PA``, ``US-"
        "NY``, ``US-NV``), so select one; they are never added together.",
        (
            ("from_date", "query", True, "DateLike", "date", False, None, None, 38),
            ("market", "query", False, "str", "string", False, None, None, 77),
            ("to_date", "query", False, "DateLike", "date", False, None, None, 27),
            ("series", "query", False, "str", "string", False, None, None, 137),
            ("source", "query", False, "str", "string", False, None, None, 233),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("trader", "quant", "developer"),
        (),
        True,
        True,
        ("market", "altdata"),
        "gaming_revenue",
    ),
    (
        "market_altdata_healthcare_enrollment_retrieve",
        "GET",
        "/api/v11/market/altdata/healthcare_enrollment/",
        "retail",
        "Medicare enrollment.",
        "Medicare enrolment in the United States, monthly: total beneficiaries, Medicare "
        "Advantage beneficiaries, and the share of the programme that Advantage plans "
        "have taken.\n"
        "\n"
        "Medicare Advantage penetration is the structural story behind every US managed-"
        "care name. The share moving is the addressable market moving, and it is "
        "published by CMS on a monthly clock with more than a decade of history - well "
        "before any insurer discusses membership on a call.\n"
        "\n"
        "Read it as the size and shape of the pool the listed insurers compete for.",
        (
            ("from_date", "query", True, "DateLike", "date", False, None, None, 38),
            ("market", "query", False, "str", "string", False, None, None, 86),
            ("to_date", "query", False, "DateLike", "date", False, None, None, 27),
            ("series", "query", False, "str", "string", False, None, None, 132),
            ("source", "query", False, "str", "string", False, None, None, 179),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("trader", "quant", "developer"),
        (),
        True,
        True,
        ("market", "altdata"),
        "healthcare_enrollment",
    ),
    (
        "market_altdata_inflation_retrieve",
        "GET",
        "/api/v11/market/altdata/inflation/",
        "retail",
        "Consumer price inflation.",
        "Consumer price inflation across twelve markets on one endpoint: US CPI-U "
        "headline and core, both as an index and as the annual rate; UK CPI and CPIH; "
        "euro-area, EU and seven member-state HICP; and the Canadian CPI - each exactly "
        "as its own statistics office states it.\n"
        "\n"
        "These are the prints that move rates, and therefore everything priced off them. "
        "Having them in one shape, with the publication date attached to every reading, "
        "is what makes them usable in a model rather than in a chart: the annual rate for"
        " July is published in August, and a series keyed on the reference month reads it"
        " a fortnight before it existed.\n"
        "\n"
        "Headline and core are both served for the US, so the measure central banks "
        "actually watch does not have to be derived.",
        (
            ("from_date", "query", True, "DateLike", "date", False, None, None, 38),
            ("market", "query", False, "str", "string", False, None, None, 65),
            ("to_date", "query", False, "DateLike", "date", False, None, None, 27),
            ("series", "query", False, "str", "string", False, None, None, 111),
            ("source", "query", False, "str", "string", False, None, None, 166),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("trader", "quant", "developer"),
        (),
        True,
        True,
        ("market", "altdata"),
        "inflation",
    ),
    (
        "market_altdata_labor_market_retrieve",
        "GET",
        "/api/v11/market/altdata/labor_market/",
        "retail",
        "Labor market.",
        "The labour-market prints markets actually trade: US non-farm payrolls, the "
        "unemployment rate, participation, average hourly earnings and job openings from "
        "the Bureau of Labor Statistics; weekly initial and continued jobless claims from"
        " the Department of Labor; the UK rate, employment rate, vacancies, claimant "
        "count and earnings growth from the ONS; Canadian employment and labour force "
        "from Statistics Canada; and unemployment for the euro area, the EU and seven "
        "member states from Eurostat.\n"
        "\n"
        "One endpoint, one row shape, twelve markets. The alternative is a different "
        "portal, a different vintage convention and a different release calendar for each"
        " statistical office - which is why most people end up paying for this and then "
        "re-deriving it anyway.\n"
        "\n"
        "Weekly claims are here alongside the monthly prints because they are the "
        "highest-frequency read on US labour there is: a 5-day lag against roughly 7 days"
        " for payrolls and 36 for job openings.",
        (
            ("from_date", "query", True, "DateLike", "date", False, None, None, 38),
            ("market", "query", False, "str", "string", False, None, None, 65),
            ("to_date", "query", False, "DateLike", "date", False, None, None, 27),
            ("series", "query", False, "str", "string", False, None, None, 138),
            ("source", "query", False, "str", "string", False, None, None, 167),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("trader", "quant", "developer"),
        (),
        True,
        True,
        ("market", "altdata"),
        "labor_market",
    ),
    (
        "market_altdata_layoff_notices_retrieve",
        "GET",
        "/api/v11/market/altdata/layoff_notices/",
        "retail",
        "WARN Act layoff notices by state.",
        "Monthly totals of the WARN Act mass-layoff and plant-closure notices filed with "
        "each covered US state, and the employees those notices name.\n"
        "\n"
        "Employers must notify the state at least 60 days before the cuts, so a state's "
        "notice count moves ahead of its initial unemployment claims. The per-employer "
        "notices behind these totals are served by the per-instrument layoff_notices "
        "endpoint.",
        (
            ("from_date", "query", True, "DateLike", "date", False, None, None, 38),
            ("market", "query", False, "str", "string", False, None, None, 86),
            ("to_date", "query", False, "DateLike", "date", False, None, None, 27),
            ("series", "query", False, "str", "string", False, None, None, 163),
            ("source", "query", False, "str", "string", False, None, None, 238),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("trader", "quant", "developer"),
        (),
        True,
        True,
        ("market", "altdata"),
        "layoff_notices",
    ),
    (
        "market_altdata_livestock_disease_retrieve",
        "GET",
        "/api/v11/market/altdata/livestock_disease/",
        "retail",
        "Confirmed bird flu detections in US poultry flocks.",
        "Confirmed detections of highly pathogenic avian influenza in US poultry flocks, "
        "from the USDA's Animal and Plant Health Inspection Service: flocks and birds "
        "affected per day, with the birds split into table-egg layers, broilers and "
        "turkeys, and commercial flocks told apart from backyard ones.\n"
        "\n"
        "A confirmed commercial flock is depopulated whole, so layer losses are a direct "
        "cut to egg supply and have moved wholesale egg prices, and the egg producers, "
        "within days of a large detection.",
        (
            ("from_date", "query", True, "DateLike", "date", False, None, None, 38),
            ("market", "query", False, "str", "string", False, None, None, 86),
            ("to_date", "query", False, "DateLike", "date", False, None, None, 27),
            ("series", "query", False, "str", "string", False, None, None, 109),
            ("source", "query", False, "str", "string", False, None, None, 236),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("trader", "quant", "developer"),
        (),
        True,
        True,
        ("market", "altdata"),
        "livestock_disease",
    ),
    (
        "market_altdata_llm_token_prices_retrieve",
        "GET",
        "/api/v11/market/altdata/llm_token_prices/",
        "retail",
        "LLM token prices, full list, and the ORTEX token price index.",
        "What large language models charge per million tokens, and ORTEX's index of how "
        "those prices are changing. Input and output list prices for every priced text "
        "model on OpenRouter's public model list, with its cached-input price and context"
        " window; the median, the cheapest and the model count per model author and per "
        "price tier; and the model owners' own list prices from LiteLLM's open price "
        "file.\n"
        "\n"
        "The ORTEX LLM token price index combines the two lists into one like-for-like "
        "figure. Each model in each list is a constituent, priced as three parts input to"
        " one part output. The index starts at 100 and moves by the average change in "
        "each constituent's price against its own previous price, so a model being "
        "launched or retired cannot move it. Constituents count equally within a list and"
        " the two lists count equally. It is equal-weighted, not weighted by usage. The "
        "all-models index and each tier's index start at 100 on their own first day, so "
        "compare their changes, not their levels.\n"
        "\n"
        "Token prices are the revenue side of the AI build-out. They are set by a handful"
        " of labs, most of them private, which is why this is the full list and is "
        "market-level: the entity is a model, an author or a tier, not a listing. The "
        "per-instrument llm_token_prices endpoint serves a listed company's own models "
        "from the same observations.",
        (
            ("from_date", "query", True, "DateLike", "date", False, None, None, 38),
            ("market", "query", False, "str", "string", False, None, None, 71),
            ("to_date", "query", False, "DateLike", "date", False, None, None, 27),
            ("series", "query", False, "str", "string", False, None, None, 153),
            ("source", "query", False, "str", "string", False, None, None, 218),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("trader", "quant", "developer"),
        (),
        True,
        True,
        ("market", "altdata"),
        "llm_token_prices",
    ),
    (
        "market_altdata_llm_token_volume_retrieve",
        "GET",
        "/api/v11/market/altdata/llm_token_volume/",
        "retail",
        "LLM token volume by model, full list.",
        "How many tokens pass through OpenRouter each day, per model: the fifty most-used"
        " public models, one row for every other model together, the sum per model author"
        " and the day's total.\n"
        "\n"
        "It is the only public daily count of AI model usage that names the model, and it"
        " is the demand the AI build-out is priced on. A new model's share in its first "
        "weeks is the fastest public read on how a launch landed. This is the full list; "
        "the per-instrument llm_token_volume endpoint serves a listed company's own "
        "models from the same observations.",
        (
            ("from_date", "query", True, "DateLike", "date", False, None, None, 38),
            ("market", "query", False, "str", "string", False, None, None, 71),
            ("to_date", "query", False, "DateLike", "date", False, None, None, 27),
            ("series", "query", False, "str", "string", False, None, None, 157),
            ("source", "query", False, "str", "string", False, None, None, 215),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("trader", "quant", "developer"),
        (),
        True,
        True,
        ("market", "altdata"),
        "llm_token_volume",
    ),
    (
        "market_altdata_policy_rates_retrieve",
        "GET",
        "/api/v11/market/altdata/policy_rates/",
        "retail",
        "Central bank policy rates.",
        "The policy rate of the Federal Reserve, the Bank of England and the Bank of "
        "Canada, day by day: the federal funds target range and the effective rate that "
        "trades inside it, Bank Rate, and the overnight rate target.\n"
        "\n"
        "The policy rate is the first input to every discount rate, every floating-rate "
        "coupon and every bank's net interest margin. Held next to the inflation and "
        "labour datasets, it shows what the central bank did about the figures those "
        "datasets carry.\n"
        "\n"
        "Each rate is the central bank's own published figure, on one row shape across "
        "the three.",
        (
            ("from_date", "query", True, "DateLike", "date", False, None, None, 38),
            ("market", "query", False, "str", "string", False, None, None, 67),
            ("to_date", "query", False, "DateLike", "date", False, None, None, 27),
            ("series", "query", False, "str", "string", False, None, None, 116),
            ("source", "query", False, "str", "string", False, None, None, 174),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("trader", "quant", "developer"),
        (),
        True,
        True,
        ("market", "altdata"),
        "policy_rates",
    ),
    (
        "market_altdata_positioning_gauge_retrieve",
        "GET",
        "/api/v11/market/altdata/positioning_gauge/",
        "retail",
        "ORTEX positioning gauge for US equities.",
        "The ORTEX positioning gauge: one daily number from 0 to 100 for how US equities "
        "are positioned. It is a fear and greed style reading built only on positioning "
        "data ORTEX measures itself: short interest, its change over 20 trading days, how"
        " many stocks are expensive to borrow and the put/call ratio, each taken across "
        "the S&P 500 as it stood that day.\n"
        "\n"
        "Each component is read as the percentile of today's value within its own last "
        "two years and turned so that a higher score always means more bullish "
        "positioning. The gauge is the equal-weighted mean of the component scores; "
        "nothing is fitted or weighted. 0-20 is extreme bearish, 20-40 bearish, 40-60 "
        "neutral, 60-80 bullish and 80-100 extreme bullish.",
        (
            ("from_date", "query", True, "DateLike", "date", False, None, None, 38),
            ("market", "query", False, "str", "string", False, None, None, 86),
            ("to_date", "query", False, "DateLike", "date", False, None, None, 27),
            ("series", "query", False, "str", "string", False, None, None, 119),
            ("source", "query", False, "str", "string", False, None, None, 219),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("trader", "quant", "developer"),
        (),
        True,
        True,
        ("market", "altdata"),
        "positioning_gauge",
    ),
    (
        "market_altdata_private_offerings_retrieve",
        "GET",
        "/api/v11/market/altdata/private_offerings/",
        "retail",
        "US private raises by industry from Form D, Regulation A and crowdfunding notices.",
        "The US private capital market as the SEC sees it: new Form D offering notices "
        "every day and week, the money their issuers set out to raise and had already "
        "raised, by the industry group the issuer states, with Regulation A mini-IPOs and"
        " crowdfunding offerings weekly.\n"
        "\n"
        "A Form D is filed within 15 days of the first sale, which makes these the "
        "earliest public count of venture rounds, fund closes and private company raises,"
        " by sector, well ahead of any survey of private funding.",
        (
            ("from_date", "query", True, "DateLike", "date", False, None, None, 38),
            ("market", "query", False, "str", "string", False, None, None, 86),
            ("to_date", "query", False, "DateLike", "date", False, None, None, 27),
            ("series", "query", False, "str", "string", False, None, None, 118),
            ("source", "query", False, "str", "string", False, None, None, 189),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("trader", "quant", "developer"),
        (),
        True,
        True,
        ("market", "altdata"),
        "private_offerings",
    ),
    (
        "market_altdata_retail_power_prices_retrieve",
        "GET",
        "/api/v11/market/altdata/retail_power_prices/",
        "retail",
        "Retail electricity plan prices by delivery area, and the ORTEX Texas retail power price index.",
        "Texas retail electricity prices as a market: the plan prices in each delivery "
        "area across every provider (``texas_power_to_choose_area``), and the ORTEX Texas"
        " retail power price index (``ortex_texas_retail_power_index``), what a 12-month "
        "fixed-rate plan costs a new household customer per delivery area and for the "
        "state. Both are computed daily from every offer on the state regulator's "
        "comparison site.\n"
        "\n"
        "The index has two series for two questions. ``fixed_12m_median_price`` says what"
        " power costs today: the median across providers, each provider counted once per "
        "area. ``fixed_12m_matched_index`` says how prices have changed: a like-for-like "
        "index, 100 on ORTEX's first capture, that moves by the geometric mean of each "
        "provider's price over its own previous price, so a provider joining or leaving "
        "the site cannot move it.\n"
        "\n"
        "``list_to_realized_ratio`` sets the Texas median against the average residential"
        " price Texans actually paid, from EIA's monthly Form 861M: above one, new-"
        "customer offers cost more than the average bill.",
        (
            ("from_date", "query", True, "DateLike", "date", False, None, None, 38),
            ("market", "query", False, "str", "string", False, None, None, 84),
            ("to_date", "query", False, "DateLike", "date", False, None, None, 27),
            ("series", "query", False, "str", "string", False, None, None, 91),
            ("source", "query", False, "str", "string", False, None, None, 228),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("trader", "quant", "developer"),
        (),
        True,
        True,
        ("market", "altdata"),
        "retail_power_prices",
    ),
    (
        "market_altdata_shipping_traffic_retrieve",
        "GET",
        "/api/v11/market/altdata/shipping_traffic/",
        "retail",
        "Ship traffic through maritime chokepoints and ports, and the ORTEX chokepoint index.",
        "Ships passing the world's maritime chokepoints and calling at its larger ports "
        "each day, from IMF PortWatch's satellite vessel tracking: transits of Suez, "
        "Panama, Hormuz, Bab el-Mandeb, Malacca and 23 other straits by vessel type with "
        "the capacity of the ships, and port calls by vessel type with estimated import "
        "and export tonnes.\n"
        "\n"
        "With them, the ORTEX chokepoint transit index: one number a day for traffic "
        "through all 28 chokepoints, and one each for container ships and tankers, with "
        "2019 as 100. It is a read on world seaborne trade weeks ahead of port authority "
        "and customs statistics.",
        (
            ("from_date", "query", True, "DateLike", "date", False, None, None, 38),
            ("market", "query", False, "str", "string", False, None, None, 71),
            ("to_date", "query", False, "DateLike", "date", False, None, None, 27),
            ("series", "query", False, "str", "string", False, None, None, 103),
            ("source", "query", False, "str", "string", False, None, None, 202),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("trader", "quant", "developer"),
        (),
        True,
        True,
        ("market", "altdata"),
        "shipping_traffic",
    ),
    (
        "market_altdata_solar_interconnections_retrieve",
        "GET",
        "/api/v11/market/altdata/solar_interconnections/",
        "retail",
        "Solar and storage interconnections, California state totals.",
        "How many rooftop solar and storage systems were connected to the grid in "
        "California each month, and how much solar and storage capacity, in total across "
        "Pacific Gas and Electric, Southern California Edison and San Diego Gas & "
        "Electric, counted from their project-level interconnection records.\n"
        "\n"
        "These are the denominators for the per-company route: a maker's or installer's "
        "systems over ``state_systems`` is its share of the month. They also carry the "
        "one storage reading the records support, the number of sites with storage and "
        "their capacity.",
        (
            ("from_date", "query", True, "DateLike", "date", False, None, None, 38),
            ("market", "query", False, "str", "string", False, None, None, 81),
            ("to_date", "query", False, "DateLike", "date", False, None, None, 27),
            ("series", "query", False, "str", "string", False, None, None, 150),
            ("source", "query", False, "str", "string", False, None, None, 170),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("trader", "quant", "developer"),
        (),
        True,
        True,
        ("market", "altdata"),
        "solar_interconnections",
    ),
    (
        "market_altdata_trade_flows_retrieve",
        "GET",
        "/api/v11/market/altdata/trade_flows/",
        "retail",
        "Export orders and trade flows.",
        "Taiwan's export orders as the Ministry of Economic Affairs publishes them: the "
        "orders Taiwanese companies booked in the month, in total and from the United "
        "States, Japan, China and Hong Kong, ASEAN and Europe, and for electronic "
        "products, information and communication products, optical instruments and basic "
        "metals. And, under the market ``NL``, what the Netherlands exports each month by"
        " destination country of chip-making machines (the customs code ASML's "
        "lithography systems ship under), servers and large power transformers, from "
        "Eurostat's Comext trade database.\n"
        "\n"
        "An order is booked before anything ships, and much of it is filled from "
        "factories in China and South-East Asia. That makes the series one to three "
        "months ahead of the revenue of the companies that assemble and supply for Apple,"
        " the server makers and the chip designers.",
        (
            ("from_date", "query", True, "DateLike", "date", False, None, None, 38),
            ("market", "query", False, "str", "string", False, None, None, 78),
            ("to_date", "query", False, "DateLike", "date", False, None, None, 27),
            ("series", "query", False, "str", "string", False, None, None, 115),
            ("source", "query", False, "str", "string", False, None, None, 224),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("trader", "quant", "developer"),
        (),
        True,
        True,
        ("market", "altdata"),
        "trade_flows",
    ),
    (
        "market_altdata_treasury_cash_retrieve",
        "GET",
        "/api/v11/market/altdata/treasury_cash/",
        "retail",
        "US Treasury daily cash and tax receipts.",
        "The US Daily Treasury Statement from the Bureau of the Fiscal Service: the "
        "Treasury General Account closing balance, the gross deposits and withdrawals "
        "behind it, and the income and employment taxes employers withheld and remitted "
        "each day, with a twenty-day total.\n"
        "\n"
        "Withheld taxes are the closest thing to a daily payroll print: what employers "
        "actually paid, three to four weeks before the month's jobs report. The TGA "
        "balance is the mechanical driver of bank reserves and of how many bills Treasury"
        " has to issue, which is why every money-market and liquidity argument tracks it."
        "\n"
        "\n"
        "It is the highest-cadence macro series in the alt-data catalog, public domain, "
        "published at 16:00 New York on the next business day.",
        (
            ("from_date", "query", True, "DateLike", "date", False, None, None, 38),
            ("market", "query", False, "str", "string", False, None, None, 86),
            ("to_date", "query", False, "DateLike", "date", False, None, None, 27),
            ("series", "query", False, "str", "string", False, None, None, 152),
            ("source", "query", False, "str", "string", False, None, None, 197),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("trader", "quant", "developer"),
        (),
        True,
        True,
        ("market", "altdata"),
        "treasury_cash",
    ),
    (
        "market_altdata_vehicle_registrations_retrieve",
        "GET",
        "/api/v11/market/altdata/vehicle_registrations/",
        "retail",
        "National vehicle sales and registered fleet.",
        "The national and state totals that manufacturer volumes are a share of: new-"
        "vehicle sales for the markets whose statistical office publishes a headline "
        "figure with no manufacturer breakdown, and the US registered fleet by state, by "
        "vehicle class and by fuel.\n"
        "\n"
        "A manufacturer's registrations rising 4% means one thing in a market up 10% and "
        "the opposite in a market down 6%. This endpoint is what turns a volume series "
        "into a share series. For the US it also answers the electric-vehicle question "
        "the per-make data cannot: how many battery-electric and plug-in hybrid vehicles "
        "are actually on the road in a state, and how fast first-time electric "
        "registrations are growing against all fuels.\n"
        "\n"
        "Statistics Canada splits its sales total by vehicle type, so an EV mix can be "
        "read off directly. The Federal Highway Administration's table MV-1 is the long "
        "view: every state's registered automobiles, trucks, buses and motorcycles, "
        "annually since 1900.",
        (
            ("from_date", "query", True, "DateLike", "date", False, None, None, 38),
            ("market", "query", False, "str", "string", False, None, None, 66),
            ("to_date", "query", False, "DateLike", "date", False, None, None, 27),
            ("series", "query", False, "str", "string", False, None, None, 161),
            ("source", "query", False, "str", "string", False, None, None, 223),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("trader", "quant", "developer"),
        (),
        True,
        True,
        ("market", "altdata"),
        "vehicle_registrations",
    ),
    (
        "market_altdata_visitor_arrivals_retrieve",
        "GET",
        "/api/v11/market/altdata/visitor_arrivals/",
        "retail",
        "Visitor arrivals.",
        "Government counts of who crossed the border: Hong Kong's daily arrivals at every"
        " land, sea and air control point, from the Immigration Department, and "
        "Singapore's monthly visitor arrivals by place of residence, from the Singapore "
        "Tourism Board.\n"
        "\n"
        "Hong Kong's file is the fastest read on Chinese outbound travel any government "
        "publishes, yesterday's number on the site today: Mainland visitor arrivals for "
        "Hong Kong retail, jewelry and hotels, and arrivals through the two Macau "
        "gateways. Singapore's table front-runs Marina Bay Sands' and Resorts World "
        "Sentosa's visitation, the airline and the hotel trusts, split by the source "
        "markets that move it.\n"
        "\n"
        "Neither names a company, which is why this is a market-level dataset: it is the "
        "demand the listed operators report against.",
        (
            ("from_date", "query", True, "DateLike", "date", False, None, None, 38),
            ("market", "query", False, "str", "string", False, None, None, 72),
            ("to_date", "query", False, "DateLike", "date", False, None, None, 27),
            ("series", "query", False, "str", "string", False, None, None, 133),
            ("source", "query", False, "str", "string", False, None, None, 200),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("trader", "quant", "developer"),
        (),
        True,
        True,
        ("market", "altdata"),
        "visitor_arrivals",
    ),
    (
        "market_macro_events_retrieve",
        "GET",
        "/api/v11/market/events/macro_events/",
        "retail",
        "Macro Events.",
        "The macroeconomic calendar: scheduled and released economic indicators - GDP, "
        "inflation, employment, central-bank decisions and more - with the actual print, "
        "the consensus expectation, the surprise versus that expectation and the previous"
        " value.\n"
        "\n"
        "Each row describes a country's release, not a company, so a request needs no "
        "instrument: narrow it with country, or omit country for every country covered.",
        (
            ("from_date", "query", True, "DateLike", "date", False, None, None, 38),
            ("country", "query", False, "str", "string", False, None, None, 47),
            ("to_date", "query", False, "DateLike", "date", False, None, None, 27),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("trader", "quant", "developer"),
        (),
        True,
        True,
        ("market", "events"),
        "macro_events",
    ),
    (
        "reference_altdata_catalog_retrieve",
        "GET",
        "/api/v11/reference/altdata/catalog/",
        "retail",
        "Alt Data catalog.",
        "Every alternative-data series ORTEX publishes, with its cadence, unit and how "
        "far ahead of the reported figure it typically arrives.\n"
        "\n"
        "Start here. The ``seriesSlug`` values this returns are what the observations and"
        " signals endpoints take as their ``series`` parameter.",
        (
            ("theme", "query", False, "str", "string", False, None, None, 57),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("trader", "quant", "developer"),
        (),
        True,
        True,
        ("reference", "altdata"),
        "catalog",
    ),
    (
        "reference_dividends_index_points_retrieve",
        "GET",
        "/api/v11/reference/dividends/index_points/",
        "retail",
        "Index dividend points.",
        "ORTEX index dividend points: the dividends the constituents of the main equity "
        "indices pay in a year, in index points, the unit the listed dividend futures "
        "trade in. One row per index and year: last year (closed), this year and next "
        "year.\n"
        "\n"
        "Each constituent's regular cash dividends with an ex-date in the period are "
        "counted at its index weight: a dividend D on a stock with weight w and price P "
        "adds w x L x D / P points, L being the index level, all on the date of the "
        "weights. Constituents and weights come from the index's tracker fund holdings, "
        "refreshed quarterly. Paid and declared dividends count at their amounts; the "
        "rest of the year is the ORTEX dividend forecast, with a range from its p10 to "
        "its p90.",
        (
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("trader", "quant", "developer"),
        (),
        True,
        True,
        ("reference", "dividends"),
        "index_points",
    ),
    (
        "reference_dividends_scorecard_retrieve",
        "GET",
        "/api/v11/reference/dividends/scorecard/",
        "retail",
        "Dividend forecast scorecard.",
        "The ORTEX dividend forecast scorecard: how accurate our dividend forecasts have "
        "been, by region, payment frequency and horizon. It is the same table the ORTEX "
        "Dividends pages publish.\n"
        "\n"
        "Every figure is computed from frozen forecasts, each dated before the company "
        "declared, compared with what it then declared. Frozen forecasts are never "
        "revised, so a published forecast cannot be improved after the fact; replayed "
        "forecasts, rebuilt afterwards for the years before the forecast service, are "
        "counted too (see Published and replayed forecasts). A forecast is matched to the"
        " first regular declaration for the same listing whose ex-date is within 31 days "
        "of the forecast ex-date and which was announced after the forecast was made; an "
        "event with nothing declared 60 days after its expected declaration date counts "
        "as an omission. Special payments are not scored.",
        (
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("trader", "quant", "developer"),
        (),
        True,
        True,
        ("reference", "dividends"),
        "scorecard",
    ),
    (
        "reference_exchanges_list_retrieve",
        "GET",
        "/api/v11/reference/exchanges/list/",
        "retail",
        "Exchanges.",
        "Every exchange ORTEX covers, with the symbol and MIC code you use to identify it"
        " in the rest of the API. Start here when you are building a request and need to "
        "know how to name a venue.\n"
        "\n"
        "Only exchanges with at least one active instrument are listed, so every entry is"
        " one you can actually query.",
        (
            ("country", "query", False, "str", "string", False, None, None, 47),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("trader", "quant", "developer"),
        (),
        True,
        True,
        ("reference", "exchanges"),
        "list",
    ),
    (
        "reference_indices_list_retrieve",
        "GET",
        "/api/v11/reference/indices/list/",
        "retail",
        "Indices.",
        "Every market index you can use as a stock set on the bulk endpoints, with the "
        "identifier you pass as their index parameter. Start here when you want a whole "
        "index in one call and need to know how to name it.\n"
        "\n"
        "Only indices that resolve to a constituent list today are listed, so every entry"
        " is one you can actually query.",
        (
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("trader", "quant", "developer"),
        (),
        True,
        True,
        ("reference", "indices"),
        "list",
    ),
    (
        "reference_insiders_coverage_retrieve",
        "GET",
        "/api/v11/reference/insiders/coverage/",
        "retail",
        "Insider Coverage.",
        "What each official insider source publishes and how much of it ORTEX holds - the"
        " profile to read before comparing two markets, because they do not report the "
        "same things.\n"
        "\n"
        "One row per source. The shares are measured on the last twelve months of rows, "
        "so they describe the market as it is now rather than the whole archive.\n"
        "\n"
        "The 2iQ history appears as one source per market (2iq_<country>, publisher 2iQ, "
        "provenance licensed, served raw because ORTEX owns it). Its cadence says the "
        "feed has ended and its last date is where that market's 2iQ coverage stops; for "
        "a market with no venue row, that is where ORTEX's coverage of it stops.",
        (
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("trader", "quant", "developer"),
        (),
        True,
        True,
        ("reference", "insiders"),
        "coverage",
    ),
    (
        "reference_themes_catalog_retrieve",
        "GET",
        "/api/v11/reference/themes/catalog/",
        "retail",
        "Themes.",
        "Every business theme in the ORTEX taxonomy: the vocabulary behind the company "
        "themes endpoint and the Peers endpoint's source=market set. Use it to learn what"
        " a theme name means, how many companies carry it, and how large the peer "
        "universes built from it are.\n"
        "\n"
        "Themes are curated by ORTEX from the business segments companies report. They "
        "cut across GICS: a company with cloud, ai and data_center segments is compared "
        "with peers in all three, whatever its industry code.",
        (
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("trader", "quant", "developer"),
        (),
        True,
        True,
        ("reference", "themes"),
        "catalog",
    ),
    (
        "stock_activist_filings_retrieve",
        "GET",
        "/api/v11/stock/{namespace}/{identifier}/activist/filings/",
        "retail",
        "Activist Filings for a Stock.",
        "Schedule 13D and 13G filings (and their amendments) whose subject is the company"
        " behind one listing, newest first: who crossed 5% of a share class, with what "
        "stake and intent. Every listing of the company answers with the same filings.",
        (
            ("namespace", "path", True, "str", "string", False, None, None, 281),
            ("identifier", "path", True, "str", "string", False, None, None, 277),
            ("from_date", "query", True, "DateLike", "date", False, None, None, 39),
            ("to_date", "query", False, "DateLike", "date", False, None, None, 27),
            ("filing_type", "query", False, "str", "string", False, None, None, 255),
            ("filer_name", "query", False, "str", "string", False, None, None, 12),
            ("filer_kind", "query", False, "str", "string", False, None, None, 0),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("trader", "quant", "developer"),
        (),
        True,
        True,
        ("stock", ("namespace", "identifier"), "activist"),
        "filings",
    ),
    (
        "stock_altdata_ai_compute_capacity_retrieve",
        "GET",
        "/api/v11/stock/{namespace}/{identifier}/altdata/ai_compute_capacity/",
        "retail",
        "AI compute capacity of a listed company: chip sales, clusters and data centers.",
        "The per-company view of Epoch AI's compute estimates: the AI chips a listed "
        "designer sells per quarter, and the GPU clusters and AI data centers a listed "
        "company owns, in units, megawatts, dollars and H100 equivalents.\n"
        "\n"
        "A row belongs to a company only where Epoch names it as the designer or the sole"
        " owner. A data center whose owner Epoch marks as likely or speculative, a "
        "cluster with joint owners, and everything owned by an unlisted company or a "
        "public laboratory belong to no listing.\n"
        "\n"
        "These are the same observations as in the full list, served by the market-level "
        "ai_compute_capacity endpoint, which also carries every unlisted owner and the "
        "all-owners total.",
        (
            ("namespace", "path", True, "str", "string", False, None, None, 281),
            ("identifier", "path", True, "str", "string", False, None, None, 277),
            ("from_date", "query", True, "DateLike", "date", False, None, None, 39),
            ("market", "query", False, "str", "string", False, None, None, 71),
            ("to_date", "query", False, "DateLike", "date", False, None, None, 27),
            ("series", "query", False, "str", "string", False, None, None, 102),
            ("source", "query", False, "str", "string", False, None, None, 192),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("trader", "quant", "developer"),
        (),
        True,
        True,
        ("stock", ("namespace", "identifier"), "altdata"),
        "ai_compute_capacity",
    ),
    (
        "stock_altdata_air_traffic_retrieve",
        "GET",
        "/api/v11/stock/{namespace}/{identifier}/altdata/air_traffic/",
        "retail",
        "Airline and airport traffic.",
        "Airline and airport traffic from the aviation authorities that collect it, in "
        "thirteen markets: passengers, capacity, load-factor inputs, cargo, fuel and "
        "punctuality per airline, and passengers, movements and freight per airport. The "
        "UK Civil Aviation Authority, Spain's Aena, France's DGAC, Turkey's DHMI, "
        "Eurostat, the US Bureau of Transportation Statistics, Statistics Canada, "
        "Mexico's AFAC, Brazil's ANAC, India's DGCA, Australia's BITRE, Taiwan's Civil "
        "Aeronautics Administration and Peru's Ministry of Transport and Communications.\n"
        "\n"
        "Every airline files these returns with its regulator, and most regulators "
        "publish them long before the airline's quarter is reported. Jet2 publishes no "
        "monthly traffic at all, and the CAA's table is the only monthly read on it. "
        "IndiGo's domestic passengers and seat-kilometres are out about two weeks after "
        "the month; Azul's and GOL's fuel burn is in ANAC's file, which almost no other "
        "regulator publishes. For an airport operator (Aena, TAV Havalimanlari) the "
        "traffic tables are close to the revenue line itself.\n"
        "\n"
        "Request it for one listing and you get every regulator that counts that company,"
        " each row naming its own source and market, so an airline flying into several of"
        " these markets is covered in one call.",
        (
            ("namespace", "path", True, "str", "string", False, None, None, 281),
            ("identifier", "path", True, "str", "string", False, None, None, 277),
            ("from_date", "query", True, "DateLike", "date", False, None, None, 39),
            ("market", "query", False, "str", "string", False, None, None, 60),
            ("to_date", "query", False, "DateLike", "date", False, None, None, 27),
            ("series", "query", False, "str", "string", False, None, None, 88),
            ("source", "query", False, "str", "string", False, None, None, 232),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("trader", "quant", "developer"),
        (),
        True,
        True,
        ("stock", ("namespace", "identifier"), "altdata"),
        "air_traffic",
    ),
    (
        "stock_altdata_alcohol_sales_retrieve",
        "GET",
        "/api/v11/stock/{namespace}/{identifier}/altdata/alcohol_sales/",
        "retail",
        "Restaurant and bar alcohol sales by operator.",
        "What a restaurant or bar operator took in alcohol sales in Texas each month, "
        "from the mixed beverage returns every permit holder files with the Texas "
        "Comptroller: liquor, wine and beer receipts, the locations reporting, and same-"
        "location growth against the year before.\n"
        "\n"
        "Texas is a tenth to a fifth of the restaurants of several listed casual-dining "
        "chains, the returns are due on the 20th of the following month, and every "
        "location is in them. So a chain's Texas same-store alcohol sales for the last "
        "month of a quarter are public about three weeks after the quarter ends, before "
        "the company reports it.\n"
        "\n"
        "A chain files under beverage subsidiaries, often one per brand: Darden files as "
        "Olive Garden, LongHorn, Cheddar's, Yard House and more. Request a listing and "
        "you get ORTEX's sum over every entity mapped to it "
        "(``ortex_texas_chain_alcohol_sales``, the row to read first) and each filing "
        "entity on its own (``texas_mixed_beverage``).",
        (
            ("namespace", "path", True, "str", "string", False, None, None, 281),
            ("identifier", "path", True, "str", "string", False, None, None, 277),
            ("from_date", "query", True, "DateLike", "date", False, None, None, 39),
            ("market", "query", False, "str", "string", False, None, None, 84),
            ("to_date", "query", False, "DateLike", "date", False, None, None, 27),
            ("series", "query", False, "str", "string", False, None, None, 156),
            ("source", "query", False, "str", "string", False, None, None, 220),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("trader", "quant", "developer"),
        (),
        True,
        True,
        ("stock", ("namespace", "identifier"), "altdata"),
        "alcohol_sales",
    ),
    (
        "stock_altdata_autonomous_vehicles_retrieve",
        "GET",
        "/api/v11/stock/{namespace}/{identifier}/altdata/autonomous_vehicles/",
        "retail",
        "Autonomous-vehicle crash reports and driverless trips by company.",
        "How often automated vehicles crash and how much driverless service they provide,"
        " from the three regulators that publish it. The US National Highway Traffic "
        "Safety Administration requires every crash with an automated driving system or a"
        " driver-assistance system in use to be reported, California's Public Utilities "
        "Commission requires every robotaxi permit holder to report its trips and miles, "
        "and California's Department of Motor Vehicles requires every manufacturer "
        "testing on its roads to report its autonomous miles.\n"
        "\n"
        "Robotaxi fleets are valued on how fast they scale and whether they can do it "
        "safely, and neither number is in a company's filings. Waymo's California "
        "deployment report shows 1.27 million paid driverless trips in July 2026 and 1.53"
        " million in September; the crash reports for the same months are the other half "
        "of the picture.\n"
        "\n"
        "Request it for Alphabet and you get Waymo, for Amazon Zoox, for General Motors "
        "Cruise and Super Cruise, for Tesla its driver-assistance and robotaxi reports, "
        "each row naming the reporting company.",
        (
            ("namespace", "path", True, "str", "string", False, None, None, 281),
            ("identifier", "path", True, "str", "string", False, None, None, 277),
            ("from_date", "query", True, "DateLike", "date", False, None, None, 39),
            ("market", "query", False, "str", "string", False, None, None, 85),
            ("to_date", "query", False, "DateLike", "date", False, None, None, 27),
            ("series", "query", False, "str", "string", False, None, None, 87),
            ("source", "query", False, "str", "string", False, None, None, 165),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("trader", "quant", "developer"),
        (),
        True,
        True,
        ("stock", ("namespace", "identifier"), "altdata"),
        "autonomous_vehicles",
    ),
    (
        "stock_altdata_bank_fundamentals_retrieve",
        "GET",
        "/api/v11/stock/{namespace}/{identifier}/altdata/bank_fundamentals/",
        "retail",
        "Bank balance sheets, fundamentals and enforcement actions.",
        "Bank balance sheets from the prudential regulators, per institution: quarterly "
        "call reports from every FDIC-insured bank in the United States, and the monthly "
        "returns every Australian deposit-taker files with APRA and every Canadian bank "
        "files with OSFI. Assets, deposits, loans, net income and returns for the US; "
        "housing loans split owner-occupied against investor, credit cards, lending and "
        "household deposits for Australia; insured against uninsured mortgages, personal "
        "and business lending and personal deposits for Canada.\n"
        "\n"
        "For a listed bank, that is the balance sheet ahead of the balance sheet. The US "
        "call report lands about 30 days after quarter end, before the holding company's "
        "earnings release describes the same quarter. The Australian and Canadian majors "
        "report twice a year and quarterly respectively, and their regulators publish the"
        " months in between: mortgage share, deposit growth and the investor lending mix "
        "are public weeks before a results presentation.\n"
        "\n"
        "Institutions map to the listed group that owns them, so a request for one ticker"
        " returns every filing entity ORTEX attributes to it. Read a bank's own book "
        "directly, or read its unlisted competitors' books, which is what tells you "
        "whether a move was idiosyncratic or the whole market.",
        (
            ("namespace", "path", True, "str", "string", False, None, None, 281),
            ("identifier", "path", True, "str", "string", False, None, None, 277),
            ("from_date", "query", True, "DateLike", "date", False, None, None, 39),
            ("market", "query", False, "str", "string", False, None, None, 61),
            ("to_date", "query", False, "DateLike", "date", False, None, None, 27),
            ("series", "query", False, "str", "string", False, None, None, 154),
            ("source", "query", False, "str", "string", False, None, None, 196),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("trader", "quant", "developer"),
        (),
        True,
        True,
        ("stock", ("namespace", "identifier"), "altdata"),
        "bank_fundamentals",
    ),
    (
        "stock_altdata_capital_expenditure_retrieve",
        "GET",
        "/api/v11/stock/{namespace}/{identifier}/altdata/capital_expenditure/",
        "retail",
        "Capital expenditure by company.",
        "Quarterly capital expenditure as filed with the SEC, for the companies building "
        "AI capacity: Microsoft, Alphabet, Amazon, Meta and Oracle, and twelve companies "
        "read beside them (chip makers, GPU clouds, data center operators, and Apple, "
        "Tesla and IBM). Taken from the XBRL facts in each company's 10-Q and 10-K.\n"
        "\n"
        "Cash capital expenditure understates a build-out that is partly leased, so the "
        "dataset also carries the finance lease assets added in the quarter and the two "
        "together - the figure Microsoft reports as capital expenditures including "
        "finance leases - wherever a company tags both.\n"
        "\n"
        "Every quarter is a discrete quarter. Companies file these lines cumulatively "
        "from the start of their fiscal year, and ORTEX differences consecutive year-to-"
        "date totals so that a fourth quarter is not a full year.",
        (
            ("namespace", "path", True, "str", "string", False, None, None, 281),
            ("identifier", "path", True, "str", "string", False, None, None, 277),
            ("from_date", "query", True, "DateLike", "date", False, None, None, 39),
            ("market", "query", False, "str", "string", False, None, None, 86),
            ("to_date", "query", False, "DateLike", "date", False, None, None, 27),
            ("series", "query", False, "str", "string", False, None, None, 98),
            ("source", "query", False, "str", "string", False, None, None, 241),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("trader", "quant", "developer"),
        (),
        True,
        True,
        ("stock", ("namespace", "identifier"), "altdata"),
        "capital_expenditure",
    ),
    (
        "stock_altdata_captive_finance_retrieve",
        "GET",
        "/api/v11/stock/{namespace}/{identifier}/altdata/captive_finance/",
        "retail",
        "Captive finance loan books.",
        "The loan books of the finance companies behind General Motors, Ford, Toyota, "
        "Honda, Caterpillar, Deere, PACCAR and CNH, from the 10-Q and 10-K each finance "
        "arm files with the SEC in its own name because its bonds are registered there.\n"
        "\n"
        "The parent folds its finance arm into one segment line. The arm's own filing "
        "itemises the book: receivables 30 and 60 days past due, write-offs and "
        "recoveries, the provision, how much new lending it bought in the quarter, and "
        "the vehicles and equipment it owns on lease. That is where a carmaker's or an "
        "equipment maker's credit cycle shows first, in public, alongside the parent's "
        "own quarterly report.\n"
        "\n"
        "Each arm maps to its listed parent, so a request for GM returns GM Financial's "
        "book.",
        (
            ("namespace", "path", True, "str", "string", False, None, None, 281),
            ("identifier", "path", True, "str", "string", False, None, None, 277),
            ("from_date", "query", True, "DateLike", "date", False, None, None, 39),
            ("market", "query", False, "str", "string", False, None, None, 86),
            ("to_date", "query", False, "DateLike", "date", False, None, None, 27),
            ("series", "query", False, "str", "string", False, None, None, 117),
            ("source", "query", False, "str", "string", False, None, None, 172),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("trader", "quant", "developer"),
        (),
        True,
        True,
        ("stock", ("namespace", "identifier"), "altdata"),
        "captive_finance",
    ),
    (
        "stock_altdata_clinical_trials_retrieve",
        "GET",
        "/api/v11/stock/{namespace}/{identifier}/altdata/clinical_trials/",
        "retail",
        "Clinical trial progress.",
        "Clinical trial progress for listed drug developers, taken from the public "
        "registry every sponsor is legally required to keep current. Status changes, "
        "phase, enrolment counts and - the one that moves a stock - the primary "
        "completion date, tracked as the sponsor edits it.\n"
        "\n"
        "A pharmaceutical company does not put out a press release when a trial slips. It"
        " quietly updates the completion date on the registry entry it is obliged to "
        "maintain, and the change is public the same day. The interesting event here is a"
        " date moving, not a trial existing: a primary completion date pushed out by six "
        "months is a readout pushed out by six months, and it is visible long before the "
        "guidance catches up.\n"
        "\n"
        "Trials map to the listed sponsor that runs them, so a request for one ticker "
        "returns every industry-sponsored trial ORTEX saw change for that company, plus "
        "the rolled-up counts of how many of its trials are active and how many are in "
        "phase 3 or later.",
        (
            ("namespace", "path", True, "str", "string", False, None, None, 281),
            ("identifier", "path", True, "str", "string", False, None, None, 277),
            ("from_date", "query", True, "DateLike", "date", False, None, None, 39),
            ("market", "query", False, "str", "string", False, None, None, 71),
            ("to_date", "query", False, "DateLike", "date", False, None, None, 27),
            ("series", "query", False, "str", "string", False, None, None, 158),
            ("source", "query", False, "str", "string", False, None, None, 178),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("trader", "quant", "developer"),
        (),
        True,
        True,
        ("stock", ("namespace", "identifier"), "altdata"),
        "clinical_trials",
    ),
    (
        "stock_altdata_consumer_complaints_retrieve",
        "GET",
        "/api/v11/stock/{namespace}/{identifier}/altdata/consumer_complaints/",
        "retail",
        "Consumer financial complaints.",
        "Complaints US consumers filed with the Consumer Financial Protection Bureau "
        "about the largest listed card issuers, banks, credit bureaus, student-loan "
        "servicers and fintech lenders, counted per company per day, by product, with the"
        " share the company answered on time and the share still unanswered.\n"
        "\n"
        "Complaints are how customers say they were treated, and a sustained rise in one "
        "product - mortgage servicing at a bank, cards at an issuer, a payment app - "
        "tends to come before enforcement actions, remediation costs and lost customers "
        "rather than after them. The Bureau publishes each complaint within 15 days of "
        "receiving it, long before any company reports on conduct.\n"
        "\n"
        "Companies map from the name the Bureau files them under - often a bank "
        "subsidiary such as Citibank, N.A. - to the listed parent.",
        (
            ("namespace", "path", True, "str", "string", False, None, None, 281),
            ("identifier", "path", True, "str", "string", False, None, None, 277),
            ("from_date", "query", True, "DateLike", "date", False, None, None, 39),
            ("market", "query", False, "str", "string", False, None, None, 86),
            ("to_date", "query", False, "DateLike", "date", False, None, None, 27),
            ("series", "query", False, "str", "string", False, None, None, 107),
            ("source", "query", False, "str", "string", False, None, None, 175),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("trader", "quant", "developer"),
        (),
        True,
        True,
        ("stock", ("namespace", "identifier"), "altdata"),
        "consumer_complaints",
    ),
    (
        "stock_altdata_consumer_credit_retrieve",
        "GET",
        "/api/v11/stock/{namespace}/{identifier}/altdata/consumer_credit/",
        "retail",
        "Consumer credit performance.",
        "Credit-card and auto-loan performance for the large US lenders, reported monthly"
        " by the securitisation trusts they fund those loans through. Delinquencies, "
        "charge-offs, payment rates, portfolio yield and excess spread - measured on the "
        "actual loan book, and filed with the SEC roughly six weeks before the lender's "
        "own earnings.\n"
        "\n"
        "A bank does not pre-announce a bad quarter. Its card trust files a Form 10-D "
        "every month regardless, because the bondholders require it, and that filing "
        "states what the receivables actually did. Consumer credit deteriorates in the "
        "trust data first, in public, on a monthly clock - while the issuer is still a "
        "quarter away from having to talk about it.\n"
        "\n"
        "Trusts map to the sponsoring lender, so a request for one ticker returns every "
        "trust ORTEX attributes to it. This is the dataset behind most credit-"
        "normalisation calls, and it is free, structured and public - it has simply never"
        " been collected, mapped to tickers and served.",
        (
            ("namespace", "path", True, "str", "string", False, None, None, 281),
            ("identifier", "path", True, "str", "string", False, None, None, 277),
            ("from_date", "query", True, "DateLike", "date", False, None, None, 39),
            ("market", "query", False, "str", "string", False, None, None, 86),
            ("to_date", "query", False, "DateLike", "date", False, None, None, 27),
            ("series", "query", False, "str", "string", False, None, None, 101),
            ("source", "query", False, "str", "string", False, None, None, 185),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("trader", "quant", "developer"),
        (),
        True,
        True,
        ("stock", ("namespace", "identifier"), "altdata"),
        "consumer_credit",
    ),
    (
        "stock_altdata_defense_awards_retrieve",
        "GET",
        "/api/v11/stock/{namespace}/{identifier}/altdata/defense_awards/",
        "retail",
        "US defense contract announcements and arms sale notifications.",
        "What the US government announced for each defense contractor, the day it was "
        "announced: the Pentagon's daily list of contracts worth $7.5 million or more, "
        "and the Defense Security Cooperation Agency's notifications to Congress of "
        "proposed foreign arms sales that name the company as principal contractor.\n"
        "\n"
        "Both arrive well before the money does. The Pentagon's own contract records "
        "reach the federal spending ledger 90 days after the award, and a foreign sale is"
        " notified a year or more before a contract is placed, so this is the earliest "
        "official read on new business for the defense primes, shipbuilders and "
        "government services firms.",
        (
            ("namespace", "path", True, "str", "string", False, None, None, 281),
            ("identifier", "path", True, "str", "string", False, None, None, 277),
            ("from_date", "query", True, "DateLike", "date", False, None, None, 39),
            ("market", "query", False, "str", "string", False, None, None, 86),
            ("to_date", "query", False, "DateLike", "date", False, None, None, 27),
            ("series", "query", False, "str", "string", False, None, None, 90),
            ("source", "query", False, "str", "string", False, None, None, 184),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("trader", "quant", "developer"),
        (),
        True,
        True,
        ("stock", ("namespace", "identifier"), "altdata"),
        "defense_awards",
    ),
    (
        "stock_altdata_dilution_filings_retrieve",
        "GET",
        "/api/v11/stock/{namespace}/{identifier}/altdata/dilution_filings/",
        "retail",
        "Shelf registrations, prospectus supplements and at-the-market programs.",
        "The SEC filings a US company makes before it can sell new shares, and the "
        "position they leave it in, one reading per company, kind and day: shelf "
        "registrations (Forms S-3 and F-3, and the automatic S-3ASR and F-3ASR of the "
        "largest issuers), the SEC declaring a shelf effective, prospectus supplements "
        "filed under Rule 424(b) to sell from it, and at-the-market programs, through "
        "which a company sells shares into the market a few at a time through a broker "
        "acting as its sales agent.\n"
        "\n"
        "Two series carry the standing state: ``shelf_open`` (the company's open shelves:"
        " effective, less than three years old and not replaced) and "
        "``atm_prospectus_on_file``. Each is a weekly reading, on the last trading day of"
        " each week while it holds, plus a reading on the trading day it starts or "
        "changes and a single 0 on the day it stops holding.",
        (
            ("namespace", "path", True, "str", "string", False, None, None, 281),
            ("identifier", "path", True, "str", "string", False, None, None, 277),
            ("from_date", "query", True, "DateLike", "date", False, None, None, 39),
            ("market", "query", False, "str", "string", False, None, None, 86),
            ("to_date", "query", False, "DateLike", "date", False, None, None, 27),
            ("series", "query", False, "str", "string", False, None, None, 149),
            ("source", "query", False, "str", "string", False, None, None, 186),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("trader", "quant", "developer"),
        (),
        True,
        True,
        ("stock", ("namespace", "identifier"), "altdata"),
        "dilution_filings",
    ),
    (
        "stock_altdata_drug_prices_retrieve",
        "GET",
        "/api/v11/stock/{namespace}/{identifier}/altdata/drug_prices/",
        "retail",
        "Generic drug acquisition prices by manufacturer.",
        "What US pharmacies pay for generic medicines, week by week, grouped by the "
        "company that makes them, from the National Average Drug Acquisition Cost survey "
        "the Centers for Medicare & Medicaid Services run across retail pharmacies: the "
        "median move in a manufacturer's generic prices against the week before, how many"
        " of its prices rose and how many fell, and how many of its products were priced."
        "\n"
        "\n"
        "Generic price deflation is the number that drives guidance cuts at Teva, "
        "Viatris, Sandoz and the Indian exporters, and here it is per manufacturer, "
        "weekly, from the buyer's side of the counter rather than the seller's. A "
        "manufacturer whose median keeps falling faster than the market index is losing "
        "pricing power on its portfolio months before it says so; a week with more "
        "increases than decreases is a shortage, or a supplier leaving a molecule.\n"
        "\n"
        "The all-manufacturer index the same survey produces is served by the market-"
        "level drug_prices endpoint, so a company's reading can be set against the "
        "market's for the same week.",
        (
            ("namespace", "path", True, "str", "string", False, None, None, 281),
            ("identifier", "path", True, "str", "string", False, None, None, 277),
            ("from_date", "query", True, "DateLike", "date", False, None, None, 39),
            ("market", "query", False, "str", "string", False, None, None, 86),
            ("to_date", "query", False, "DateLike", "date", False, None, None, 27),
            ("series", "query", False, "str", "string", False, None, None, 120),
            ("source", "query", False, "str", "string", False, None, None, 181),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("trader", "quant", "developer"),
        (),
        True,
        True,
        ("stock", ("namespace", "identifier"), "altdata"),
        "drug_prices",
    ),
    (
        "stock_altdata_electricity_retail_share_retrieve",
        "GET",
        "/api/v11/stock/{namespace}/{identifier}/altdata/electricity_retail_share/",
        "retail",
        "Electricity retail connections and market share by retailer.",
        "Every New Zealand electricity retailer's metered connections at month end and "
        "its share of the national total, at parent-company level, from the Electricity "
        "Authority's market information reports.\n"
        "\n"
        "Retail connection share is the central argument about New Zealand's four listed "
        "gentailers, Mercury, Genesis Energy, Contact Energy and Meridian Energy, and the"
        " Authority publishes it weeks before any of them reports a half.\n"
        "\n"
        "Each share is recomputed from the counts and checked against the share the "
        "Authority prints beside it, so a published value is one that reconciles.\n"
        "\n"
        "For Japan, the electricity each retail business supplied each month and the "
        "national total, from the Electric Power Survey of the Agency for Natural "
        "Resources and Energy: TEPCO's, Kansai's and Chubu's retail arms against Tokyo "
        "Gas, Osaka Gas, ENEOS and the telecom groups' retailers.",
        (
            ("namespace", "path", True, "str", "string", False, None, None, 281),
            ("identifier", "path", True, "str", "string", False, None, None, 277),
            ("from_date", "query", True, "DateLike", "date", False, None, None, 39),
            ("market", "query", False, "str", "string", False, None, None, 76),
            ("to_date", "query", False, "DateLike", "date", False, None, None, 27),
            ("series", "query", False, "str", "string", False, None, None, 148),
            ("source", "query", False, "str", "string", False, None, None, 211),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("trader", "quant", "developer"),
        (),
        True,
        True,
        ("stock", ("namespace", "identifier"), "altdata"),
        "electricity_retail_share",
    ),
    (
        "stock_altdata_electricity_sales_retrieve",
        "GET",
        "/api/v11/stock/{namespace}/{identifier}/altdata/electricity_sales/",
        "retail",
        "Retail electricity sales, revenue and customers by utility.",
        "What each US investor-owned electric utility sold to its own customers each "
        "month: megawatt-hours, revenue and customer counts for residential, commercial "
        "and industrial customers and in total, from the Energy Information "
        "Administration's monthly Form EIA-861M.\n"
        "\n"
        "A regulated utility's quarter is volumes times rates, and the volumes are here "
        "about eight weeks after each month ends: Florida Power & Light's September "
        "megawatt-hours are published in late November, against a fourth-quarter report "
        "in late January. Customer counts show service-territory growth, and in a state "
        "without retail choice commercial and industrial megawatt-hours show new large "
        "load, data centers included.\n"
        "\n"
        "Request it for one listing and you get every operating utility ORTEX attributes "
        "to that parent, each row naming the utility by its EIA number, so Duke Energy "
        "returns its Carolinas, Progress, Florida and Indiana utilities separately.",
        (
            ("namespace", "path", True, "str", "string", False, None, None, 281),
            ("identifier", "path", True, "str", "string", False, None, None, 277),
            ("from_date", "query", True, "DateLike", "date", False, None, None, 39),
            ("market", "query", False, "str", "string", False, None, None, 86),
            ("to_date", "query", False, "DateLike", "date", False, None, None, 27),
            ("series", "query", False, "str", "string", False, None, None, 147),
            ("source", "query", False, "str", "string", False, None, None, 191),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("trader", "quant", "developer"),
        (),
        True,
        True,
        ("stock", ("namespace", "identifier"), "altdata"),
        "electricity_sales",
    ),
    (
        "stock_altdata_fda_regulatory_events_retrieve",
        "GET",
        "/api/v11/stock/{namespace}/{identifier}/altdata/fda_regulatory_events/",
        "retail",
        "FDA complete response letters, warning letters and first generics.",
        "Regulatory events that happen to a named drug company on a named day, from the "
        "US Food and Drug Administration: Complete Response Letters refusing to approve "
        "an application as filed, warning letters about how a plant is run, and first "
        "generic approvals against a brand-name medicine, with the brand's exposure "
        "recorded against the company that loses exclusivity.\n"
        "\n"
        "A Complete Response Letter is the hardest single negative event a drug developer"
        " can receive, and until the FDA began publishing them in 2025 the only account "
        "of one was the sponsor's own press release. A warning letter precedes import "
        "alerts and delayed approvals at the named site. A first generic is the day a "
        "brand's US revenue starts to erode.\n"
        "\n"
        "Each reading is an event count on its date for the company named, so a request "
        "for one ticker is that company's regulatory history in a single call.",
        (
            ("namespace", "path", True, "str", "string", False, None, None, 281),
            ("identifier", "path", True, "str", "string", False, None, None, 277),
            ("from_date", "query", True, "DateLike", "date", False, None, None, 39),
            ("market", "query", False, "str", "string", False, None, None, 86),
            ("to_date", "query", False, "DateLike", "date", False, None, None, 27),
            ("series", "query", False, "str", "string", False, None, None, 108),
            ("source", "query", False, "str", "string", False, None, None, 195),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("trader", "quant", "developer"),
        (),
        True,
        True,
        ("stock", ("namespace", "identifier"), "altdata"),
        "fda_regulatory_events",
    ),
    (
        "stock_altdata_federal_awards_retrieve",
        "GET",
        "/api/v11/stock/{namespace}/{identifier}/altdata/federal_awards/",
        "retail",
        "US federal contract and grant awards.",
        "Federal money obligated to each corporate group every day, from USAspending.gov:"
        " net contract obligations and the number of new contracts, and separately net "
        "grant obligations and the number of new grants, summed across every subsidiary "
        "the government records under the same parent.\n"
        "\n"
        "An obligation is the government committing money to a contractor, which the "
        "contractor books as revenue as it performs. This is backlog arriving, weeks to a"
        " quarter before the company reports it, for defence primes, government IT and "
        "services firms, government health contractors and federal construction names.",
        (
            ("namespace", "path", True, "str", "string", False, None, None, 281),
            ("identifier", "path", True, "str", "string", False, None, None, 277),
            ("from_date", "query", True, "DateLike", "date", False, None, None, 39),
            ("market", "query", False, "str", "string", False, None, None, 86),
            ("to_date", "query", False, "DateLike", "date", False, None, None, 27),
            ("series", "query", False, "str", "string", False, None, None, 110),
            ("source", "query", False, "str", "string", False, None, None, 235),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("trader", "quant", "developer"),
        (),
        True,
        True,
        ("stock", ("namespace", "identifier"), "altdata"),
        "federal_awards",
    ),
    (
        "stock_altdata_filing_red_flags_retrieve",
        "GET",
        "/api/v11/stock/{namespace}/{identifier}/altdata/filing_red_flags/",
        "retail",
        "Late filings, SEC comment letters, delistings and red-flag 8-Ks.",
        "The filings a US company would rather not make, one reading per company, kind "
        "and day: notices that an annual or quarterly report will be late (Form 12b-25, "
        "NT 10-K and NT 10-Q), letters from the SEC's reviewers and the company's "
        "replies, exchange notices removing its shares from listing (Form 25-NSE), and "
        "8-Ks reporting an auditor change, financial statements that can no longer be "
        "relied on, a listing-standard notice, an accelerated debt obligation, an "
        "impairment, a cyber incident or a bankruptcy.\n"
        "\n"
        "A late-filing notice is the cleanest single warning in the set: companies that "
        "cannot file on time restate, and lose their listing, far more often than their "
        "peers, and the notice is public the day the deadline is missed.",
        (
            ("namespace", "path", True, "str", "string", False, None, None, 281),
            ("identifier", "path", True, "str", "string", False, None, None, 277),
            ("from_date", "query", True, "DateLike", "date", False, None, None, 39),
            ("market", "query", False, "str", "string", False, None, None, 86),
            ("to_date", "query", False, "DateLike", "date", False, None, None, 27),
            ("series", "query", False, "str", "string", False, None, None, 128),
            ("source", "query", False, "str", "string", False, None, None, 187),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("trader", "quant", "developer"),
        (),
        True,
        True,
        ("stock", ("namespace", "identifier"), "altdata"),
        "filing_red_flags",
    ),
    (
        "stock_altdata_futures_broker_financials_retrieve",
        "GET",
        "/api/v11/stock/{namespace}/{identifier}/altdata/futures_broker_financials/",
        "retail",
        "Futures broker capital and customer funds.",
        "What each registered US futures commission merchant holds, monthly, from the "
        "Commodity Futures Trading Commission: adjusted net capital and the excess over "
        "the regulatory minimum, customers' assets in segregation and the excess above "
        "what is required, the Part 30 secured amount for foreign futures, and cleared-"
        "swap customer collateral.\n"
        "\n"
        "Customers' assets in segregation is client money sitting in a broker's futures "
        "business, so this is a monthly, firm-level read on client balances at "
        "Interactive Brokers, Schwab's futures arm, StoneX and Marex weeks before any of "
        "them files a 10-Q.\n"
        "\n"
        "Excess net capital is the cushion over the regulatory minimum, and it is where a"
        " firm under strain shows first.",
        (
            ("namespace", "path", True, "str", "string", False, None, None, 281),
            ("identifier", "path", True, "str", "string", False, None, None, 277),
            ("from_date", "query", True, "DateLike", "date", False, None, None, 39),
            ("market", "query", False, "str", "string", False, None, None, 86),
            ("to_date", "query", False, "DateLike", "date", False, None, None, 27),
            ("series", "query", False, "str", "string", False, None, None, 112),
            ("source", "query", False, "str", "string", False, None, None, 177),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("trader", "quant", "developer"),
        (),
        True,
        True,
        ("stock", ("namespace", "identifier"), "altdata"),
        "futures_broker_financials",
    ),
    (
        "stock_altdata_game_licenses_retrieve",
        "GET",
        "/api/v11/stock/{namespace}/{identifier}/altdata/game_licenses/",
        "retail",
        "Online game license approvals by operator.",
        "Every online game approved for sale in mainland China, counted per operating "
        "company and per approval batch, from the National Press and Publication "
        "Administration's monthly approval lists. Domestic and imported titles are "
        "counted separately.\n"
        "\n"
        "An approval number is the legal prerequisite to monetize a game in China, so an "
        "operator's approvals are its launch pipeline: whether Tencent, NetEase, Bilibili"
        " or 37 Interactive had titles in this month's batch is public on the day the "
        "list is posted, quarters before any launch reaches revenue.\n"
        "\n"
        "Each batch's national count is the number of titles on the regulator's list, and"
        " a list is only read when its own row numbering runs without a gap.",
        (
            ("namespace", "path", True, "str", "string", False, None, None, 281),
            ("identifier", "path", True, "str", "string", False, None, None, 277),
            ("from_date", "query", True, "DateLike", "date", False, None, None, 39),
            ("market", "query", False, "str", "string", False, None, None, 68),
            ("to_date", "query", False, "DateLike", "date", False, None, None, 27),
            ("series", "query", False, "str", "string", False, None, None, 114),
            ("source", "query", False, "str", "string", False, None, None, 208),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("trader", "quant", "developer"),
        (),
        True,
        True,
        ("stock", ("namespace", "identifier"), "altdata"),
        "game_licenses",
    ),
    (
        "stock_altdata_gaming_revenue_retrieve",
        "GET",
        "/api/v11/stock/{namespace}/{identifier}/altdata/gaming_revenue/",
        "retail",
        "US sports betting and online casino revenue by operator.",
        "What each online sportsbook and online casino took from players, state by state,"
        " as the state regulators publish it: New Jersey's internet gaming win and online"
        " sportsbook revenue by brand, New York's weekly mobile sports handle and gross "
        "gaming revenue by operator, and Massachusetts's handle, revenue and taxable "
        "revenue by operator. Pennsylvania publishes by casino licence, not by brand, so "
        "its rows are served only by the market-level gaming_revenue endpoint (see "
        "coverage).\n"
        "\n"
        "A regulator prints these two to six weeks after the month, and New York every "
        "week, so DraftKings' and FanDuel's share of the two largest online states is "
        "public a quarter before either company's revenue line is. A brand maps to its "
        "listed parent: BetMGM to MGM Resorts and Entain in equal halves, FanDuel to "
        "Flutter, Caesars Sportsbook to Caesars; Fanatics, bet365 and Hard Rock have no "
        "listed parent and are left in the file under their own names.\n"
        "\n"
        "Request it for one listing and you get every state ORTEX counts that operator "
        "in, each row naming its own state in ``market`` (``US-NJ``, ``US-NY``, ``US-"
        "MA``) and the brand in ``entityRef``.",
        (
            ("namespace", "path", True, "str", "string", False, None, None, 281),
            ("identifier", "path", True, "str", "string", False, None, None, 277),
            ("from_date", "query", True, "DateLike", "date", False, None, None, 39),
            ("market", "query", False, "str", "string", False, None, None, 82),
            ("to_date", "query", False, "DateLike", "date", False, None, None, 27),
            ("series", "query", False, "str", "string", False, None, None, 136),
            ("source", "query", False, "str", "string", False, None, None, 234),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("trader", "quant", "developer"),
        (),
        True,
        True,
        ("stock", ("namespace", "identifier"), "altdata"),
        "gaming_revenue",
    ),
    (
        "stock_altdata_holder_distribution_retrieve",
        "GET",
        "/api/v11/stock/{namespace}/{identifier}/altdata/holder_distribution/",
        "retail",
        "Shareholder counts by holding size.",
        "Weekly shareholder distribution for every Taiwanese listed share: how many "
        "accounts hold it, how many hold fewer than 50 lots (50,000 shares) and what "
        "share of the stock they own, and how many hold over 400 and over 1,000 lots and "
        "what share those large holders own.\n"
        "\n"
        "It is the clearest public read on who is buying a Taiwanese stock. Accounts are "
        "counted once per holder, so a rising small-holder count is more people, not more"
        " trades: small holders adding while the price falls is retail buying the dip, "
        "and large holders adding week after week is accumulation.",
        (
            ("namespace", "path", True, "str", "string", False, None, None, 281),
            ("identifier", "path", True, "str", "string", False, None, None, 277),
            ("from_date", "query", True, "DateLike", "date", False, None, None, 39),
            ("market", "query", False, "str", "string", False, None, None, 80),
            ("to_date", "query", False, "DateLike", "date", False, None, None, 27),
            ("series", "query", False, "str", "string", False, None, None, 124),
            ("source", "query", False, "str", "string", False, None, None, 226),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("trader", "quant", "developer"),
        (),
        True,
        True,
        ("stock", ("namespace", "identifier"), "altdata"),
        "holder_distribution",
    ),
    (
        "stock_altdata_insider_clusters_retrieve",
        "GET",
        "/api/v11/stock/{namespace}/{identifier}/altdata/insider_clusters/",
        "retail",
        "Insider buying and selling clusters.",
        "The days on which two or more officers or directors of a US company had bought "
        "its shares, or sold them, within the previous 30 days: how many people, how many"
        " dollars, who they are, and whether any buyer is buying the company for the "
        "first time in four years.\n"
        "\n"
        "Several insiders spending their own money in the same few weeks is the insider "
        "pattern the research rates most highly, and it is rarer than a single large "
        "purchase. When UnitedHealth's shares fell in May 2025, five insiders bought "
        "between 14 and 16 May, the chief executive alone for $25.0m: this endpoint reads"
        " 2 insiders on the 14th, 3 on the 15th and 5, for $31.6m, on the 16th.",
        (
            ("namespace", "path", True, "str", "string", False, None, None, 281),
            ("identifier", "path", True, "str", "string", False, None, None, 277),
            ("from_date", "query", True, "DateLike", "date", False, None, None, 39),
            ("market", "query", False, "str", "string", False, None, None, 86),
            ("to_date", "query", False, "DateLike", "date", False, None, None, 27),
            ("series", "query", False, "str", "string", False, None, None, 97),
            ("source", "query", False, "str", "string", False, None, None, 199),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("trader", "quant", "developer"),
        (),
        True,
        True,
        ("stock", ("namespace", "identifier"), "altdata"),
        "insider_clusters",
    ),
    (
        "stock_altdata_insurance_premiums_retrieve",
        "GET",
        "/api/v11/stock/{namespace}/{identifier}/altdata/insurance_premiums/",
        "retail",
        "Insurance premiums by insurer.",
        "Monthly premium written by every insurer licensed in India, from the regulator's"
        " own two statements: first-year premium, policies sold, lives covered and sum "
        "assured for the life insurers, and gross direct premium for the general, health "
        "and specialized insurers, each with its year-to-date market share.\n"
        "\n"
        "It is the whole listed Indian insurance sector's top line, a month at a time, "
        "seven to seventeen days after the month closes. HDFC Life, SBI Life, ICICI "
        "Prudential, ICICI Lombard, Star Health and New India Assurance report quarterly;"
        " the Insurance Regulatory and Development Authority of India publishes their "
        "months in between.\n"
        "\n"
        "The industry total is stored beside the insurers, so a company's growth can be "
        "read against the market's in the same call.",
        (
            ("namespace", "path", True, "str", "string", False, None, None, 281),
            ("identifier", "path", True, "str", "string", False, None, None, 277),
            ("from_date", "query", True, "DateLike", "date", False, None, None, 39),
            ("market", "query", False, "str", "string", False, None, None, 74),
            ("to_date", "query", False, "DateLike", "date", False, None, None, 27),
            ("series", "query", False, "str", "string", False, None, None, 129),
            ("source", "query", False, "str", "string", False, None, None, 203),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("trader", "quant", "developer"),
        (),
        True,
        True,
        ("stock", ("namespace", "identifier"), "altdata"),
        "insurance_premiums",
    ),
    (
        "stock_altdata_layoff_notices_retrieve",
        "GET",
        "/api/v11/stock/{namespace}/{identifier}/altdata/layoff_notices/",
        "retail",
        "WARN Act layoff and plant-closure notices.",
        "Advance notices of mass layoffs and plant closures that US employers must file "
        "with a state workforce agency under the federal WARN Act: how many notices a "
        "company filed on a date, and how many employees they cover, with the site, "
        "whether it is a closure or a layoff, and the date the cuts take effect.\n"
        "\n"
        "A WARN notice is filed at least 60 days before the jobs go, so it arrives ahead "
        "of the layoff itself, the unemployment claims that follow and usually any "
        "mention on an earnings call. No federal database of these notices exists; each "
        "state publishes its own.\n"
        "\n"
        "Readings are kept per state, in ``entityRef`` as the state code and the "
        "employer's name as the state wrote it, so a company filing in two states on one "
        "day keeps both.",
        (
            ("namespace", "path", True, "str", "string", False, None, None, 281),
            ("identifier", "path", True, "str", "string", False, None, None, 277),
            ("from_date", "query", True, "DateLike", "date", False, None, None, 39),
            ("market", "query", False, "str", "string", False, None, None, 86),
            ("to_date", "query", False, "DateLike", "date", False, None, None, 27),
            ("series", "query", False, "str", "string", False, None, None, 162),
            ("source", "query", False, "str", "string", False, None, None, 239),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("trader", "quant", "developer"),
        (),
        True,
        True,
        ("stock", ("namespace", "identifier"), "altdata"),
        "layoff_notices",
    ),
    (
        "stock_altdata_listing_risk_retrieve",
        "GET",
        "/api/v11/stock/{namespace}/{identifier}/altdata/listing_risk/",
        "retail",
        "Listing risk: exchange deficiency lists, trading halts and ORTEX listing status.",
        "Where a US-listed security stands on the road to delisting. A company that falls"
        " below its exchange's continued-listing standards is notified and then listed "
        "publicly by Nasdaq or NYSE until it cures the deficiency or is removed; along "
        "the way its shares may be halted by the exchange or the SEC. This dataset holds "
        "each step: the deficiency notices by kind, the trading halts by kind, and "
        "ORTEX's combined listing status and event timeline for the security.\n"
        "\n"
        "It is the reverse-split and delisting watchlist. A share-price deficiency starts"
        " a clock that most companies stop with a reverse split, and a regulatory halt "
        "that runs for weeks usually ends in a Form 25. A halt is here within minutes of "
        "being called. A deficiency usually reaches the company's own 8-K first: Item "
        "3.01 is due within four business days of the notice, and Nasdaq lists a company "
        "five business days after it. What the lists add is the state day by day: who is "
        "still deficient, in what and for how long. Neither exchange keeps a history of "
        "its list, so that state exists only from the day ORTEX began capturing it.\n"
        "\n"
        "Start with ``listing_status``: 1 on a non-compliance list, 2 under an unresumed "
        "regulatory halt, 3 delisting notice filed by the exchange, with ``valueText`` "
        "stating every condition that holds. ``listing_risk_events`` is the timeline "
        "across the exchange lists, the halt feed and the company's SEC filings.",
        (
            ("namespace", "path", True, "str", "string", False, None, None, 281),
            ("identifier", "path", True, "str", "string", False, None, None, 277),
            ("from_date", "query", True, "DateLike", "date", False, None, None, 39),
            ("market", "query", False, "str", "string", False, None, None, 86),
            ("to_date", "query", False, "DateLike", "date", False, None, None, 27),
            ("series", "query", False, "str", "string", False, None, None, 130),
            ("source", "query", False, "str", "string", False, None, None, 217),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("trader", "quant", "developer"),
        (),
        True,
        True,
        ("stock", ("namespace", "identifier"), "altdata"),
        "listing_risk",
    ),
    (
        "stock_altdata_llm_token_prices_retrieve",
        "GET",
        "/api/v11/stock/{namespace}/{identifier}/altdata/llm_token_prices/",
        "retail",
        "LLM token prices of a listed company's own models.",
        "The per-company view of LLM token prices: the list price on OpenRouter, per "
        "million tokens, of the models a listed company authored. The input, output and "
        "cached-input price and the context window of each model on OpenRouter's public "
        "list, the company's median and cheapest price and its model count, and its own "
        "API's list prices from LiteLLM's open price file.\n"
        "\n"
        "A model belongs to a company only where the company is its author: Google, "
        "Microsoft, Amazon, Meta, NVIDIA, IBM, Alibaba, Baidu, Tencent and Xiaomi. "
        "OpenAI's and Anthropic's models belong to no listing, whatever a listed company "
        "owns of those labs.\n"
        "\n"
        "For a model the company sells itself the OpenRouter price is the company's own. "
        "For an open-weight model (Llama, Gemma, Phi, Nemotron, Granite, the open Qwen "
        "models) it is the price of the provider hosting it, not one the company set; the"
        " company's own API prices are the ``list_`` series.\n"
        "\n"
        "These are the same observations as in the full list, served by the market-level "
        "llm_token_prices endpoint, which also carries every private lab's models, the "
        "price tiers and the ORTEX token price index. Use that endpoint for the market "
        "and this one for a company.",
        (
            ("namespace", "path", True, "str", "string", False, None, None, 281),
            ("identifier", "path", True, "str", "string", False, None, None, 277),
            ("from_date", "query", True, "DateLike", "date", False, None, None, 39),
            ("market", "query", False, "str", "string", False, None, None, 71),
            ("to_date", "query", False, "DateLike", "date", False, None, None, 27),
            ("series", "query", False, "str", "string", False, None, None, 142),
            ("source", "query", False, "str", "string", False, None, None, 204),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("trader", "quant", "developer"),
        (),
        True,
        True,
        ("stock", ("namespace", "identifier"), "altdata"),
        "llm_token_prices",
    ),
    (
        "stock_altdata_llm_token_volume_retrieve",
        "GET",
        "/api/v11/stock/{namespace}/{identifier}/altdata/llm_token_volume/",
        "retail",
        "LLM token volume of a listed company's own models.",
        "The per-company view of LLM token volume: tokens processed through OpenRouter "
        "each day by a listed company's own models, per model and for the company as "
        "author.\n"
        "\n"
        "A model belongs to a company only where the company is its author (Google, "
        "Microsoft, Amazon, Meta, NVIDIA, IBM, Alibaba, Baidu, Tencent, Xiaomi). These "
        "are the same observations as in the full list, served by the market-level "
        "llm_token_volume endpoint, which also carries every private lab's models and the"
        " day's total.",
        (
            ("namespace", "path", True, "str", "string", False, None, None, 281),
            ("identifier", "path", True, "str", "string", False, None, None, 277),
            ("from_date", "query", True, "DateLike", "date", False, None, None, 39),
            ("market", "query", False, "str", "string", False, None, None, 71),
            ("to_date", "query", False, "DateLike", "date", False, None, None, 27),
            ("series", "query", False, "str", "string", False, None, None, 92),
            ("source", "query", False, "str", "string", False, None, None, 214),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("trader", "quant", "developer"),
        (),
        True,
        True,
        ("stock", ("namespace", "identifier"), "altdata"),
        "llm_token_volume",
    ),
    (
        "stock_altdata_medical_devices_retrieve",
        "GET",
        "/api/v11/stock/{namespace}/{identifier}/altdata/medical_devices/",
        "retail",
        "Medical device clearances and recalls.",
        "FDA medical device clearances and recalls, weekly, by manufacturer. A 510(k) "
        "clearance is a product entering the US market; a recall is one leaving it, or "
        "being corrected in the field. Both are published by the regulator on its own "
        "schedule and neither waits for the company to mention it.\n"
        "\n"
        "Clearance counts are a forward read on a device maker's product cycle - "
        "approvals precede revenue by quarters. Recalls are the opposite: a cluster on "
        "one manufacturer is a quality problem that has already happened and will show up"
        " later as returns, litigation or a pulled product line.\n"
        "\n"
        "Devices map to the manufacturer named on the filing, so a request for one ticker"
        " returns the clearances and recalls ORTEX attributes to that company.",
        (
            ("namespace", "path", True, "str", "string", False, None, None, 281),
            ("identifier", "path", True, "str", "string", False, None, None, 277),
            ("from_date", "query", True, "DateLike", "date", False, None, None, 39),
            ("market", "query", False, "str", "string", False, None, None, 86),
            ("to_date", "query", False, "DateLike", "date", False, None, None, 27),
            ("series", "query", False, "str", "string", False, None, None, 113),
            ("source", "query", False, "str", "string", False, None, None, 213),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("trader", "quant", "developer"),
        (),
        True,
        True,
        ("stock", ("namespace", "identifier"), "altdata"),
        "medical_devices",
    ),
    (
        "stock_altdata_mine_production_retrieve",
        "GET",
        "/api/v11/stock/{namespace}/{identifier}/altdata/mine_production/",
        "retail",
        "Copper and molybdenum production by mine, and US mine output and safety by company.",
        "Copper produced at each Chilean mine every month since January 2014, and "
        "molybdenum at each producer every month since January 2000, as reported to "
        "Cochilco, the Chilean state copper commission.\n"
        "\n"
        "Chile is roughly a quarter of world mined copper, and this is the only place its"
        " output is published mine by mine. That is a monthly read on the operating "
        "assets behind BHP, Anglo American, Glencore, Antofagasta, Lundin, Teck and "
        "Freeport, six to fourteen weeks before any of them reports the quarter.\n"
        "\n"
        "Molybdenum is here because it is the by-product credit that moves Antofagasta's "
        "and Freeport's unit costs.\n"
        "\n"
        "Brazil is here through its mining royalty, the CFEM: every listed miner's "
        "royalty payments each month since 2002, in total and per mineral with the tonnes"
        " it was paid on, from the mining agency ANM. The royalty is a fixed share of "
        "gross sales, so it reads as monthly sales for Vale, CSN Mineração, Usiminas, "
        "Anglo American's Minas-Rio and the other miners months before they report.",
        (
            ("namespace", "path", True, "str", "string", False, None, None, 281),
            ("identifier", "path", True, "str", "string", False, None, None, 277),
            ("from_date", "query", True, "DateLike", "date", False, None, None, 39),
            ("market", "query", False, "str", "string", False, None, None, 62),
            ("to_date", "query", False, "DateLike", "date", False, None, None, 27),
            ("series", "query", False, "str", "string", False, None, None, 104),
            ("source", "query", False, "str", "string", False, None, None, 182),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("trader", "quant", "developer"),
        (),
        True,
        True,
        ("stock", ("namespace", "identifier"), "altdata"),
        "mine_production",
    ),
    (
        "stock_altdata_monthly_revenue_retrieve",
        "GET",
        "/api/v11/stock/{namespace}/{identifier}/altdata/monthly_revenue/",
        "retail",
        "Monthly revenue disclosures.",
        "Monthly revenue disclosures from Taiwan-listed companies. Taiwanese rules "
        "require every issuer to publish its revenue for the prior month within ten days "
        "of month end - so a quarter's top line is knowable in three instalments, the "
        "first of which lands roughly seven weeks before any quarterly report.\n"
        "\n"
        "The value is mostly in the read-through. A large share of these issuers are "
        "contract manufacturers and component suppliers to much bigger non-Taiwanese "
        "companies, and their monthly revenue is a direct measurement of their customers'"
        " build rates. The Taiwan tape is where a supply chain shows its hand.\n"
        "\n"
        "Served with the reported level plus the year-on-year, month-on-month and "
        "cumulative-to-date figures, so the seasonality can be handled without "
        "recomputing it.",
        (
            ("namespace", "path", True, "str", "string", False, None, None, 281),
            ("identifier", "path", True, "str", "string", False, None, None, 277),
            ("from_date", "query", True, "DateLike", "date", False, None, None, 39),
            ("market", "query", False, "str", "string", False, None, None, 80),
            ("to_date", "query", False, "DateLike", "date", False, None, None, 27),
            ("series", "query", False, "str", "string", False, None, None, 135),
            ("source", "query", False, "str", "string", False, None, None, 225),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("trader", "quant", "developer"),
        (),
        True,
        True,
        ("stock", ("namespace", "identifier"), "altdata"),
        "monthly_revenue",
    ),
    (
        "stock_altdata_mortgage_originations_retrieve",
        "GET",
        "/api/v11/stock/{namespace}/{identifier}/altdata/mortgage_originations/",
        "retail",
        "VA home-loan volume by lender.",
        "Home loans guaranteed by the US Department of Veterans Affairs each month, per "
        "lender, split into purchase loans, cash-out refinances and interest-rate "
        "reduction refinances (IRRRL), with the dollar volume alongside.\n"
        "\n"
        "The VA publishes about eight days after the month closes, five to seven weeks "
        "before Rocket, UWM, loanDepot and the other listed originators report the same "
        "quarter, which makes it the earliest per-company read on US origination volume "
        "there is.\n"
        "\n"
        "The IRRRL column is the interesting one. A streamline refinance needs no "
        "appraisal and no income documents, so its volume spikes within weeks of rates "
        "falling far enough, before it shows up in anyone's guidance.",
        (
            ("namespace", "path", True, "str", "string", False, None, None, 281),
            ("identifier", "path", True, "str", "string", False, None, None, 277),
            ("from_date", "query", True, "DateLike", "date", False, None, None, 39),
            ("market", "query", False, "str", "string", False, None, None, 86),
            ("to_date", "query", False, "DateLike", "date", False, None, None, 27),
            ("series", "query", False, "str", "string", False, None, None, 131),
            ("source", "query", False, "str", "string", False, None, None, 237),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("trader", "quant", "developer"),
        (),
        True,
        True,
        ("stock", ("namespace", "identifier"), "altdata"),
        "mortgage_originations",
    ),
    (
        "stock_altdata_nuclear_output_retrieve",
        "GET",
        "/api/v11/stock/{namespace}/{identifier}/altdata/nuclear_output/",
        "retail",
        "Nuclear power output.",
        "Daily operating power of every commercial nuclear reactor in the United States, "
        "as reported by the Nuclear Regulatory Commission each morning for the previous "
        "day, mapped to the utility that operates it.\n"
        "\n"
        "A utility does not announce an outage. The regulator publishes the reactor's "
        "output every morning regardless, as a percentage of rated capacity - so a unit "
        "dropping to zero is public the next day, months before it appears in a quarterly"
        " generation figure. Unplanned outages are the signal; scheduled refuelling, "
        "which happens on a known cadence in spring and autumn, is not.\n"
        "\n"
        "Reactors map to their operating utility, so several units roll up to one listed "
        "company and a request for one ticker returns the whole fleet.",
        (
            ("namespace", "path", True, "str", "string", False, None, None, 281),
            ("identifier", "path", True, "str", "string", False, None, None, 277),
            ("from_date", "query", True, "DateLike", "date", False, None, None, 39),
            ("market", "query", False, "str", "string", False, None, None, 86),
            ("to_date", "query", False, "DateLike", "date", False, None, None, 27),
            ("series", "query", False, "str", "string", False, None, None, 160),
            ("source", "query", False, "str", "string", False, None, None, 209),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("trader", "quant", "developer"),
        (),
        True,
        True,
        ("stock", ("namespace", "identifier"), "altdata"),
        "nuclear_output",
    ),
    (
        "stock_altdata_observations_retrieve",
        "GET",
        "/api/v11/stock/{namespace}/{identifier}/altdata/observations/",
        "retail",
        "Alt Data observations.",
        "Raw alternative-data observations for one instrument and one series.",
        (
            ("namespace", "path", True, "str", "string", False, None, None, 281),
            ("identifier", "path", True, "str", "string", False, None, None, 277),
            ("from_date", "query", True, "DateLike", "date", False, None, None, 39),
            ("series", "query", True, "str", "string", False, None, None, 275),
            ("to_date", "query", False, "DateLike", "date", False, None, None, 27),
            ("source", "query", False, "str", "string", False, None, None, 273),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("trader", "quant", "developer"),
        (),
        True,
        True,
        ("stock", ("namespace", "identifier"), "altdata"),
        "observations",
    ),
    (
        "stock_altdata_oil_gas_production_retrieve",
        "GET",
        "/api/v11/stock/{namespace}/{identifier}/altdata/oil_gas_production/",
        "retail",
        "Oil and gas production by operator and field.",
        "Monthly oil and gas production per operated asset, from two petroleum regulators"
        " that publish it: the US Bureau of Safety and Environmental Enforcement for the "
        "Gulf of Mexico, from the Form OGOR-A returns every operator files, and Norway's "
        "Offshore Directorate (Sodir) for every producing field on the Norwegian shelf.\n"
        "\n"
        "For Equinor, Aker BP, Var Energi and the other Norwegian producers this is close"
        " to revenue itself, field by field and monthly, against quarterly reporting. For"
        " Shell, BP, Chevron, Occidental, Talos and Murphy it is Gulf of Mexico volumes "
        "about two months after the month, including storm shut-ins, before any of them "
        "reports the quarter.\n"
        "\n"
        "Sodir's field production is attributed to the company that operated each field "
        "in that month from Sodir's own operator history, so a change of operator moves "
        "the volumes on the right date.",
        (
            ("namespace", "path", True, "str", "string", False, None, None, 281),
            ("identifier", "path", True, "str", "string", False, None, None, 277),
            ("from_date", "query", True, "DateLike", "date", False, None, None, 39),
            ("market", "query", False, "str", "string", False, None, None, 79),
            ("to_date", "query", False, "DateLike", "date", False, None, None, 27),
            ("series", "query", False, "str", "string", False, None, None, 96),
            ("source", "query", False, "str", "string", False, None, None, 168),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("trader", "quant", "developer"),
        (),
        True,
        True,
        ("stock", ("namespace", "identifier"), "altdata"),
        "oil_gas_production",
    ),
    (
        "stock_altdata_operating_previews_retrieve",
        "GET",
        "/api/v11/stock/{namespace}/{identifier}/altdata/operating_previews/",
        "retail",
        "Brazilian issuers' operating previews, material facts and results releases.",
        "The day each B3-listed company filed an operating preview, a material fact or a "
        "results release with Brazil's securities regulator, CVM, with a link to the "
        "document. Brazilian homebuilders publish sales and launch previews, oil "
        "producers monthly barrels, toll-road and airline operators traffic, insurers a "
        "monthly sector report, all through the same filing system and weeks before the "
        "quarter.\n"
        "\n"
        "When a company files is itself the signal: a preview that is late, early or "
        "missing breaks a rhythm the company set.",
        (
            ("namespace", "path", True, "str", "string", False, None, None, 281),
            ("identifier", "path", True, "str", "string", False, None, None, 277),
            ("from_date", "query", True, "DateLike", "date", False, None, None, 39),
            ("market", "query", False, "str", "string", False, None, None, 64),
            ("to_date", "query", False, "DateLike", "date", False, None, None, 27),
            ("series", "query", False, "str", "string", False, None, None, 93),
            ("source", "query", False, "str", "string", False, None, None, 183),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("trader", "quant", "developer"),
        (),
        True,
        True,
        ("stock", ("namespace", "identifier"), "altdata"),
        "operating_previews",
    ),
    (
        "stock_altdata_power_generation_retrieve",
        "GET",
        "/api/v11/stock/{namespace}/{identifier}/altdata/power_generation/",
        "retail",
        "Power plant generation and emissions by owner and operator.",
        "What power plants actually produced each month, in two of the largest "
        "electricity markets. For Brazil, the electricity generated by every plant the "
        "grid operator dispatches, in megawatt-hours, and the same totaled by the company"
        " that owns each plant, from the Operador Nacional do Sistema Eletrico's "
        "verified-generation data joined to ANEEL's plant registry. For the United "
        "States, the gross load, operating hours, fuel burned and carbon dioxide, sulphur"
        " dioxide and nitrogen oxides emitted by every fossil-fuelled generating unit "
        "above 25 MW, and gross load, carbon dioxide and capacity factor totaled by the "
        "company operating each unit, from the Environmental Protection Agency's Clean "
        "Air Markets Program Data.\n"
        "\n"
        "Brazil's is the earliest public read on hydro dispatch and thermal call-ups, the"
        " two things that decide a Brazilian generator's quarter, months before "
        "Eletrobras, Engie Brasil, CPFL, Copel and the other listed generators report. "
        "The EPA's is unit-level output for essentially the whole US thermal fleet, which"
        " no utility's own reporting breaks out: how hard Vistra's, NRG's or Duke "
        "Energy's gas and coal units ran, and whether a fleet is switching between them.\n"
        "\n"
        "For Japan, the electricity every licensed generator produced each month across "
        "its whole fleet, with the national total, from the Agency for Natural Resources "
        "and Energy's Electric Power Survey: a utility's jump is usually a nuclear unit "
        "restarting or returning from inspection.\n"
        "\n"
        "Brazilian ownership comes from the regulator's own registry rather than a hand-"
        "written list, so a plant's output attaches to the company that holds it. US "
        "units attach to the company operating them for the whole month, from that year's"
        " EPA register.",
        (
            ("namespace", "path", True, "str", "string", False, None, None, 281),
            ("identifier", "path", True, "str", "string", False, None, None, 277),
            ("from_date", "query", True, "DateLike", "date", False, None, None, 39),
            ("market", "query", False, "str", "string", False, None, None, 63),
            ("to_date", "query", False, "DateLike", "date", False, None, None, 27),
            ("series", "query", False, "str", "string", False, None, None, 144),
            ("source", "query", False, "str", "string", False, None, None, 212),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("trader", "quant", "developer"),
        (),
        True,
        True,
        ("stock", ("namespace", "identifier"), "altdata"),
        "power_generation",
    ),
    (
        "stock_altdata_prescription_volumes_retrieve",
        "GET",
        "/api/v11/stock/{namespace}/{identifier}/altdata/prescription_volumes/",
        "retail",
        "Medicaid prescription volumes by manufacturer.",
        "What US state Medicaid programs actually paid for, per drug manufacturer, every "
        "quarter: prescriptions, units dispensed and dollars reimbursed, from the Centers"
        " for Medicare & Medicaid Services' State Drug Utilization Data.\n"
        "\n"
        "The first five digits of a national drug code identify the labeler, the company "
        "that puts the product on the market, so the file aggregates cleanly to "
        "manufacturers. It is the largest free, product-level quantity-and-price view of "
        "the US drug market, and it front-runs GLP-1 volume, insulin share, biosimilar "
        "uptake and generic erosion for companies that report the same volumes much "
        "later.\n"
        "\n"
        "The all-manufacturer prescription total is published from the same file, so a "
        "company's Medicaid share is one division away.",
        (
            ("namespace", "path", True, "str", "string", False, None, None, 281),
            ("identifier", "path", True, "str", "string", False, None, None, 277),
            ("from_date", "query", True, "DateLike", "date", False, None, None, 39),
            ("market", "query", False, "str", "string", False, None, None, 86),
            ("to_date", "query", False, "DateLike", "date", False, None, None, 27),
            ("series", "query", False, "str", "string", False, None, None, 134),
            ("source", "query", False, "str", "string", False, None, None, 205),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("trader", "quant", "developer"),
        (),
        True,
        True,
        ("stock", ("namespace", "identifier"), "altdata"),
        "prescription_volumes",
    ),
    (
        "stock_altdata_private_offerings_retrieve",
        "GET",
        "/api/v11/stock/{namespace}/{identifier}/altdata/private_offerings/",
        "retail",
        "Private placements from Form D, Regulation A and crowdfunding notices.",
        "Private placements by listed US companies, from the Form D, Regulation A and "
        "crowdfunding notices they file with the SEC: how much the company set out to "
        "raise, how much it had sold and to how many investors when it filed.\n"
        "\n"
        "A Form D is due within 15 days of the first sale, so it often surfaces a "
        "registered direct offering or a warrant placement before the dilution is widely "
        "priced. Can-Fite BioPharma's notice of 10 September 2026 reports $8.3m of "
        "warrants sold to one investor, first sold on 2 September.",
        (
            ("namespace", "path", True, "str", "string", False, None, None, 281),
            ("identifier", "path", True, "str", "string", False, None, None, 277),
            ("from_date", "query", True, "DateLike", "date", False, None, None, 39),
            ("market", "query", False, "str", "string", False, None, None, 86),
            ("to_date", "query", False, "DateLike", "date", False, None, None, 27),
            ("series", "query", False, "str", "string", False, None, None, 139),
            ("source", "query", False, "str", "string", False, None, None, 188),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("trader", "quant", "developer"),
        (),
        True,
        True,
        ("stock", ("namespace", "identifier"), "altdata"),
        "private_offerings",
    ),
    (
        "stock_altdata_retail_positioning_retrieve",
        "GET",
        "/api/v11/stock/{namespace}/{identifier}/altdata/retail_positioning/",
        "retail",
        "Retail positioning.",
        "ORTEX Retail Positioning for one instrument, one row per trading day: how retail"
        " investors and traders are leaning on the stock, combined into one consensus, "
        "beside how retail traders are positioned.\n"
        "\n"
        "The consensus brings together how retail traders are positioned, whether the "
        "number of retail holders and the margin borrowed to hold the stock are growing "
        "faster than usual, and whether it is among the most bought or sold, each against"
        " its own history. Every figure is ORTEX's own: a consensus, a score, a rank or a"
        " blend of several sources, never one source's number.",
        (
            ("namespace", "path", True, "str", "string", False, None, None, 281),
            ("identifier", "path", True, "str", "string", False, None, None, 277),
            ("from_date", "query", True, "DateLike", "date", False, None, None, 39),
            ("to_date", "query", False, "DateLike", "date", False, None, None, 27),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("trader", "quant", "developer"),
        (),
        True,
        True,
        ("stock", ("namespace", "identifier"), "altdata"),
        "retail_positioning",
    ),
    (
        "stock_altdata_retail_power_prices_retrieve",
        "GET",
        "/api/v11/stock/{namespace}/{identifier}/altdata/retail_power_prices/",
        "retail",
        "Retail electricity plan prices by provider.",
        "What each Texas retail electricity provider is offering households today: the "
        "median plan price at 500, 1,000 and 2,000 kWh of monthly use, the lowest at "
        "1,000 kWh, a 12-month fixed-rate benchmark, the renewable share and the number "
        "of plans, captured every day from Power to Choose, the Public Utility Commission"
        " of Texas's own comparison site.\n"
        "\n"
        "Texas is the largest competitive retail power market in the United States, and "
        "its retailers are brands of listed companies: Reliant, Green Mountain, Cirro and"
        " Direct Energy are NRG, TXU Energy and TriEagle are Vistra, and Constellation "
        "and NextEra's Gexa and Frontier sell beside them. Their posted prices show who "
        "is pricing for growth and who for margin, weeks before retail margins are "
        "reported.\n"
        "\n"
        "The site keeps no history, so the series is ORTEX's own daily captures. Before "
        "them it holds the Internet Archive's 31 captures of the same export, from "
        "October 2014 to October 2019, each dated by its capture time, with nothing in "
        "between.",
        (
            ("namespace", "path", True, "str", "string", False, None, None, 281),
            ("identifier", "path", True, "str", "string", False, None, None, 277),
            ("from_date", "query", True, "DateLike", "date", False, None, None, 39),
            ("market", "query", False, "str", "string", False, None, None, 84),
            ("to_date", "query", False, "DateLike", "date", False, None, None, 27),
            ("series", "query", False, "str", "string", False, None, None, 145),
            ("source", "query", False, "str", "string", False, None, None, 229),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("trader", "quant", "developer"),
        (),
        True,
        True,
        ("stock", ("namespace", "identifier"), "altdata"),
        "retail_power_prices",
    ),
    (
        "stock_altdata_rideshare_trips_retrieve",
        "GET",
        "/api/v11/stock/{namespace}/{identifier}/altdata/rideshare_trips/",
        "retail",
        "Ride-hail trips, fares and driver pay by company.",
        "What Uber and Lyft did in New York City each month, from the trip records the "
        "city's Taxi and Limousine Commission makes them file: trips, miles and hours "
        "with a passenger, the fares passengers paid, what drivers were paid, tips, and "
        "the number of vehicles that took at least one dispatch.\n"
        "\n"
        "New York is the largest ride-hail market in the United States and the only one "
        "whose regulator publishes the trips with the company named, so it is the one "
        "place the two companies can be compared on the same count. A month is published "
        "one to two months after it ends, ahead of the quarter it belongs to: in August "
        "2026 the records hold 14.8 million Uber trips and 5.7 million Lyft trips.\n"
        "\n"
        "Request it for Uber or Lyft and each row is that company's month.",
        (
            ("namespace", "path", True, "str", "string", False, None, None, 281),
            ("identifier", "path", True, "str", "string", False, None, None, 277),
            ("from_date", "query", True, "DateLike", "date", False, None, None, 39),
            ("market", "query", False, "str", "string", False, None, None, 83),
            ("to_date", "query", False, "DateLike", "date", False, None, None, 27),
            ("series", "query", False, "str", "string", False, None, None, 159),
            ("source", "query", False, "str", "string", False, None, None, 210),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("trader", "quant", "developer"),
        (),
        True,
        True,
        ("stock", ("namespace", "identifier"), "altdata"),
        "rideshare_trips",
    ),
    (
        "stock_altdata_securities_broker_financials_retrieve",
        "GET",
        "/api/v11/stock/{namespace}/{identifier}/altdata/securities_broker_financials/",
        "retail",
        "Securities broker balance sheets and income.",
        "The monthly trial balance every Taiwanese securities firm files with the Taiwan "
        "Stock Exchange: current and non-current assets and liabilities, share capital, "
        "and the income accounts a broker's quarter is made of - brokerage fees, "
        "securities lending, underwriting, dealing gains and futures commissions.\n"
        "\n"
        "The securities arms of Yuanta, Fubon, KGI, SinoPac, Taishin and the other "
        "financial holding companies file monthly while their parents report quarterly, "
        "so the month's brokerage fee income is a firm-level read on Taiwanese trading "
        "commissions weeks before the group reports.\n"
        "\n"
        "A different dataset from ``futures_broker_financials``, which is the US futures "
        "regulator's capital return: this is the exchange's own ledger of what each "
        "securities firm holds and earns.",
        (
            ("namespace", "path", True, "str", "string", False, None, None, 281),
            ("identifier", "path", True, "str", "string", False, None, None, 277),
            ("from_date", "query", True, "DateLike", "date", False, None, None, 39),
            ("market", "query", False, "str", "string", False, None, None, 80),
            ("to_date", "query", False, "DateLike", "date", False, None, None, 27),
            ("series", "query", False, "str", "string", False, None, None, 95),
            ("source", "query", False, "str", "string", False, None, None, 231),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("trader", "quant", "developer"),
        (),
        True,
        True,
        ("stock", ("namespace", "identifier"), "altdata"),
        "securities_broker_financials",
    ),
    (
        "stock_altdata_share_buybacks_retrieve",
        "GET",
        "/api/v11/stock/{namespace}/{identifier}/altdata/share_buybacks/",
        "retail",
        "Share buybacks.",
        "US share repurchases as actually executed: dollars spent, shares bought and "
        "authorization remaining, taken from the XBRL facts in each company's 10-Q and "
        "10-K rather than from a buyback announcement.\n"
        "\n"
        "That distinction is the whole dataset. An announcement is a statement of intent,"
        " frequently never acted on and rarely retracted; a filed repurchase figure is "
        "money that left the company. Screening on announcements measures corporate "
        "messaging. Screening on this measures corporate behaviour - and the remaining-"
        "authorization series tells you how much capacity is left before the board has to"
        " say something new.\n"
        "\n"
        "Filers map by CIK to the listed company, and the series runs from roughly 2009, "
        "so there is enough history to ask whether a company does what it says.",
        (
            ("namespace", "path", True, "str", "string", False, None, None, 281),
            ("identifier", "path", True, "str", "string", False, None, None, 277),
            ("from_date", "query", True, "DateLike", "date", False, None, None, 39),
            ("market", "query", False, "str", "string", False, None, None, 75),
            ("to_date", "query", False, "DateLike", "date", False, None, None, 27),
            ("series", "query", False, "str", "string", False, None, None, 146),
            ("source", "query", False, "str", "string", False, None, None, 221),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("trader", "quant", "developer"),
        (),
        True,
        True,
        ("stock", ("namespace", "identifier"), "altdata"),
        "share_buybacks",
    ),
    (
        "stock_altdata_signals_retrieve",
        "GET",
        "/api/v11/stock/{namespace}/{identifier}/altdata/signals/",
        "retail",
        "Alt Data signals.",
        "Derived alternative-data signals for one instrument and one series - the "
        "comparable form of the underlying data.\n"
        "\n"
        "Raw values are frequently not comparable. Receivables of $10.9bn against $4.9bn "
        "say nothing without each book's size; a 5.3% charge-off rate means something "
        "different on a subprime book than a prime one. A signal states what the value "
        "was compared against, which is the part that makes it usable in a screen.",
        (
            ("namespace", "path", True, "str", "string", False, None, None, 281),
            ("identifier", "path", True, "str", "string", False, None, None, 277),
            ("from_date", "query", True, "DateLike", "date", False, None, None, 39),
            ("series", "query", True, "str", "string", False, None, None, 275),
            ("to_date", "query", False, "DateLike", "date", False, None, None, 27),
            ("source", "query", False, "str", "string", False, None, None, 273),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("trader", "quant", "developer"),
        (),
        True,
        True,
        ("stock", ("namespace", "identifier"), "altdata"),
        "signals",
    ),
    (
        "stock_altdata_solar_interconnections_retrieve",
        "GET",
        "/api/v11/stock/{namespace}/{identifier}/altdata/solar_interconnections/",
        "retail",
        "Solar interconnections by equipment maker and installer.",
        "How many rooftop solar and storage systems were connected to the grid in "
        "California each month, and how much capacity, per inverter maker, module maker "
        "and installer, counted from the project-level interconnection records of Pacific"
        " Gas and Electric, Southern California Edison and San Diego Gas & Electric.\n"
        "\n"
        "California is the largest US residential solar and storage market, and every "
        "system names its equipment. Enphase's and SolarEdge's share of the month's "
        "inverters and Sunrun's and Tesla's installations are counted here about six "
        "weeks after the month, a quarter or two before the companies report shipments "
        "and deployments.\n"
        "\n"
        "Request a listing and each row says which role it counts: ``inverter_systems``, "
        "``module_systems`` or ``installer_systems``, with the capacity beside each.",
        (
            ("namespace", "path", True, "str", "string", False, None, None, 281),
            ("identifier", "path", True, "str", "string", False, None, None, 277),
            ("from_date", "query", True, "DateLike", "date", False, None, None, 39),
            ("market", "query", False, "str", "string", False, None, None, 81),
            ("to_date", "query", False, "DateLike", "date", False, None, None, 27),
            ("series", "query", False, "str", "string", False, None, None, 127),
            ("source", "query", False, "str", "string", False, None, None, 171),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("trader", "quant", "developer"),
        (),
        True,
        True,
        ("stock", ("namespace", "identifier"), "altdata"),
        "solar_interconnections",
    ),
    (
        "stock_altdata_space_launches_retrieve",
        "GET",
        "/api/v11/stock/{namespace}/{identifier}/altdata/space_launches/",
        "retail",
        "Orbital launches by provider and satellites in orbit by constellation.",
        "Orbital launches per launch provider each month, with how many succeeded and "
        "failed, and for the large satellite constellations the satellites launched, "
        "reentered and in orbit, from Jonathan McDowell's General Catalog of Artificial "
        "Space Objects (GCAT).\n"
        "\n"
        "Launch cadence is the number rocket companies guide on and are valued on, and it"
        " is public the day a rocket flies, weeks before the quarter is reported. The "
        "count of satellites in orbit is the capacity a constellation operator has to "
        "sell. Rocket Lab flew 19 orbital launches in the first eleven months of 2026; "
        "Amazon Leo, the constellation Amazon called Kuiper until November 2025, stood at"
        " 428 satellites in orbit.\n"
        "\n"
        "Request it for Rocket Lab or SpaceX and you get its launches (and for SpaceX the"
        " Starlink constellation), for Amazon the Amazon Leo constellation, for AST "
        "SpaceMobile, Iridium, Globalstar, Planet Labs or Spire their satellites.",
        (
            ("namespace", "path", True, "str", "string", False, None, None, 281),
            ("identifier", "path", True, "str", "string", False, None, None, 277),
            ("from_date", "query", True, "DateLike", "date", False, None, None, 39),
            ("market", "query", False, "str", "string", False, None, None, 71),
            ("to_date", "query", False, "DateLike", "date", False, None, None, 27),
            ("series", "query", False, "str", "string", False, None, None, 141),
            ("source", "query", False, "str", "string", False, None, None, 222),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("trader", "quant", "developer"),
        (),
        True,
        True,
        ("stock", ("namespace", "identifier"), "altdata"),
        "space_launches",
    ),
    (
        "stock_altdata_telecom_subscribers_retrieve",
        "GET",
        "/api/v11/stock/{namespace}/{identifier}/altdata/telecom_subscribers/",
        "retail",
        "Telecom subscribers and number portability.",
        "Subscribers per telecom operator and the number-portability counts that are a "
        "regulator's public churn number, from the Telecom Regulatory Authority of India "
        "and Spain's competition and markets regulator, the CNMC.\n"
        "\n"
        "India's monthly release carries broadband subscribers for Reliance Jio, Bharti "
        "Airtel and Vodafone Idea four to eight weeks before their quarterly subscriber "
        "and ARPU disclosures. The CNMC file states, per operator, how many mobile "
        "numbers were ported in and out each month since 2007: net ports are what a price"
        " war looks like before it reaches a quarterly report, for Telefonica, the "
        "MasOrange joint venture, Vodafone Spain and Digi.\n"
        "\n"
        "Whole-market line counts are published beside the operators, so a line count can"
        " be read as a share of its market in one call.",
        (
            ("namespace", "path", True, "str", "string", False, None, None, 281),
            ("identifier", "path", True, "str", "string", False, None, None, 277),
            ("from_date", "query", True, "DateLike", "date", False, None, None, 39),
            ("market", "query", False, "str", "string", False, None, None, 70),
            ("to_date", "query", False, "DateLike", "date", False, None, None, 27),
            ("series", "query", False, "str", "string", False, None, None, 94),
            ("source", "query", False, "str", "string", False, None, None, 230),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("trader", "quant", "developer"),
        (),
        True,
        True,
        ("stock", ("namespace", "identifier"), "altdata"),
        "telecom_subscribers",
    ),
    (
        "stock_altdata_transit_ridership_retrieve",
        "GET",
        "/api/v11/stock/{namespace}/{identifier}/altdata/transit_ridership/",
        "retail",
        "Public transport passenger journeys by operator.",
        "Passenger journeys carried each month by every public transport operator in Hong"
        " Kong, from the Transport Department's Monthly Traffic and Transport Digest: the"
        " franchised bus companies, the MTR lines, the Airport Express and Light Rail, "
        "the tram and the ferries.\n"
        "\n"
        "Two listed companies sit behind it. MTR Corporation runs the railway, the "
        "Airport Express, Light Rail and its feeder buses in the north-west New "
        "Territories; Transport International Holdings owns Kowloon Motor Bus and Long "
        "Win Bus outright. Both report half-yearly, and the department publishes their "
        "patronage every month.\n"
        "\n"
        "Request it for MTR Corporation and you get its journeys in total and for each "
        "line group separately, so airport traffic can be read apart from the domestic "
        "railway.",
        (
            ("namespace", "path", True, "str", "string", False, None, None, 281),
            ("identifier", "path", True, "str", "string", False, None, None, 277),
            ("from_date", "query", True, "DateLike", "date", False, None, None, 39),
            ("market", "query", False, "str", "string", False, None, None, 73),
            ("to_date", "query", False, "DateLike", "date", False, None, None, 27),
            ("series", "query", False, "str", "string", False, None, None, 143),
            ("source", "query", False, "str", "string", False, None, None, 201),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("trader", "quant", "developer"),
        (),
        True,
        True,
        ("stock", ("namespace", "identifier"), "altdata"),
        "transit_ridership",
    ),
    (
        "stock_altdata_vehicle_registrations_retrieve",
        "GET",
        "/api/v11/stock/{namespace}/{identifier}/altdata/vehicle_registrations/",
        "retail",
        "New vehicle registrations by manufacturer.",
        "New-car registrations by manufacturer, from the national authority that licenses"
        " the vehicle, across 30 markets. Every car sold has to be registered before it "
        "can be driven, the registry records who made it, and most registries publish "
        "that breakdown within weeks of the month closing. It is the closest thing to a "
        "unit-sales tape the automotive sector has - and none of it comes from the "
        "carmaker.\n"
        "\n"
        "That is where the lead comes from. Volkswagen's German registrations for July "
        "are a count of actual cars, published by the Kraftfahrt-Bundesamt in August, "
        "against a Q3 statement that lands in late October. When a marque turns in six "
        "European registers at once, the turn is in this data a quarter before it is in "
        "an earnings call.\n"
        "\n"
        "Request it for one listing and you get every market ORTEX counts that company in"
        " - Germany, the UK, Spain, Italy, Poland, Japan, India, Australia and more - "
        "with each row naming its own register, so a single call is enough to build the "
        "whole picture. Registrations map by exposure rather than by name: a marque's "
        "volumes attach to the listed parent that owns it, so Skoda and SEAT count "
        "towards Volkswagen Group where the series is reported at group level.",
        (
            ("namespace", "path", True, "str", "string", False, None, None, 281),
            ("identifier", "path", True, "str", "string", False, None, None, 277),
            ("from_date", "query", True, "DateLike", "date", False, None, None, 39),
            ("market", "query", False, "str", "string", False, None, None, 59),
            ("to_date", "query", False, "DateLike", "date", False, None, None, 27),
            ("series", "query", False, "str", "string", False, None, None, 99),
            ("source", "query", False, "str", "string", False, None, None, 164),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("trader", "quant", "developer"),
        (),
        True,
        True,
        ("stock", ("namespace", "identifier"), "altdata"),
        "vehicle_registrations",
    ),
    (
        "stock_altdata_vehicle_safety_retrieve",
        "GET",
        "/api/v11/stock/{namespace}/{identifier}/altdata/vehicle_safety/",
        "retail",
        "Vehicle safety complaints, recalls and investigations.",
        "Vehicle safety complaints, recall campaigns and defect investigations from the "
        "US National Highway Traffic Safety Administration, daily, by vehicle make and "
        "mapped to the listed group that owns the brand. Owners file complaints with the "
        "regulator directly, manufacturers must file every safety recall with it, and it "
        "publishes both the next morning.\n"
        "\n"
        "The sequence is the edge. A defect shows up first as owner complaints - above "
        "all complaints reporting a crash, a fire or an injury - then as an investigation"
        " the regulator opens, and often months later as a recall and a warranty charge "
        "in the company's results. Each step is public here the day it happens.\n"
        "\n"
        "Makes map to their group, so a request for General Motors returns Chevrolet, "
        "GMC, Cadillac and Buick together, each row naming its make.",
        (
            ("namespace", "path", True, "str", "string", False, None, None, 281),
            ("identifier", "path", True, "str", "string", False, None, None, 277),
            ("from_date", "query", True, "DateLike", "date", False, None, None, 39),
            ("market", "query", False, "str", "string", False, None, None, 86),
            ("to_date", "query", False, "DateLike", "date", False, None, None, 27),
            ("series", "query", False, "str", "string", False, None, None, 106),
            ("source", "query", False, "str", "string", False, None, None, 206),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("trader", "quant", "developer"),
        (),
        True,
        True,
        ("stock", ("namespace", "identifier"), "altdata"),
        "vehicle_safety",
    ),
    (
        "stock_availability_retrieve",
        "GET",
        "/api/v11/stock/{namespace}/{identifier}/short/availability/",
        "retail",
        "Availability.",
        "Access detailed insights into share availability for short selling. This "
        "endpoint offers transparency into the estimated number of shares still available"
        " to borrow (shares already on loan are excluded) and how that compares to "
        "current borrowing, helping you gauge market supply dynamics.",
        (
            ("namespace", "path", True, "str", "string", False, None, None, 281),
            ("identifier", "path", True, "str", "string", False, None, None, 277),
            ("from_date", "query", True, "DateLike", "date", False, None, None, 39),
            ("to_date", "query", False, "DateLike", "date", False, None, None, 27),
            ("split_adjusted", "query", False, "bool", "boolean", False, None, True, 284),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("trader", "quant", "developer"),
        (),
        True,
        True,
        ("stock", ("namespace", "identifier"), "short"),
        "availability",
    ),
    (
        "stock_buybacks_executions_retrieve",
        "GET",
        "/api/v11/stock/{namespace}/{identifier}/buybacks/executions/",
        "retail",
        "Buybacks.",
        "API to retrieve executed share buybacks for a given ticker on a given exchange.\n"
        "\n"
        "This API returns what a company actually spent repurchasing its own stock, per "
        "fiscal quarter, together with the number of shares repurchased and how much "
        "repurchase authorization remains. Figures are read from the company's own "
        "filings.\n"
        "\n"
        "This is executed activity, not an announcement. A buyback authorization is a "
        "statement of intent, and a large share of announced programmes are never fully "
        "executed, so a company with a large announced programme may appear here with "
        "little or no spend. Announced programmes are served by the Corporate Actions "
        "events endpoint.",
        (
            ("namespace", "path", True, "str", "string", False, None, None, 281),
            ("identifier", "path", True, "str", "string", False, None, None, 277),
            ("from_date", "query", True, "DateLike", "date", False, None, None, 39),
            ("to_date", "query", False, "DateLike", "date", False, None, None, 27),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("trader", "quant", "developer"),
        (),
        True,
        True,
        ("stock", ("namespace", "identifier"), "buybacks"),
        "executions",
    ),
    (
        "stock_corporate_actions_events_retrieve",
        "GET",
        "/api/v11/stock/{namespace}/{identifier}/corporate_actions/events/",
        "retail",
        "Corporate Actions.",
        "API to retrieve a typed corporate-actions event timeline for a given ticker on a"
        " given exchange.\n"
        "\n"
        "This API merges every corporate-action family ORTEX tracks into one feed, sorted"
        " by event date (most recent first): stock splits (with lifecycle dates and "
        "ratio), dividends (including specials), M&A deals, spin-offs, buyback programs, "
        "index constituent changes, and lock-up expiries. Announced future events are "
        "included, so upcoming ex-dates appear alongside the historical record.",
        (
            ("namespace", "path", True, "str", "string", False, None, None, 281),
            ("identifier", "path", True, "str", "string", False, None, None, 277),
            ("from_date", "query", True, "DateLike", "date", False, None, None, 39),
            ("to_date", "query", False, "DateLike", "date", False, None, None, 27),
            ("types", "query", False, "str", "string", False, None, None, 7),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("trader", "quant", "developer"),
        (),
        True,
        True,
        ("stock", ("namespace", "identifier"), "corporate_actions"),
        "events",
    ),
    (
        "stock_ctb_retrieve",
        "GET",
        "/api/v11/stock/{namespace}/{identifier}/short/ctb/",
        "retail",
        "Cost To Borrow.",
        "Unlock a detailed view of the cost to borrow securities. This endpoint provides "
        "rich and actionable insights into the security lending fees associated with "
        "short selling and offers you a clear perspective on market behavior.\n"
        "\n"
        "Either rate (``costToBorrowAll``, ``costToBorrowNew``) can be ``null`` on a date"
        " the other is available for.",
        (
            ("namespace", "path", True, "str", "string", False, None, None, 281),
            ("identifier", "path", True, "str", "string", False, None, None, 277),
            ("from_date", "query", True, "DateLike", "date", False, None, None, 39),
            ("to_date", "query", False, "DateLike", "date", False, None, None, 27),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("trader", "quant", "developer"),
        (),
        True,
        True,
        ("stock", ("namespace", "identifier"), "short"),
        "ctb",
    ),
    (
        "stock_dividends_forecast_history_retrieve",
        "GET",
        "/api/v11/stock/{namespace}/{identifier}/dividends/forecast_history/",
        "retail",
        "Dividend forecast history.",
        "Past ORTEX dividend forecasts for one listing, each beside what the company then"
        " declared. Every row is one event: the forecast as we made it at the chosen "
        "horizon, the declaration that resolved it, and whether the forecast was right. "
        "These are the same rows the published dividend scorecard is computed from.",
        (
            ("namespace", "path", True, "str", "string", False, None, None, 281),
            ("identifier", "path", True, "str", "string", False, None, None, 277),
            ("from_date", "query", True, "DateLike", "date", False, None, None, 39),
            ("to_date", "query", False, "DateLike", "date", False, None, None, 27),
            (
                "horizon",
                "query",
                False,
                "Literal['d1', 'd30', 'd7', 'd90', 'first']",
                "string",
                False,
                (
                    "d1",
                    "d30",
                    "d7",
                    "d90",
                    "first",
                ),
                "d30",
                268,
            ),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("trader", "quant", "developer"),
        (),
        True,
        True,
        ("stock", ("namespace", "identifier"), "dividends"),
        "forecast_history",
    ),
    (
        "stock_dividends_forecast_retrieve",
        "GET",
        "/api/v11/stock/{namespace}/{identifier}/dividends/forecast/",
        "retail",
        "Dividend forecast.",
        "An ORTEX dividend forecast is our expectation for one future dividend of one "
        "listing: when it will be declared, its ex-date, record date and pay date, and "
        "how much it will be. ORTEX forecasts every dividend-paying listing it covers and"
        " updates the forecasts every day from the listing's own payment history, its "
        "reported results and the market it trades in. Once the company declares the "
        "dividend, the row shows the declared amount, and the forecast it replaced in "
        "forecastBeforeDeclaration.\n"
        "\n"
        "This endpoint returns the listing's next events, nearest first: four by default,"
        " up to 24 with num_events. Declared events stay in the list until their ex-date "
        "has passed.",
        (
            ("namespace", "path", True, "str", "string", False, None, None, 281),
            ("identifier", "path", True, "str", "string", False, None, None, 277),
            ("num_events", "query", False, "int", "integer", False, None, 4, 17),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("trader", "quant", "developer"),
        (),
        True,
        True,
        ("stock", ("namespace", "identifier"), "dividends"),
        "forecast",
    ),
    (
        "stock_dividends_history_retrieve",
        "GET",
        "/api/v11/stock/{namespace}/{identifier}/dividends/history/",
        "retail",
        "Dividends.",
        "API to retrieve dividend events for a given ticker on a given exchange.\n"
        "\n"
        "This API returns the full dividend history for the instrument - ex-date, pay "
        "date, record date, announcement date, the dividend amount (with net and gross "
        "amounts where reported), the payment currency, the payment frequency, and the "
        "dividend type. Announced future dividends are included, so upcoming ex-dates and"
        " pay dates appear alongside the historical record.",
        (
            ("namespace", "path", True, "str", "string", False, None, None, 281),
            ("identifier", "path", True, "str", "string", False, None, None, 277),
            ("from_date", "query", True, "DateLike", "date", False, None, None, 39),
            ("to_date", "query", False, "DateLike", "date", False, None, None, 27),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("trader", "quant", "developer"),
        (),
        True,
        True,
        ("stock", ("namespace", "identifier"), "dividends"),
        "history",
    ),
    (
        "stock_earnings_retrieve",
        "GET",
        "/api/v11/stock/{namespace}/{identifier}/events/earnings/",
        "retail",
        "Company Earnings.",
        "Earnings announcements for the company behind one instrument - past results and "
        "scheduled upcoming dates - with the announcement time where the company has "
        "published one.",
        (
            ("namespace", "path", True, "str", "string", False, None, None, 281),
            ("identifier", "path", True, "str", "string", False, None, None, 277),
            ("from_date", "query", True, "DateLike", "date", False, None, None, 39),
            ("to_date", "query", False, "DateLike", "date", False, None, None, 27),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("trader", "quant", "developer"),
        (),
        True,
        True,
        ("stock", ("namespace", "identifier"), "events"),
        "earnings",
    ),
    (
        "stock_esma_positions_retrieve",
        "GET",
        "/api/v11/stock/{namespace}/{identifier}/short/esma_positions/",
        "retail",
        "ESMA Positions.",
        "API to retrieve the publicly disclosed short positions in a given ticker on a "
        "given exchange.\n"
        "\n"
        "Under the European short-selling regime, a holder whose net short position in a "
        "company reaches 0.5% of its issued share capital must disclose it publicly, and "
        "disclose again at every 0.1% step until it falls back below 0.5%. These are "
        "those public disclosures, one row per holder per position - disclosed figures, "
        "not a model, and not the ORTEX short-interest estimate.\n"
        "\n"
        "Positions below the 0.5% threshold are never disclosed, so the sum of these "
        "positions is a floor on the short interest in a stock, not the total.\n"
        "\n"
        "Since 13 July 2026 the UK regulator publishes a single aggregated net short "
        "position per issuer instead of per-holder positions; UK listings therefore show "
        'one "All Holders (Aggregate)" position.',
        (
            ("namespace", "path", True, "str", "string", False, None, None, 281),
            ("identifier", "path", True, "str", "string", False, None, None, 277),
            ("from_date", "query", True, "DateLike", "date", False, None, None, 39),
            ("to_date", "query", False, "DateLike", "date", False, None, None, 27),
            ("split_adjusted", "query", False, "bool", "boolean", False, None, True, 284),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("trader", "quant", "developer"),
        (),
        True,
        True,
        ("stock", ("namespace", "identifier"), "short"),
        "esma_positions",
    ),
    (
        "stock_estimates_analyst_actions_retrieve",
        "GET",
        "/api/v11/stock/{namespace}/{identifier}/estimates/analyst_actions/",
        "retail",
        "Analyst Actions.",
        "Individual analyst actions published by contributing brokers on one stock: "
        "upgrades, downgrades, initiations of coverage, reiterations and price-target "
        "changes, from the ORTEX analyst archive (US listings, history from February "
        "2012).",
        (
            ("namespace", "path", True, "str", "string", False, None, None, 281),
            ("identifier", "path", True, "str", "string", False, None, None, 277),
            ("from_date", "query", True, "DateLike", "date", False, None, None, 39),
            ("to_date", "query", False, "DateLike", "date", False, None, None, 27),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("trader", "quant", "developer"),
        (),
        True,
        True,
        ("stock", ("namespace", "identifier"), "estimates"),
        "analyst_actions",
    ),
    (
        "stock_estimates_analyst_consensus_retrieve",
        "GET",
        "/api/v11/stock/{namespace}/{identifier}/estimates/analyst_consensus/",
        "retail",
        "Analyst Consensus.",
        "Consensus analyst recommendations and price target for a single stock over a "
        "date window: for each weekday, how many contributing brokers' analysts rate the "
        "stock buy, outperform, hold, underperform or sell (or hold no opinion), the mean"
        " recommendation score, and the consensus 12-month price target with its spread. "
        "Each row is the value as of the end of its date: a revision made during the day "
        "counts toward that day's row.\n"
        "\n"
        "Weekends carry no rows. A weekday on which nothing was revised repeats the "
        "previous one's consensus, so the series is dense and a change can be read off by"
        " comparing consecutive dates.",
        (
            ("namespace", "path", True, "str", "string", False, None, None, 281),
            ("identifier", "path", True, "str", "string", False, None, None, 277),
            ("from_date", "query", True, "DateLike", "date", False, None, None, 39),
            ("to_date", "query", False, "DateLike", "date", False, None, None, 27),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("trader", "quant", "developer"),
        (),
        True,
        True,
        ("stock", ("namespace", "identifier"), "estimates"),
        "analyst_consensus",
    ),
    (
        "stock_estimates_consensus_retrieve",
        "GET",
        "/api/v11/stock/{namespace}/{identifier}/estimates/consensus/",
        "retail",
        "Consensus Estimates.",
        "Analyst consensus estimates for a single stock over a date window: for each "
        "weekday, the consensus EPS, revenue and EBITDA for each open forecast period as "
        "it stood that day. Weekends carry no rows (consensus is observed on weekdays); a"
        " weekday on which no estimate was revised repeats the previous one's consensus, "
        "so the series is dense and a change can be read off by comparing consecutive "
        "dates.\n"
        "\n"
        "A response holds several rows per date, one per open forecast period - up to "
        "four fiscal years, eight fiscal quarters and four calendar years ahead, and any "
        "period that has ended but is not yet reported. Every row states its period on "
        "both the fiscal and the calendar basis, because the two disagree for most "
        "companies: the quarter ending 31 December 2026 is Apple's fiscal FY27 Q1 and "
        "Microsoft's fiscal FY27 Q2. Use the calendar columns to compare across companies"
        " and the fiscal ones to line up against a company's own reporting; the period "
        "end date is the unambiguous key either way.",
        (
            ("namespace", "path", True, "str", "string", False, None, None, 281),
            ("identifier", "path", True, "str", "string", False, None, None, 277),
            ("from_date", "query", True, "DateLike", "date", False, None, None, 39),
            ("to_date", "query", False, "DateLike", "date", False, None, None, 27),
            (
                "period_type",
                "query",
                False,
                "Literal['annual', 'calendar_year', 'quarterly']",
                "string",
                False,
                (
                    "annual",
                    "calendar_year",
                    "quarterly",
                ),
                None,
                290,
            ),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("trader", "quant", "developer"),
        (),
        True,
        True,
        ("stock", ("namespace", "identifier"), "estimates"),
        "consensus",
    ),
    (
        "stock_estimates_reported_results_retrieve",
        "GET",
        "/api/v11/stock/{namespace}/{identifier}/estimates/reported_results/",
        "retail",
        "Reported Results.",
        "Reported results for a single stock: one row for each fiscal period the company "
        "reported inside the date window, with its reported EPS, revenue and EBITDA and "
        "the time the results were published.\n"
        "\n"
        "The figures are on the same basis as the Consensus Estimates endpoint (EPS "
        "normalized, not GAAP, and adjusted for later share splits), so a reported figure"
        " and the consensus for its period can be compared directly to measure an "
        "earnings surprise.",
        (
            ("namespace", "path", True, "str", "string", False, None, None, 281),
            ("identifier", "path", True, "str", "string", False, None, None, 277),
            ("from_date", "query", True, "DateLike", "date", False, None, None, 39),
            ("to_date", "query", False, "DateLike", "date", False, None, None, 27),
            (
                "period_type",
                "query",
                False,
                "Literal['annual', 'calendar_year', 'quarterly']",
                "string",
                False,
                (
                    "annual",
                    "calendar_year",
                    "quarterly",
                ),
                None,
                290,
            ),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("trader", "quant", "developer"),
        (),
        True,
        True,
        ("stock", ("namespace", "identifier"), "estimates"),
        "reported_results",
    ),
    (
        "stock_fundamentals_balance_retrieve",
        "GET",
        "/api/v11/stock/{namespace}/{identifier}/fundamentals/balance/",
        "retail",
        "Balance Statement.",
        "The balance sheet for one reporting period: assets, liabilities and equity.",
        (
            ("namespace", "path", True, "str", "string", False, None, None, 281),
            ("identifier", "path", True, "str", "string", False, None, None, 277),
            ("period", "query", True, "str", "string", False, None, None, 274),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("trader", "quant", "developer"),
        (),
        True,
        True,
        ("stock", ("namespace", "identifier"), "fundamentals"),
        "balance",
    ),
    (
        "stock_fundamentals_cash_retrieve",
        "GET",
        "/api/v11/stock/{namespace}/{identifier}/fundamentals/cash/",
        "retail",
        "Cash Flow Statement.",
        "The cash flow statement for one reporting period: operating, investing and financing activity.",
        (
            ("namespace", "path", True, "str", "string", False, None, None, 281),
            ("identifier", "path", True, "str", "string", False, None, None, 277),
            ("period", "query", True, "str", "string", False, None, None, 274),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("trader", "quant", "developer"),
        (),
        True,
        True,
        ("stock", ("namespace", "identifier"), "fundamentals"),
        "cash",
    ),
    (
        "stock_fundamentals_income_retrieve",
        "GET",
        "/api/v11/stock/{namespace}/{identifier}/fundamentals/income/",
        "retail",
        "Income Statement.",
        "The income statement for one reporting period: revenue down to earnings per share.",
        (
            ("namespace", "path", True, "str", "string", False, None, None, 281),
            ("identifier", "path", True, "str", "string", False, None, None, 277),
            ("period", "query", True, "str", "string", False, None, None, 274),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("trader", "quant", "developer"),
        (),
        True,
        True,
        ("stock", ("namespace", "identifier"), "fundamentals"),
        "income",
    ),
    (
        "stock_fundamentals_ratios_retrieve",
        "GET",
        "/api/v11/stock/{namespace}/{identifier}/fundamentals/ratios/",
        "retail",
        "Financial Ratios.",
        "Margin, return, efficiency and leverage ratios derived from a company's financials for one reporting period.",
        (
            ("namespace", "path", True, "str", "string", False, None, None, 281),
            ("identifier", "path", True, "str", "string", False, None, None, 277),
            ("period", "query", True, "str", "string", False, None, None, 274),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("trader", "quant", "developer"),
        (),
        True,
        True,
        ("stock", ("namespace", "identifier"), "fundamentals"),
        "ratios",
    ),
    (
        "stock_fundamentals_summary_retrieve",
        "GET",
        "/api/v11/stock/{namespace}/{identifier}/fundamentals/summary/",
        "retail",
        "Summary.",
        "A one-page snapshot of a company's core financials for one reporting period: "
        "growth, margins, valuation multiples, leverage and cash flow.",
        (
            ("namespace", "path", True, "str", "string", False, None, None, 281),
            ("identifier", "path", True, "str", "string", False, None, None, 277),
            ("period", "query", True, "str", "string", False, None, None, 274),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("trader", "quant", "developer"),
        (),
        True,
        True,
        ("stock", ("namespace", "identifier"), "fundamentals"),
        "summary",
    ),
    (
        "stock_fundamentals_valuation_retrieve",
        "GET",
        "/api/v11/stock/{namespace}/{identifier}/fundamentals/valuation/",
        "retail",
        "Valuation Metrics.",
        "Valuation multiples for one reporting period, comparing market value to financial performance.",
        (
            ("namespace", "path", True, "str", "string", False, None, None, 281),
            ("identifier", "path", True, "str", "string", False, None, None, 277),
            ("period", "query", True, "str", "string", False, None, None, 274),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("trader", "quant", "developer"),
        (),
        True,
        True,
        ("stock", ("namespace", "identifier"), "fundamentals"),
        "valuation",
    ),
    (
        "stock_government_trades_retrieve",
        "GET",
        "/api/v11/stock/{namespace}/{identifier}/events/government_trades/",
        "retail",
        "US Government Trades for a Stock.",
        "Public securities transactions in one stock disclosed by members of the US "
        "government - congressional STOCK Act filings, executive-branch OGE Form 278-T "
        "reports and federal judges' periodic transaction reports.",
        (
            ("namespace", "path", True, "str", "string", False, None, None, 281),
            ("identifier", "path", True, "str", "string", False, None, None, 277),
            ("from_date", "query", True, "DateLike", "date", False, None, None, 39),
            ("to_date", "query", False, "DateLike", "date", False, None, None, 27),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("trader", "quant", "developer"),
        (),
        True,
        True,
        ("stock", ("namespace", "identifier"), "events"),
        "government_trades",
    ),
    (
        "stock_insiders_form144_retrieve",
        "GET",
        "/api/v11/stock/{namespace}/{identifier}/insiders/form144/",
        "retail",
        "Form 144 Proposed Sales for a Stock.",
        "SEC Form 144 notices of proposed sales on the company behind one listing, newest"
        " filing first.\n"
        "\n"
        "A Form 144 names the issuer, so every listing of the company returns the same "
        "notices. Each row carries the ids of the listing the notice was matched to.",
        (
            ("namespace", "path", True, "str", "string", False, None, None, 281),
            ("identifier", "path", True, "str", "string", False, None, None, 277),
            ("from_date", "query", True, "DateLike", "date", False, None, None, 39),
            ("to_date", "query", False, "DateLike", "date", False, None, None, 27),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("trader", "quant", "developer"),
        (),
        True,
        True,
        ("stock", ("namespace", "identifier"), "insiders"),
        "form144",
    ),
    (
        "stock_insiders_global_transactions_retrieve",
        "GET",
        "/api/v11/stock/{namespace}/{identifier}/insiders/global_transactions/",
        "retail",
        "Global Insider Transactions for a Stock.",
        "Insider transactions from official registers outside the US and Canada on the "
        "company behind one listing, newest first. Every listing of the company answers "
        "with the same rows.",
        (
            ("namespace", "path", True, "str", "string", False, None, None, 281),
            ("identifier", "path", True, "str", "string", False, None, None, 277),
            ("from_date", "query", True, "DateLike", "date", False, None, None, 39),
            ("to_date", "query", False, "DateLike", "date", False, None, None, 27),
            ("insider_name", "query", False, "str", "string", False, None, None, 41),
            ("transaction_type", "query", False, "str", "string", False, None, None, 49),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("trader", "quant", "developer"),
        (),
        True,
        True,
        ("stock", ("namespace", "identifier"), "insiders"),
        "global_transactions",
    ),
    (
        "stock_insiders_holdings_retrieve",
        "GET",
        "/api/v11/stock/{namespace}/{identifier}/insiders/holdings/",
        "retail",
        "Insider Holdings for a Stock.",
        "Insiders' stated positions in the company behind one listing, from official "
        "registers outside the US and Canada: the latest statement per insider by "
        "default. Every listing of the company answers with the same rows.",
        (
            ("namespace", "path", True, "str", "string", False, None, None, 281),
            ("identifier", "path", True, "str", "string", False, None, None, 277),
            ("date", "query", False, "DateLike", "date", False, None, None, 252),
            ("insider_name", "query", False, "str", "string", False, None, None, 41),
            ("history", "query", False, "bool", "boolean", False, None, None, 293),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("trader", "quant", "developer"),
        (),
        True,
        True,
        ("stock", ("namespace", "identifier"), "insiders"),
        "holdings",
    ),
    (
        "stock_insiders_transactions_retrieve",
        "GET",
        "/api/v11/stock/{namespace}/{identifier}/insiders/transactions/",
        "retail",
        "Insider Transactions for a Stock.",
        "Form 3/4/5 insider transactions on the company behind one listing, newest filing"
        " first, from ORTEX's own EDGAR ingestion. Every listing of the company answers "
        "with the same transactions.",
        (
            ("namespace", "path", True, "str", "string", False, None, None, 281),
            ("identifier", "path", True, "str", "string", False, None, None, 277),
            ("from_date", "query", True, "DateLike", "date", False, None, None, 39),
            ("to_date", "query", False, "DateLike", "date", False, None, None, 27),
            ("transaction_code", "query", False, "str", "string", False, None, None, 254),
            ("insider_name", "query", False, "str", "string", False, None, None, 41),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("trader", "quant", "developer"),
        (),
        True,
        True,
        ("stock", ("namespace", "identifier"), "insiders"),
        "transactions",
    ),
    (
        "stock_market_intelligence_content_retrieve",
        "GET",
        "/api/v11/stock/{namespace}/{identifier}/market_intelligence/content/",
        "retail",
        "Content for a Stock.",
        "ORTEX Market Intelligence content about one instrument - pulses, weekly digests,"
        " trader notes, earnings previews, convergence reports and market commentary - "
        "published inside a date window, newest first.\n"
        "\n"
        "Content matches when the instrument is its primary subject or when its body "
        "mentions the instrument, so digests and commentary that referenced it in passing"
        " are included. Each row names its own primary instrument, which is not always "
        "the one you asked for.\n"
        "\n"
        "Free of charge, like the feed.",
        (
            ("namespace", "path", True, "str", "string", False, None, None, 281),
            ("identifier", "path", True, "str", "string", False, None, None, 277),
            ("from_date", "query", True, "DateLike", "date", False, None, None, 39),
            ("to_date", "query", False, "DateLike", "date", False, None, None, 27),
            ("content_type", "query", False, "str", "string", False, None, None, 247),
            ("pulse_type", "query", False, "str", "string", False, None, None, 248),
            ("content_theme", "query", False, "str", "string", False, None, None, 246),
            ("severity", "query", False, "str", "string", False, None, None, 245),
            ("topics", "query", False, "str", "string", False, None, None, 9),
            ("q", "query", False, "str", "string", False, None, None, 14),
            ("include", "query", False, "str", "string", False, None, None, 8),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("trader", "quant", "developer"),
        (),
        False,
        False,
        ("stock", ("namespace", "identifier"), "market_intelligence"),
        "content",
    ),
    (
        "stock_official_short_interest_retrieve",
        "GET",
        "/api/v11/stock/{namespace}/{identifier}/short/official_short_interest/",
        "retail",
        "Official Short Interest.",
        "API to retrieve official short interest for a given ticker on a given exchange.\n"
        "\n"
        "Official short interest is the short position reported by the exchange or "
        "regulator for a settlement date - FINRA in the United States, and the equivalent"
        " official feeds for Canada, Australia and Hong Kong. It is a disclosed figure, "
        "not a model.\n"
        "\n"
        "It is not the ORTEX short-interest estimate served by the Short Interest "
        "endpoint. The estimate is daily and current; the official figure is published "
        "only on the market's reporting schedule (twice a month in the United States and "
        "Canada) and reaches the public roughly a week or more after the settlement date "
        "it describes. The two routinely differ, and a gap between them is information, "
        "not an error.",
        (
            ("namespace", "path", True, "str", "string", False, None, None, 281),
            ("identifier", "path", True, "str", "string", False, None, None, 277),
            ("from_date", "query", True, "DateLike", "date", False, None, None, 39),
            ("to_date", "query", False, "DateLike", "date", False, None, None, 27),
            ("split_adjusted", "query", False, "bool", "boolean", False, None, True, 284),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("trader", "quant", "developer"),
        (),
        True,
        True,
        ("stock", ("namespace", "identifier"), "short"),
        "official_short_interest",
    ),
    (
        "stock_options_chain_retrieve",
        "GET",
        "/api/v11/stock/{namespace}/{identifier}/options/chain/",
        "retail",
        "Option Chain.",
        "Retrieve the complete option chain for a ticker on one expiry date.",
        (
            ("namespace", "path", True, "str", "string", False, None, None, 281),
            ("identifier", "path", True, "str", "string", False, None, None, 277),
            ("expiry", "query", True, "DateLike", "date", False, None, None, 264),
            ("date", "query", False, "DateLike", "date", False, None, None, 252),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("trader", "quant", "developer"),
        ("options",),
        True,
        True,
        ("stock", ("namespace", "identifier"), "options"),
        "chain",
    ),
    (
        "stock_options_details_retrieve",
        "GET",
        "/api/v11/stock/{namespace}/{identifier}/options/details/",
        "retail",
        "Option Details.",
        "Retrieve one option-data field for a ticker, listed by expiry date and then "
        "strike price. Select the field with the required 'parameter_name' query "
        "parameter.",
        (
            ("namespace", "path", True, "str", "string", False, None, None, 281),
            ("identifier", "path", True, "str", "string", False, None, None, 277),
            (
                "parameter_name",
                "query",
                True,
                "Literal['ask_price', 'ask_size', 'bid_price', 'bid_size', 'delta', 'gamma', "
                "'implied_vol', 'last_price', 'last_size', 'oi', 'put_call_oi_ratio', "
                "'put_call_volume_ratio', 'rho', 'theta', 'vega', 'volume']",
                "string",
                False,
                (
                    "ask_price",
                    "ask_size",
                    "bid_price",
                    "bid_size",
                    "delta",
                    "gamma",
                    "implied_vol",
                    "last_price",
                    "last_size",
                    "oi",
                    "put_call_oi_ratio",
                    "put_call_volume_ratio",
                    "rho",
                    "theta",
                    "vega",
                    "volume",
                ),
                None,
                271,
            ),
            ("date", "query", False, "DateLike", "date", False, None, None, 252),
            ("num_strikes", "query", False, "int", "integer", False, None, None, 52),
            ("all_data", "query", False, "bool", "boolean", False, None, None, 258),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("trader", "quant", "developer"),
        ("options",),
        True,
        True,
        ("stock", ("namespace", "identifier"), "options"),
        "details",
    ),
    (
        "stock_options_expiries_retrieve",
        "GET",
        "/api/v11/stock/{namespace}/{identifier}/options/expiries/",
        "retail",
        "Option Expiries.",
        "Retrieve every tradeable option expiry date for a ticker. Two kinds of date are "
        "left out: expiries backed by only a strike or two, which are a data artifact "
        "rather than a real listing, and expiries whose contracts are all unquoted - they"
        " carry open interest but have no bid or ask, so no chain, price or implied "
        "volatility exists for them.",
        (
            ("namespace", "path", True, "str", "string", False, None, None, 281),
            ("identifier", "path", True, "str", "string", False, None, None, 277),
            ("from_date", "query", True, "DateLike", "date", False, None, None, 39),
            ("date", "query", False, "DateLike", "date", False, None, None, 252),
            ("to_date", "query", False, "DateLike", "date", False, None, None, 27),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("trader", "quant", "developer"),
        ("options",),
        True,
        True,
        ("stock", ("namespace", "identifier"), "options"),
        "expiries",
    ),
    (
        "stock_options_flow_retrieve",
        "GET",
        "/api/v11/stock/{namespace}/{identifier}/options/flow/",
        "retail",
        "Options Flow.",
        "Every options flow print on one underlying - sweeps, blocks and large prints - "
        "with the quote it traded against and whether the buyer or the seller initiated "
        "it.\n"
        "\n"
        "Use from_date and to_date to select the US/Eastern sessions (at most 31 days per"
        " request); rows are oldest first.",
        (
            ("namespace", "path", True, "str", "string", False, None, None, 281),
            ("identifier", "path", True, "str", "string", False, None, None, 277),
            ("from_date", "query", True, "DateLike", "date", False, None, None, 39),
            ("to_date", "query", False, "DateLike", "date", False, None, None, 27),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("trader", "quant", "developer"),
        ("options",),
        True,
        True,
        ("stock", ("namespace", "identifier"), "options"),
        "flow",
    ),
    (
        "stock_options_flow_summary_retrieve",
        "GET",
        "/api/v11/stock/{namespace}/{identifier}/options/flow_summary/",
        "retail",
        "Options Flow Summary.",
        "One row per session summarizing the options flow on one underlying: how many "
        "sweeps, blocks and large prints, how much premium, how much of it the buyer or "
        "the seller initiated, and the ORTEX directional flow score.\n"
        "\n"
        "Use from_date and to_date to select the US/Eastern sessions (at most 92 days per"
        " request).",
        (
            ("namespace", "path", True, "str", "string", False, None, None, 281),
            ("identifier", "path", True, "str", "string", False, None, None, 277),
            ("from_date", "query", True, "DateLike", "date", False, None, None, 39),
            ("to_date", "query", False, "DateLike", "date", False, None, None, 27),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("trader", "quant", "developer"),
        ("options",),
        True,
        True,
        ("stock", ("namespace", "identifier"), "options"),
        "flow_summary",
    ),
    (
        "stock_options_moneyness_ts_retrieve",
        "GET",
        "/api/v11/stock/{namespace}/{identifier}/options/moneyness_ts/",
        "retail",
        "Option Moneyness TimeSeries.",
        "Track the out-of-the-money (OTM) share of a ticker's options open interest and "
        "volume, day by day.\n"
        "\n"
        "A call is out-of-the-money when its strike is above the closing price on that "
        "date; a put when its strike is below it. All expiries are included, and each "
        "percentage is measured against that side's total open interest (or volume) for "
        "the same date.\n"
        "\n"
        "The ticker in the path names the listing that held it on from_date (or to_date "
        "when from_date is omitted), so a reused or renamed ticker returns the instrument"
        " that traded under it in your window.",
        (
            ("namespace", "path", True, "str", "string", False, None, None, 281),
            ("identifier", "path", True, "str", "string", False, None, None, 277),
            ("from_date", "query", True, "DateLike", "date", False, None, None, 39),
            ("to_date", "query", False, "DateLike", "date", False, None, None, 27),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("trader", "quant", "developer"),
        ("options",),
        True,
        True,
        ("stock", ("namespace", "identifier"), "options"),
        "moneyness_ts",
    ),
    (
        "stock_options_open_interest_ts_retrieve",
        "GET",
        "/api/v11/stock/{namespace}/{identifier}/options/open_interest_ts/",
        "retail",
        "Option Open Interest TimeSeries.",
        "Track a ticker's options open interest day by day: total open interest across "
        "all of its listed calls, all of its listed puts, and the two together.\n"
        "\n"
        "History runs from January 2012 for US-listed options, with a gap from July 2012 "
        "to March 2013 where the source chains are missing. The last three months are "
        "recalculated several times a day, so recent rows can be revised.",
        (
            ("namespace", "path", True, "str", "string", False, None, None, 281),
            ("identifier", "path", True, "str", "string", False, None, None, 277),
            ("from_date", "query", True, "DateLike", "date", False, None, None, 39),
            ("to_date", "query", False, "DateLike", "date", False, None, None, 27),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("trader", "quant", "developer"),
        ("options",),
        True,
        True,
        ("stock", ("namespace", "identifier"), "options"),
        "open_interest_ts",
    ),
    (
        "stock_options_pcr_retrieve",
        "GET",
        "/api/v11/stock/{namespace}/{identifier}/options/pcr/",
        "retail",
        "Option PCR Sentiment.",
        "Compare a ticker's put/call ratio, by open interest and by volume, across the "
        "most recent option-data snapshot, the trading day before it, and a week before "
        "that.",
        (
            ("namespace", "path", True, "str", "string", False, None, None, 281),
            ("identifier", "path", True, "str", "string", False, None, None, 277),
            ("date", "query", False, "DateLike", "date", False, None, None, 252),
            ("days_fwd", "query", False, "int", "integer", False, None, None, 54),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("trader", "quant", "developer"),
        ("options",),
        True,
        True,
        ("stock", ("namespace", "identifier"), "options"),
        "pcr",
    ),
    (
        "stock_options_pcr_ts_retrieve",
        "GET",
        "/api/v11/stock/{namespace}/{identifier}/options/pcr_ts/",
        "retail",
        "Option PCR TimeSeries.",
        "Track a ticker's put/call ratio, by open interest and by volume, day by day.",
        (
            ("namespace", "path", True, "str", "string", False, None, None, 281),
            ("identifier", "path", True, "str", "string", False, None, None, 277),
            ("from_date", "query", True, "DateLike", "date", False, None, None, 39),
            ("to_date", "query", False, "DateLike", "date", False, None, None, 27),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("trader", "quant", "developer"),
        ("options",),
        True,
        True,
        ("stock", ("namespace", "identifier"), "options"),
        "pcr_ts",
    ),
    (
        "stock_peers_ranked_retrieve",
        "GET",
        "/api/v11/stock/{namespace}/{identifier}/peers/ranked/",
        "retail",
        "Peers.",
        "Identify a stock's peer companies, with each peer's latest price moves next to "
        "the stock's own. Two kinds of peer are served. Business peers (the default) are "
        "the company's closest listed competitors and comparable businesses, ranked by "
        "how close the businesses are: use them to see who a company competes with. "
        "Price-correlation peers (source=price_correlation, or source=market where "
        "enabled) are the companies whose share prices have historically moved most "
        "closely with the stock, ranked by price correlation: use them for trading and "
        "risk work. The Peers page of the ORTEX platform offers the same choice with the "
        "same default.\n"
        "\n"
        "The Peer Rating is the strength of the relationship, 0 to 100, higher being "
        "closer. For business peers it is how close the two businesses are, raised when "
        "each company counts the other as a peer; for price_correlation and market peers "
        "it is the historical price correlation. The Effect Score combines the Peer "
        "Rating with the peer's one-week price move, to spot the most significant peer "
        "moves over the last week.",
        (
            ("namespace", "path", True, "str", "string", False, None, None, 281),
            ("identifier", "path", True, "str", "string", False, None, None, 277),
            ("country", "query", False, "str", "string", False, None, None, 47),
            ("num_peers", "query", False, "int", "integer", False, None, 100, 50),
            (
                "model",
                "query",
                False,
                "Literal['linear', 'power', 'softmax']",
                "string",
                False,
                (
                    "linear",
                    "power",
                    "softmax",
                ),
                "linear",
                15,
            ),
            (
                "source",
                "query",
                False,
                "Literal['business', 'market', 'price_correlation']",
                "string",
                False,
                (
                    "business",
                    "market",
                    "price_correlation",
                ),
                None,
                289,
            ),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("trader", "quant", "developer"),
        (),
        True,
        True,
        ("stock", ("namespace", "identifier"), "peers"),
        "ranked",
    ),
    (
        "stock_reference_closing_prices_retrieve",
        "GET",
        "/api/v11/stock/{namespace}/{identifier}/reference/closing_prices/",
        "retail",
        "Closing Prices.",
        "Daily open, high, low and close prices with traded volume for a listed equity - "
        "the foundation for backtests, technical indicators and your own return "
        "calculations. One row is returned per trading day in your requested window.\n"
        "\n"
        "The ticker in the path names the listing that held it on from_date (or to_date "
        "when from_date is omitted), so a reused or renamed ticker returns the instrument"
        " that traded under it in your window. The envelope's instrument block says which"
        " listing that is.\n"
        "\n"
        "Prices and volume are restated into today's terms by default, so a price from "
        "before a split is directly comparable with a current one. Pass "
        "split_adjusted=false to receive them as they actually traded on the day.\n"
        "\n"
        "Volume is the requested listing's own by default. Pass "
        "volume_from_all_exchanges=true for the total traded across every listing of the "
        "same security; prices always come from the requested listing.",
        (
            ("namespace", "path", True, "str", "string", False, None, None, 281),
            ("identifier", "path", True, "str", "string", False, None, None, 277),
            ("from_date", "query", True, "DateLike", "date", False, None, None, 39),
            ("to_date", "query", False, "DateLike", "date", False, None, None, 27),
            ("split_adjusted", "query", False, "bool", "boolean", False, None, True, 284),
            ("volume_from_all_exchanges", "query", False, "bool", "boolean", False, None, False, 285),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("trader", "quant", "developer"),
        (),
        True,
        True,
        ("stock", ("namespace", "identifier"), "reference"),
        "closing_prices",
    ),
    (
        "stock_reference_free_float_retrieve",
        "GET",
        "/api/v11/stock/{namespace}/{identifier}/reference/free_float/",
        "retail",
        "Free Float.",
        "Track how a company's share capital has changed over time. This endpoint returns"
        " the total shares outstanding alongside the portion of them that actually trades"
        " freely, so you can size a position against the shares genuinely available "
        "rather than against the whole issued capital.\n"
        "\n"
        "One row is returned per change. Each row states the values that took effect on "
        "its date and held until the next row, so a quiet period produces no rows rather "
        "than repeated identical ones. The first row is dated at the start of your "
        "requested window and carries the values that were already in effect when it "
        "opened.\n"
        "\n"
        "Share counts are restated into today's capital structure by default, so a figure"
        " from before a split is directly comparable with a current one. Pass "
        "split_adjusted=false to receive the counts as they stood on the day, which is "
        "what you need to reconcile against a historical filing. The free float "
        "percentage is a ratio of two share counts, so a split moves both sides equally "
        "and it is unaffected either way.\n"
        "\n"
        "Much of the older history comes from quarterly reports: each figure is dated at "
        "the end of the quarter it describes, but it was only published weeks later. That"
        " is the right date for reading the history, and the wrong one for a backtest, "
        "which would see each figure before the market could. Pass point_in_time=true to "
        "date every figure from when it could first have been known: the first report the"
        " company filed for a period covering that date, or 180 days after that date "
        "where no such report is on record. A figure that was overtaken by a newer one "
        "before it became known is left out, so the series never steps back to older "
        "information. Figures captured on the day they were published keep their date. "
        "Add min_lag_days to require a longer minimum delay on the late-published "
        "figures.",
        (
            ("namespace", "path", True, "str", "string", False, None, None, 281),
            ("identifier", "path", True, "str", "string", False, None, None, 277),
            ("from_date", "query", True, "DateLike", "date", False, None, None, 39),
            ("to_date", "query", False, "DateLike", "date", False, None, None, 27),
            ("split_adjusted", "query", False, "bool", "boolean", False, None, True, 284),
            ("point_in_time", "query", False, "bool", "boolean", False, None, False, 256),
            ("min_lag_days", "query", False, "int", "integer", False, None, 0, 292),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("trader", "quant", "developer"),
        (),
        True,
        True,
        ("stock", ("namespace", "identifier"), "reference"),
        "free_float",
    ),
    (
        "stock_reference_isin_history_retrieve",
        "GET",
        "/api/v11/stock/{namespace}/{identifier}/reference/isin_history/",
        "retail",
        "ISIN History.",
        "See every ISIN a security has carried and the dates each one applied. An ISIN "
        "changes on a reverse split, a redomiciliation or a reorganization, and a system "
        "keyed on ISIN needs the full list to join today's holdings to yesterday's "
        "history.\n"
        "\n"
        "One row is returned per ISIN span. Rows carry their real dates: from_date is the"
        " day the ISIN took effect even when that is before your requested window, and "
        "to_date is null while the ISIN still applies. Your window selects which rows are"
        " returned (any row that overlaps it), it does not re-date them. A change that "
        "has been announced but is not yet effective has a from_date in the future and is"
        " only returned when your to_date reaches it.\n"
        "\n"
        "An ISIN belongs to the security, not to a listing, so every listing of the same "
        "security returns the same rows, and identifying the stock by security id "
        "(stock/sid/3001547/isin_history) is the direct way in. The from_date you pass "
        "still anchors which listing is resolved, exactly as on every other stock "
        "endpoint.",
        (
            ("namespace", "path", True, "str", "string", False, None, None, 281),
            ("identifier", "path", True, "str", "string", False, None, None, 277),
            ("from_date", "query", True, "DateLike", "date", False, None, None, 39),
            ("to_date", "query", False, "DateLike", "date", False, None, None, 27),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("trader", "quant", "developer"),
        (),
        True,
        True,
        ("stock", ("namespace", "identifier"), "reference"),
        "isin_history",
    ),
    (
        "stock_reference_listings_retrieve",
        "GET",
        "/api/v11/stock/{namespace}/{identifier}/reference/listings/",
        "retail",
        "Listings.",
        "See every listing of the security behind a stock path: each exchange it trades "
        "on, with the ticker, MICs, currency and identifiers of that line. Call it with "
        "any form of stock path, for example stock/isin/GB00BH4HKS39/reference/listings "
        "to find every line of the security holding that ISIN, or "
        "stock/LSE/VOD/reference/listings to find the other venues of a ticker you "
        "already have.\n"
        "\n"
        "A stock path that names a security rather than a listing (an ISIN, an ortexSid, "
        "an ortexCid or a share-class FIGI) answers every other stock endpoint for the "
        "security's main listing only. To get another listing's data, take its ortexTid, "
        "or its exchangeSymbol and ticker, from a row here and use it as the stock path: "
        "stock/tid/{ortexTid}/... or stock/{exchangeSymbol}/{ticker}/....\n"
        "\n"
        "Rows are the active listings of one security that carry a ticker: the primary "
        "listing first, then by exchange importance, then by exchange symbol. On a "
        "company path (cid) the company's primary security is used; the company's other "
        "share classes have their own ISINs and their own listings. There is no date "
        "window: the listing set is as it stands today.",
        (
            ("namespace", "path", True, "str", "string", False, None, None, 281),
            ("identifier", "path", True, "str", "string", False, None, None, 277),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("trader", "quant", "developer"),
        (),
        True,
        True,
        ("stock", ("namespace", "identifier"), "reference"),
        "listings",
    ),
    (
        "stock_reference_market_cap_retrieve",
        "GET",
        "/api/v11/stock/{namespace}/{identifier}/reference/market_cap/",
        "retail",
        "Market Cap.",
        "Follow a company's total market value day by day. Market capitalisation is "
        "reported in the instrument's own trading currency and, where an exchange rate is"
        " available, converted to US dollars so you can compare listings across markets "
        "on one scale.\n"
        "\n"
        "Market cap needs no split adjustment. A split multiplies the share count and "
        "divides the price by the same factor, so the value they multiply out to is "
        "unchanged and a figure from before a split is already comparable with a current "
        "one.",
        (
            ("namespace", "path", True, "str", "string", False, None, None, 281),
            ("identifier", "path", True, "str", "string", False, None, None, 277),
            ("from_date", "query", True, "DateLike", "date", False, None, None, 39),
            ("to_date", "query", False, "DateLike", "date", False, None, None, 27),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("trader", "quant", "developer"),
        (),
        True,
        True,
        ("stock", ("namespace", "identifier"), "reference"),
        "market_cap",
    ),
    (
        "stock_reference_ticker_history_retrieve",
        "GET",
        "/api/v11/stock/{namespace}/{identifier}/reference/ticker_history/",
        "retail",
        "Ticker History.",
        "See every ticker a listing has traded under and every venue it has traded on, "
        "with the dates each combination held. Tickers get reused and listings move "
        "between exchanges, so the same symbol can name different companies in different "
        "years; this endpoint tells you which one you are looking at and what it was "
        "called before.\n"
        "\n"
        "One row is returned per period over which both the ticker and the venue were "
        "unchanged, so a rename or an exchange move starts a new row and nothing else "
        "does. Rows carry their real dates: from_date is the day the ticker was adopted "
        "on that venue even when that is before your requested window, and to_date is "
        "null while the row still applies. The last row of a delisted listing has an end "
        "date, and a period in which the listing had no ticker (the weekend between an "
        "old ticker and a new one, for example) falls in no row. Where the first date of "
        "a long-retired listing is not known, from_date is null. Your window selects "
        "which rows are returned (any row that overlaps it), it does not re-date them.\n"
        "\n"
        "The from_date you pass also decides which listing you get, because a ticker can "
        "have belonged to different companies over time: US/FB with a 2019 from_date is "
        "Meta's listing, and the history returned is Meta's. To ask for a specific "
        "listing regardless of what it is called today, identify it by ORTEX id instead, "
        "for example stock/tid/6696628/ticker_history. On a tid path from_date is "
        "optional: leave it out to get the listing's whole history.\n"
        "\n"
        "This is the history of one listing. A company with several listings has a "
        "history per listing; when you identify the stock by security id, company id or "
        "ISIN you get its primary listing as at from_date. ISIN changes are not part of "
        "this history because an ISIN belongs to the security rather than to the listing;"
        " use the isin_history endpoint.",
        (
            ("namespace", "path", True, "str", "string", False, None, None, 281),
            ("identifier", "path", True, "str", "string", False, None, None, 277),
            ("from_date", "query", True, "DateLike", "date", False, None, None, 39),
            ("to_date", "query", False, "DateLike", "date", False, None, None, 27),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("trader", "quant", "developer"),
        (),
        True,
        True,
        ("stock", ("namespace", "identifier"), "reference"),
        "ticker_history",
    ),
    (
        "stock_scores_stock_scores_retrieve",
        "GET",
        "/api/v11/stock/{namespace}/{identifier}/scores/stock_scores/",
        "retail",
        "Stock Scores.",
        "ORTEX Stock Scores condense a wide set of fundamental and market indicators into"
        " five scores from 0 to 100, so you can see at a glance how a stock stands on "
        "quality, value, momentum and growth, and overall. Each score is built from "
        "factor percentiles (a stock's rank on each underlying metric against the rest of"
        " the covered universe), weighted within its family and normalized so that 100 is"
        " the best.\n"
        "\n"
        "Scores are computed each weekday, around 14:00 UTC. Each row carries the most "
        "recent computation on or before its date, so values hold steady until the next "
        "computation lands. Because a computation dated D is published during D's US "
        "session, a backtest should treat the scores dated D as usable from about 14:00 "
        "UTC on D, not from D's open.\n"
        "\n"
        "By default the scores use ORTEX's standard weight set. Pass weights to score "
        "with your own: a comma-separated list of metric:weight pairs (for example "
        "quality:50,momentum:65,roa:100); metric names are case-sensitive and lower case."
        " Any component metric you leave out is weighted 0, so a custom weight set scores"
        " only on what you name; a family key (quality, growth, momentum, value) you "
        "leave out keeps its standard weight. At least one component must be weighted "
        "above 0: family keys scale a family and cannot be used alone.",
        (
            ("namespace", "path", True, "str", "string", False, None, None, 281),
            ("identifier", "path", True, "str", "string", False, None, None, 277),
            ("from_date", "query", True, "DateLike", "date", False, None, None, 39),
            ("to_date", "query", False, "DateLike", "date", False, None, None, 27),
            ("weights", "query", False, "str", "string", False, None, None, 10),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("trader", "quant", "developer"),
        (),
        True,
        True,
        ("stock", ("namespace", "identifier"), "scores"),
        "stock_scores",
    ),
    (
        "stock_short_dtc_retrieve",
        "GET",
        "/api/v11/stock/{namespace}/{identifier}/short/dtc/",
        "retail",
        "Days to Cover.",
        "Access a key metric used to evaluate short interest pressure on a security. Days"
        " to Cover (DTC) provides an estimate of how many trading days it would take, "
        "based on average daily volume, for all short positions to be covered (i.e., "
        "bought back).",
        (
            ("namespace", "path", True, "str", "string", False, None, None, 281),
            ("identifier", "path", True, "str", "string", False, None, None, 277),
            ("from_date", "query", True, "DateLike", "date", False, None, None, 39),
            ("to_date", "query", False, "DateLike", "date", False, None, None, 27),
            (
                "period",
                "query",
                False,
                "Literal['1m', '1w', '2w', '3m']",
                "string",
                False,
                (
                    "1m",
                    "1w",
                    "2w",
                    "3m",
                ),
                "3m",
                56,
            ),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("trader", "quant", "developer"),
        (),
        True,
        True,
        ("stock", ("namespace", "identifier"), "short"),
        "dtc",
    ),
    (
        "stock_short_ftd_retrieve",
        "GET",
        "/api/v11/stock/{namespace}/{identifier}/short/ftd/",
        "retail",
        "Fails to Deliver.",
        "Fails to deliver (FTDs) are shares sold that the seller did not deliver to the "
        "buyer by the settlement date. The SEC publishes them for US-listed securities "
        "twice a month, roughly two weeks after each half-month closes, back to 2004. "
        "Persistent or rising fails can point to settlement stress, hard-to-borrow stock "
        "or aggressive short selling.\n"
        "\n"
        "The ticker in the path names the listing that held it on from_date (or to_date "
        "when from_date is omitted), so a reused or renamed ticker returns the instrument"
        " that traded under it in your window.\n"
        "\n"
        "Inside the period the SEC files cover, a trading day with no reported fails is "
        "returned as zero, because the files list every security with reportable fails. "
        "Outside that period nothing is returned. Before 16 September 2008 the SEC "
        "reported only fails of 10,000 shares or more, so a zero before then means below "
        "that threshold.\n"
        "\n"
        "Each row carries the date its file is taken to have been published, so you can "
        "avoid look-ahead in a backtest: settlement dates from the 1st to the 15th are "
        "published on the last day of that month, and settlement dates from the 16th "
        "onwards on the 15th of the following month.\n"
        "\n"
        "Fails and price are restated into today's share terms by default, so a count "
        "from before a split is comparable with a current one. Pass split_adjusted=false "
        "to receive them as reported. The USD value and the percentage of free float do "
        "not change either way.\n"
        "\n"
        "US listings only: the SEC files cover US-listed securities, so a request for any"
        " other listing or region is rejected with a message saying so.",
        (
            ("namespace", "path", True, "str", "string", False, None, None, 281),
            ("identifier", "path", True, "str", "string", False, None, None, 277),
            ("from_date", "query", True, "DateLike", "date", False, None, None, 39),
            ("to_date", "query", False, "DateLike", "date", False, None, None, 27),
            ("split_adjusted", "query", False, "bool", "boolean", False, None, True, 284),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("trader", "quant", "developer"),
        (),
        False,
        False,
        ("stock", ("namespace", "identifier"), "short"),
        "ftd",
    ),
    (
        "stock_short_interest_retrieve",
        "GET",
        "/api/v11/stock/{namespace}/{identifier}/short/short_interest/",
        "retail",
        "Short Interest.",
        "API to retrieve short interest for a given ticker on a given exchange\n"
        "\n"
        "This API provides the raw number of shares estimated to be shorted, the widely "
        "used short-interest percentage of free float, and the USD value of the estimated"
        " short position.\n"
        "\n"
        "Any of the three (``siShares``, ``siPctFreeFloat``, ``siValueUsd``) can be "
        "``null`` on a date the others are already available for, for example while that "
        "day's figures are still being computed.",
        (
            ("namespace", "path", True, "str", "string", False, None, None, 281),
            ("identifier", "path", True, "str", "string", False, None, None, 277),
            ("from_date", "query", True, "DateLike", "date", False, None, None, 39),
            ("to_date", "query", False, "DateLike", "date", False, None, None, 27),
            ("split_adjusted", "query", False, "bool", "boolean", False, None, True, 284),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("trader", "quant", "developer"),
        (),
        True,
        True,
        ("stock", ("namespace", "identifier"), "short"),
        "short_interest",
    ),
    (
        "stock_short_score_retrieve",
        "GET",
        "/api/v11/stock/{namespace}/{identifier}/short/short_score/",
        "retail",
        "Short Score.",
        "Unlock a detailed view of the short score for securities. This endpoint provides"
        " ORTEX's proprietary composite score (0-100), offering rich and actionable "
        "insights into relative short-selling pressure and a clear perspective on market "
        "dynamics and investor positioning.",
        (
            ("namespace", "path", True, "str", "string", False, None, None, 281),
            ("identifier", "path", True, "str", "string", False, None, None, 277),
            ("from_date", "query", True, "DateLike", "date", False, None, None, 39),
            ("to_date", "query", False, "DateLike", "date", False, None, None, 27),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("trader", "quant", "developer"),
        (),
        True,
        True,
        ("stock", ("namespace", "identifier"), "short"),
        "short_score",
    ),
    (
        "stock_short_short_interest_intraday_retrieve",
        "GET",
        "/api/v11/stock/{namespace}/{identifier}/short/short_interest_intraday/",
        "retail",
        "Intraday Short Interest.",
        "Track short interest as it moves through the session, not once a day. This "
        "endpoint returns ORTEX's intraday short-interest series for one instrument, so "
        "you can see positioning build and unwind in near real time instead of waiting "
        "for the next daily estimate.\n"
        "\n"
        "The series is a run of half-open [startAt, endAt) intervals in UTC. Each "
        "interval carries the short interest in effect from its start until its end; "
        "endAt is null for the interval that is still open. The series starts each "
        "session from the daily short-interest estimate and moves intraday as soon as "
        "market data indicates a change in short interest.\n"
        "\n"
        "from_date and to_date select calendar days (UTC, inclusive). Every interval that"
        " overlaps the window is returned whole, so the first interval may start before "
        "from_date and the last may end after to_date.",
        (
            ("namespace", "path", True, "str", "string", False, None, None, 281),
            ("identifier", "path", True, "str", "string", False, None, None, 277),
            ("from_date", "query", True, "DateLike", "date", False, None, None, 39),
            ("to_date", "query", False, "DateLike", "date", False, None, None, 27),
            ("split_adjusted", "query", False, "bool", "boolean", False, None, True, 284),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("quant", "developer"),
        (),
        True,
        True,
        ("stock", ("namespace", "identifier"), "short"),
        "short_interest_intraday",
    ),
    (
        "stock_short_short_interest_live_retrieve",
        "GET",
        "/api/v11/stock/{namespace}/{identifier}/short/short_interest_live/",
        "retail",
        "Live Short Interest.",
        "The live intraday short-interest estimate for one instrument, as it stands right"
        " now.\n"
        "\n"
        "The response is a single row combining the daily short-interest estimate the day"
        " started from, the live estimate and its change against that baseline, and the "
        "live ORTEX composite cost to borrow, which is seeded from the daily cost to "
        "borrow and kept live through the trading day, converging on the session's daily "
        "value.\n"
        "\n"
        "An instrument with no live record right now, or outside the countries served, "
        "returns an empty result (meta.emptyReason noDataAvailableForInstrument), not an "
        "error.",
        (
            ("namespace", "path", True, "str", "string", False, None, None, 281),
            ("identifier", "path", True, "str", "string", False, None, None, 277),
            ("split_adjusted", "query", False, "bool", "boolean", False, None, True, 284),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("quant", "developer"),
        (),
        True,
        True,
        ("stock", ("namespace", "identifier"), "short"),
        "short_interest_live",
    ),
    (
        "stock_short_threshold_list_retrieve",
        "GET",
        "/api/v11/stock/{namespace}/{identifier}/short/threshold_list/",
        "retail",
        "Reg SHO Threshold List.",
        "A security goes on a Reg SHO threshold list when fails to deliver in it stay "
        "large (at least 10,000 shares and 0.5% of shares outstanding) for five "
        "consecutive settlement days. US venues publish their lists every trading "
        "evening. A long stay on the list signals persistent settlement stress, and after"
        " 13 consecutive settlement days Reg SHO requires brokers to close out the fails."
        "\n"
        "\n"
        "The ticker in the path names the listing that held it on from_date (or to_date "
        "when from_date is omitted), so a reused or renamed ticker returns the instrument"
        " that traded under it in your window.\n"
        "\n"
        "One row is returned for each date a threshold list was published. On those dates"
        " a listing that is not on any venue's list is reported as off the list. Dates "
        "with no list, such as weekends and market holidays, are not returned.\n"
        "\n"
        "Lists are published the evening of the date they are for, so each row's "
        "published date is its list date.\n"
        "\n"
        "Consecutive days counts the list dates in a row, up to and including this one, "
        "that the listing was on the list, including days before your window. It is zero "
        "when the listing is off the list.\n"
        "\n"
        "US listings only: the lists cover US-listed securities, so a request for any "
        "other listing or region is rejected with a message saying so.",
        (
            ("namespace", "path", True, "str", "string", False, None, None, 281),
            ("identifier", "path", True, "str", "string", False, None, None, 277),
            ("from_date", "query", True, "DateLike", "date", False, None, None, 39),
            ("to_date", "query", False, "DateLike", "date", False, None, None, 27),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("trader", "quant", "developer"),
        (),
        False,
        False,
        ("stock", ("namespace", "identifier"), "short"),
        "threshold_list",
    ),
    (
        "stock_themes_company_retrieve",
        "GET",
        "/api/v11/stock/{namespace}/{identifier}/themes/company/",
        "retail",
        "Company themes.",
        "The business themes ORTEX has tagged the requested company with: what the "
        "company actually does, read from the business segments it reports and mapped "
        "onto a curated taxonomy (semiconductors, cloud, ev, public_safety, ...). These "
        "themes are what the Peers endpoint's source=market set is built from, so this "
        "endpoint explains why a company has the market peers it has.\n"
        "\n"
        "Each row names the theme, how strongly the company's segments support it, and "
        "whether it was derived from the segments or set by an ORTEX override. Rows are "
        "ordered by score, highest first.",
        (
            ("namespace", "path", True, "str", "string", False, None, None, 281),
            ("identifier", "path", True, "str", "string", False, None, None, 277),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("trader", "quant", "developer"),
        (),
        True,
        True,
        ("stock", ("namespace", "identifier"), "themes"),
        "company",
    ),
    (
        "stock_volatility_historic_retrieve",
        "GET",
        "/api/v11/stock/{namespace}/{identifier}/volatility/historic/",
        "retail",
        "Historic Volatility.",
        "Track how much a stock has actually been moving, day by day. Historic volatility"
        " - also called realized volatility - is the annualized standard deviation of "
        "daily logarithmic returns over a trailing window of trading days, quoted in "
        "percent.\n"
        "\n"
        "Six windows are returned on every row, from 5 trading days out to 90. The short "
        "windows react within days of a move and are the ones to compare against short-"
        "dated implied volatility; the long windows say whether that reading is unusual "
        "for the stock. Because a 5-day window holds only five returns it is expected to "
        "be spiky - that responsiveness is the point of it, not noise in the data.",
        (
            ("namespace", "path", True, "str", "string", False, None, None, 281),
            ("identifier", "path", True, "str", "string", False, None, None, 277),
            ("from_date", "query", True, "DateLike", "date", False, None, None, 39),
            ("to_date", "query", False, "DateLike", "date", False, None, None, 27),
            ("adjust_for_split", "query", False, "bool", "boolean", False, None, True, 283),
            ("adjust_for_dividend", "query", False, "bool", "boolean", False, None, False, 282),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("trader", "quant", "developer"),
        (),
        True,
        True,
        ("stock", ("namespace", "identifier"), "volatility"),
        "historic",
    ),
    (
        "stock_volatility_implied_retrieve",
        "GET",
        "/api/v11/stock/{namespace}/{identifier}/volatility/implied/",
        "retail",
        "Implied Volatility.",
        "Track what the options market expects a stock to do. Implied volatility is the "
        "volatility that, put into an option pricing model, reproduces the market price "
        "of the stock's listed options. It is annualized and quoted in percent, so it "
        "compares directly with historic (realized) volatility.\n"
        "\n"
        "Every row carries at-the-money implied volatility at three constant maturities "
        "(30, 60 and 90 calendar days) and four readings of the 30-day smile: the "
        "25-delta put and call volatilities, their difference (the 25-delta skew), and "
        "the volatility at strikes of 90% and 110% of the stock price.",
        (
            ("namespace", "path", True, "str", "string", False, None, None, 281),
            ("identifier", "path", True, "str", "string", False, None, None, 277),
            ("from_date", "query", True, "DateLike", "date", False, None, None, 39),
            ("to_date", "query", False, "DateLike", "date", False, None, None, 27),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("trader", "quant", "developer"),
        ("options",),
        True,
        True,
        ("stock", ("namespace", "identifier"), "volatility"),
        "implied",
    ),
    (
        "stock_volume_average_retrieve",
        "GET",
        "/api/v11/stock/{namespace}/{identifier}/volume/average/",
        "retail",
        "Average Volume.",
        "Average traded volume for a single stock over a date window: the volume the "
        "instrument traded on each date alongside its trailing average daily volume over "
        "two short windows.\n"
        "\n"
        "The windows count trading sessions, not calendar days. A 5-day average is the "
        "mean of the last five sessions the instrument actually traded, so a week "
        "containing a market holiday still averages five real sessions rather than four "
        "sessions and a gap. This is the convention volume vendors quote average daily "
        "volume on, and it is what makes the figure comparable across markets whose "
        "holiday calendars differ.",
        (
            ("namespace", "path", True, "str", "string", False, None, None, 281),
            ("identifier", "path", True, "str", "string", False, None, None, 277),
            ("from_date", "query", True, "DateLike", "date", False, None, None, 39),
            ("to_date", "query", False, "DateLike", "date", False, None, None, 27),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("trader", "quant", "developer"),
        (),
        True,
        True,
        ("stock", ("namespace", "identifier"), "volume"),
        "average",
    ),
    (
        "universes_constituents_add",
        "POST",
        "/api/v11/universes/{universe_name}/constituents/",
        "retail",
        "Add constituents.",
        "Add one or more constituents to a universe you own. Identify each by "
        "``ortex_tid`` (ORTEX tradeable item id) or by ``exchange_symbol`` + ``ticker`` -"
        " supply one shape or the other, not both (``exchange`` is still accepted as a "
        "deprecated alias of ``exchange_symbol``). The call is idempotent: constituents "
        "already present are reported under ``alreadyPresent``, and identifiers that "
        "cannot be resolved are returned under ``notFound``, each with a ``reason``.\n"
        "\n"
        "``exchange_symbol`` + ``ticker`` resolves to the listing trading under that "
        "ticker today. To add a delisted name, or the original company behind a ticker "
        "that has since been reused, give the item an ``as_of`` date (YYYY-MM-DD) on "
        "which the ticker identified the listing you mean, or identify it by "
        "``ortex_tid``. A top-level ``as_of`` applies to every ``exchange_symbol`` + "
        "``ticker`` item without its own. An undated ticker that only matches a past "
        "listing comes back in ``notFound`` with reason ``historicalListingOnly``. Check "
        "``active`` on each added constituent to see whether the listing still trades.\n"
        "\n"
        "On a Quant key, an add that would push the universe over 250 constituents is "
        "rejected with 409 ``universeSizeExceeded`` and no constituents are added. The "
        "same limit applies when a universe is read: a Quant key cannot query a universe "
        "of more than 250 constituents with the bulk endpoints (for example one built on "
        "a higher plan). Developer and Professional keys are unlimited.\n"
        "\n"
        "Universe maintenance requires a Quant, Developer or Professional API plan. "
        "Trader, Custom and Enterprise keys, and the ``TEST`` trial key, are rejected "
        "with ``403 insufficientSubscription``. Quant keys may hold up to 250 "
        "constituents per universe; Developer and Professional keys are unlimited. Every "
        "call costs a flat 0.1 credits.",
        (
            ("universe_name", "path", True, "str", "string", False, None, None, 279),
            ("constituents", "body", True, "Sequence[dict[str, Any]]", "object", True, None, None, 1),
            ("as_of", "body", False, "DateLike", "date", False, None, None, 11),
        ),
        ("quant", "developer"),
        (),
        True,
        False,
        ("universes", ("universe_name",), "constituents"),
        "add",
    ),
    (
        "universes_constituents_list",
        "GET",
        "/api/v11/universes/{universe_name}/constituents/",
        "retail",
        "List universe constituents.",
        "List the constituents (trading items) currently in a universe you own.\n"
        "\n"
        "Universe maintenance requires a Quant, Developer or Professional API plan. "
        "Trader, Custom and Enterprise keys, and the ``TEST`` trial key, are rejected "
        "with ``403 insufficientSubscription``. Quant keys may hold up to 250 "
        "constituents per universe; Developer and Professional keys are unlimited. Every "
        "call costs a flat 0.1 credits.",
        (
            ("universe_name", "path", True, "str", "string", False, None, None, 279),
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("quant", "developer"),
        (),
        True,
        True,
        ("universes", ("universe_name",), "constituents"),
        "list",
    ),
    (
        "universes_constituents_remove",
        "POST",
        "/api/v11/universes/{universe_name}/constituents/remove/",
        "retail",
        "Remove constituents.",
        "Remove one or more constituents from a universe you own. Identify each by "
        "``ortex_tid`` or ``exchange_symbol`` + ``ticker``, not both; as on add, an "
        "``as_of`` date resolves a delisted or reused ticker. Identifiers that are not in"
        " the universe (or cannot be resolved) are returned under ``notFound``.\n"
        "\n"
        "Universe maintenance requires a Quant, Developer or Professional API plan. "
        "Trader, Custom and Enterprise keys, and the ``TEST`` trial key, are rejected "
        "with ``403 insufficientSubscription``. Quant keys may hold up to 250 "
        "constituents per universe; Developer and Professional keys are unlimited. Every "
        "call costs a flat 0.1 credits.",
        (
            ("universe_name", "path", True, "str", "string", False, None, None, 279),
            ("constituents", "body", True, "Sequence[dict[str, Any]]", "object", True, None, None, 1),
            ("as_of", "body", False, "DateLike", "date", False, None, None, 11),
        ),
        ("quant", "developer"),
        (),
        True,
        False,
        ("universes", ("universe_name",), "constituents"),
        "remove",
    ),
    (
        "universes_create",
        "POST",
        "/api/v11/universes/",
        "retail",
        "Create a universe.",
        "Create a new, empty universe. Names are unique per user (case-insensitive), may "
        "not contain spaces, and are limited to 60 characters. Add constituents in a "
        "separate call.\n"
        "\n"
        "Universe maintenance requires a Quant, Developer or Professional API plan. "
        "Trader, Custom and Enterprise keys, and the ``TEST`` trial key, are rejected "
        "with ``403 insufficientSubscription``. Quant keys may hold up to 250 "
        "constituents per universe; Developer and Professional keys are unlimited. Every "
        "call costs a flat 0.1 credits.",
        (("name", "body", True, "str", "string", False, None, None, 280),),
        ("quant", "developer"),
        (),
        True,
        False,
        ("universes",),
        "create",
    ),
    (
        "universes_delete",
        "DELETE",
        "/api/v11/universes/{universe_name}/",
        "retail",
        "Delete a universe.",
        "Permanently delete a universe you own and all of its constituents. Returns the "
        "name of the deleted universe.\n"
        "\n"
        "Universe maintenance requires a Quant, Developer or Professional API plan. "
        "Trader, Custom and Enterprise keys, and the ``TEST`` trial key, are rejected "
        "with ``403 insufficientSubscription``. Quant keys may hold up to 250 "
        "constituents per universe; Developer and Professional keys are unlimited. Every "
        "call costs a flat 0.1 credits.",
        (("universe_name", "path", True, "str", "string", False, None, None, 279),),
        ("quant", "developer"),
        (),
        True,
        False,
        ("universes", ("universe_name",)),
        "delete",
    ),
    (
        "universes_list",
        "GET",
        "/api/v11/universes/",
        "retail",
        "List your universes.",
        "List every universe you own. A universe is a named set of trading items you "
        "maintain yourself and then reference from the ORTEX bulk data endpoints.\n"
        "\n"
        "Universe maintenance requires a Quant, Developer or Professional API plan. "
        "Trader, Custom and Enterprise keys, and the ``TEST`` trial key, are rejected "
        "with ``403 insufficientSubscription``. Quant keys may hold up to 250 "
        "constituents per universe; Developer and Professional keys are unlimited. Every "
        "call costs a flat 0.1 credits.",
        (
            ("page", "query", False, "int", "integer", False, None, None, 272),
            ("page_size", "query", False, "int", "integer", False, None, None, 253),
        ),
        ("quant", "developer"),
        (),
        True,
        True,
        ("universes",),
        "list",
    ),
    (
        "universes_rename",
        "PATCH",
        "/api/v11/universes/{universe_name}/",
        "retail",
        "Rename a universe.",
        "Rename a universe you own. The new name must be unique for you (case-"
        "insensitive), must not contain spaces, and is limited to 60 characters.\n"
        "\n"
        "Universe maintenance requires a Quant, Developer or Professional API plan. "
        "Trader, Custom and Enterprise keys, and the ``TEST`` trial key, are rejected "
        "with ``403 insufficientSubscription``. Quant keys may hold up to 250 "
        "constituents per universe; Developer and Professional keys are unlimited. Every "
        "call costs a flat 0.1 credits.",
        (
            ("universe_name", "path", True, "str", "string", False, None, None, 279),
            ("name", "body", False, "str", "string", False, None, None, 280),
        ),
        ("quant", "developer"),
        (),
        True,
        False,
        ("universes", ("universe_name",)),
        "rename",
    ),
    (
        "universes_retrieve",
        "GET",
        "/api/v11/universes/{universe_name}/",
        "retail",
        "Retrieve a universe.",
        "Retrieve a single universe you own, including its current constituent count.\n"
        "\n"
        "Universe maintenance requires a Quant, Developer or Professional API plan. "
        "Trader, Custom and Enterprise keys, and the ``TEST`` trial key, are rejected "
        "with ``403 insufficientSubscription``. Quant keys may hold up to 250 "
        "constituents per universe; Developer and Professional keys are unlimited. Every "
        "call costs a flat 0.1 credits.",
        (("universe_name", "path", True, "str", "string", False, None, None, 279),),
        ("quant", "developer"),
        (),
        True,
        False,
        ("universes", ("universe_name",)),
        "retrieve",
    ),
)

EXCLUDED: dict[str, str] = {
    "enterprise_whoami_retrieve": "The same endpoint as whoami_retrieve. Hand-written: the client reads it as "
    "Ortex.key_info and Ortex.refresh_key_info to configure itself.",
    "whoami_retrieve": "Hand-written: the client reads it as Ortex.key_info and Ortex.refresh_key_info "
    "to configure itself.",
}
