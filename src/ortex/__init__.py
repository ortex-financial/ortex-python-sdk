"""ORTEX Python SDK - Official Python SDK for ORTEX Financial Data API.

Access comprehensive financial data including short interest, stock prices,
options, fundamentals, and more.

Quick Start:
    >>> import ortex
    >>> ortex.set_api_key("your-api-key")
    >>> response = ortex.get_short_interest("NYSE", "AMC")
    >>> df = response.df  # Get data as DataFrame
    >>> print(f"Credits used: {response.credits_used}")

Get your API key at: https://app.ortex.com/apis
Full documentation: https://docs.ortex.com
"""

from __future__ import annotations

import warnings

from ._version import __version__

__author__ = "ORTEX Technologies LTD"

from .api import (
    get_balance_sheet,
    get_cash_flow,
    get_client,
    get_close_price,
    get_cost_to_borrow,
    get_days_to_cover,
    get_earnings,
    get_eu_short_positions,
    get_eu_short_positions_history,
    get_eu_short_total,
    get_exchanges,
    get_financial_ratios,
    get_free_float,
    get_fundamentals_summary,
    get_income_statement,
    get_index_cost_to_borrow,
    get_index_days_to_cover,
    get_index_short_availability,
    get_index_short_interest,
    get_macro_events,
    get_official_short_interest,
    get_options_chain,
    get_options_details,
    get_options_expiries,
    get_options_sentiment,
    get_price,
    get_shares_outstanding,
    get_short_availability,
    get_short_interest,
    get_stock_scores,
    get_stock_scores_custom,
    get_stock_splits,
    get_us_government_trades,
    get_valuation,
    set_api_key,
)
from .client import OrtexClient
from .exceptions import (
    APIError,
    AuthenticationError,
    NetworkError,
    NotFoundError,
    OrtexError,
    RateLimitError,
    ServerError,
    TimeoutError,
    ValidationError,
)
from .response import OrtexResponse
from .throttler import RequestThrottler

RETIREMENT_DATE = "2027-03-31"
MIGRATION_GUIDE = "https://docs.ortex.com/docs/python-sdk-migration"

warnings.warn(
    f"ortex 1.x uses version 1 of the ORTEX API, which will be retired on {RETIREMENT_DATE}. "
    f"Upgrade to ortex 2, built on the current API: {MIGRATION_GUIDE}",
    FutureWarning,
    stacklevel=2,
)

__all__ = [
    # Version
    "__version__",
    # Core
    "OrtexClient",
    "OrtexResponse",
    "RequestThrottler",
    # Configuration
    "set_api_key",
    "get_client",
    # Short Interest
    "get_short_interest",
    "get_index_short_interest",
    "get_short_availability",
    "get_index_short_availability",
    "get_cost_to_borrow",
    "get_index_cost_to_borrow",
    "get_days_to_cover",
    "get_index_days_to_cover",
    "get_official_short_interest",
    # Prices
    "get_price",
    "get_close_price",
    # Stock Data
    "get_free_float",
    "get_shares_outstanding",
    "get_stock_splits",
    "get_stock_scores",
    "get_stock_scores_custom",
    # Options
    "get_options_chain",
    "get_options_details",
    "get_options_expiries",
    "get_options_sentiment",
    # Fundamentals
    "get_income_statement",
    "get_balance_sheet",
    "get_cash_flow",
    "get_financial_ratios",
    "get_fundamentals_summary",
    "get_valuation",
    # EU Short Interest
    "get_eu_short_positions",
    "get_eu_short_positions_history",
    "get_eu_short_total",
    # Market Data
    "get_earnings",
    "get_exchanges",
    "get_macro_events",
    "get_us_government_trades",
    # Exceptions
    "APIError",
    "OrtexError",  # Backwards compatibility alias for APIError
    "AuthenticationError",
    "RateLimitError",
    "NotFoundError",
    "ValidationError",
    "ServerError",
    "NetworkError",
    "TimeoutError",
]
