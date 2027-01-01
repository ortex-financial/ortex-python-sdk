"""Generated from the vendored v11 specs by tools/generate.py. Do not edit; regenerate instead."""

OPERATIONS: dict[str, tuple[str, str, str]] = {
    "bulk_activist_filer_history_retrieve": (
        "ortex._generated.retail.bulk",
        "BulkActivist",
        "filer_history",
    ),
    "bulk_activist_filings_retrieve": (
        "ortex._generated.retail.bulk",
        "BulkActivist",
        "filings",
    ),
    "bulk_availability_retrieve": (
        "ortex._generated.retail.bulk",
        "BulkShort",
        "availability",
    ),
    "bulk_average_volume_retrieve": (
        "ortex._generated.retail.bulk",
        "BulkVolume",
        "average",
    ),
    "bulk_closing_prices_retrieve": (
        "ortex._generated.retail.bulk",
        "BulkReference",
        "closing_prices",
    ),
    "bulk_constituents_retrieve": (
        "ortex._generated.retail.bulk",
        "BulkReference",
        "constituents",
    ),
    "bulk_ctb_retrieve": (
        "ortex._generated.retail.bulk",
        "BulkShort",
        "ctb",
    ),
    "bulk_dtc_retrieve": (
        "ortex._generated.retail.bulk",
        "BulkShort",
        "dtc",
    ),
    "bulk_esma_positions_retrieve": (
        "ortex._generated.retail.bulk",
        "BulkShort",
        "esma_positions",
    ),
    "bulk_estimates_analyst_actions_retrieve": (
        "ortex._generated.retail.bulk",
        "BulkEstimates",
        "analyst_actions",
    ),
    "bulk_estimates_consensus_retrieve": (
        "ortex._generated.retail.bulk",
        "BulkEstimates",
        "consensus",
    ),
    "bulk_estimates_reported_results_retrieve": (
        "ortex._generated.retail.bulk",
        "BulkEstimates",
        "reported_results",
    ),
    "bulk_etf_implied_demand_retrieve": (
        "ortex._generated.retail.bulk",
        "BulkEtf",
        "implied_demand",
    ),
    "bulk_free_float_retrieve": (
        "ortex._generated.retail.bulk",
        "BulkReference",
        "free_float",
    ),
    "bulk_historic_volatility_retrieve": (
        "ortex._generated.retail.bulk",
        "BulkVolatility",
        "historic",
    ),
    "bulk_implied_volatility_retrieve": (
        "ortex._generated.retail.bulk",
        "BulkVolatility",
        "implied",
    ),
    "bulk_insiders_form144_retrieve": (
        "ortex._generated.retail.bulk",
        "BulkInsiders",
        "form144",
    ),
    "bulk_insiders_global_transactions_retrieve": (
        "ortex._generated.retail.bulk",
        "BulkInsiders",
        "global_transactions",
    ),
    "bulk_insiders_holdings_retrieve": (
        "ortex._generated.retail.bulk",
        "BulkInsiders",
        "holdings",
    ),
    "bulk_insiders_insider_history_retrieve": (
        "ortex._generated.retail.bulk",
        "BulkInsiders",
        "insider_history",
    ),
    "bulk_insiders_transactions_retrieve": (
        "ortex._generated.retail.bulk",
        "BulkInsiders",
        "transactions",
    ),
    "bulk_market_cap_retrieve": (
        "ortex._generated.retail.bulk",
        "BulkReference",
        "market_cap",
    ),
    "bulk_market_intelligence_content_retrieve": (
        "ortex._generated.retail.bulk",
        "BulkMarketIntelligence",
        "content",
    ),
    "bulk_official_short_interest_retrieve": (
        "ortex._generated.retail.bulk",
        "BulkShort",
        "official_short_interest",
    ),
    "bulk_pcr_ts_retrieve": (
        "ortex._generated.retail.bulk",
        "BulkOptions",
        "pcr_ts",
    ),
    "bulk_short_ftd_retrieve": (
        "ortex._generated.retail.bulk",
        "BulkShort",
        "ftd",
    ),
    "bulk_short_interest_retrieve": (
        "ortex._generated.retail.bulk",
        "BulkShort",
        "short_interest",
    ),
    "bulk_short_score_retrieve": (
        "ortex._generated.retail.bulk",
        "BulkShort",
        "short_score",
    ),
    "bulk_short_threshold_list_retrieve": (
        "ortex._generated.retail.bulk",
        "BulkShort",
        "threshold_list",
    ),
    "bulk_stock_scores_retrieve": (
        "ortex._generated.retail.bulk",
        "BulkScores",
        "stock_scores",
    ),
    "enterprise_activist_filer_history_retrieve": (
        "ortex._generated.enterprise.bulk",
        "BulkActivist",
        "filer_history",
    ),
    "enterprise_activist_filings_retrieve": (
        "ortex._generated.enterprise.bulk",
        "BulkActivist",
        "filings",
    ),
    "enterprise_average_volume_retrieve": (
        "ortex._generated.enterprise.bulk",
        "BulkVolume",
        "average",
    ),
    "enterprise_bonds_retrieve": (
        "ortex._generated.enterprise.bulk",
        "BulkBonds",
        "reference",
    ),
    "enterprise_bulk_altdata_ai_compute_capacity_published_retrieve": (
        "ortex._generated.enterprise.bulk",
        "BulkAltdata",
        "ai_compute_capacity_published",
    ),
    "enterprise_bulk_altdata_ai_compute_capacity_retrieve": (
        "ortex._generated.enterprise.bulk",
        "BulkAltdata",
        "ai_compute_capacity",
    ),
    "enterprise_bulk_altdata_air_traffic_published_retrieve": (
        "ortex._generated.enterprise.bulk",
        "BulkAltdata",
        "air_traffic_published",
    ),
    "enterprise_bulk_altdata_air_traffic_retrieve": (
        "ortex._generated.enterprise.bulk",
        "BulkAltdata",
        "air_traffic",
    ),
    "enterprise_bulk_altdata_alcohol_sales_published_retrieve": (
        "ortex._generated.enterprise.bulk",
        "BulkAltdata",
        "alcohol_sales_published",
    ),
    "enterprise_bulk_altdata_alcohol_sales_retrieve": (
        "ortex._generated.enterprise.bulk",
        "BulkAltdata",
        "alcohol_sales",
    ),
    "enterprise_bulk_altdata_autonomous_vehicles_published_retrieve": (
        "ortex._generated.enterprise.bulk",
        "BulkAltdata",
        "autonomous_vehicles_published",
    ),
    "enterprise_bulk_altdata_autonomous_vehicles_retrieve": (
        "ortex._generated.enterprise.bulk",
        "BulkAltdata",
        "autonomous_vehicles",
    ),
    "enterprise_bulk_altdata_bank_fundamentals_published_retrieve": (
        "ortex._generated.enterprise.bulk",
        "BulkAltdata",
        "bank_fundamentals_published",
    ),
    "enterprise_bulk_altdata_bank_fundamentals_retrieve": (
        "ortex._generated.enterprise.bulk",
        "BulkAltdata",
        "bank_fundamentals",
    ),
    "enterprise_bulk_altdata_capital_expenditure_published_retrieve": (
        "ortex._generated.enterprise.bulk",
        "BulkAltdata",
        "capital_expenditure_published",
    ),
    "enterprise_bulk_altdata_capital_expenditure_retrieve": (
        "ortex._generated.enterprise.bulk",
        "BulkAltdata",
        "capital_expenditure",
    ),
    "enterprise_bulk_altdata_captive_finance_published_retrieve": (
        "ortex._generated.enterprise.bulk",
        "BulkAltdata",
        "captive_finance_published",
    ),
    "enterprise_bulk_altdata_captive_finance_retrieve": (
        "ortex._generated.enterprise.bulk",
        "BulkAltdata",
        "captive_finance",
    ),
    "enterprise_bulk_altdata_clinical_trials_published_retrieve": (
        "ortex._generated.enterprise.bulk",
        "BulkAltdata",
        "clinical_trials_published",
    ),
    "enterprise_bulk_altdata_clinical_trials_retrieve": (
        "ortex._generated.enterprise.bulk",
        "BulkAltdata",
        "clinical_trials",
    ),
    "enterprise_bulk_altdata_consumer_complaints_published_retrieve": (
        "ortex._generated.enterprise.bulk",
        "BulkAltdata",
        "consumer_complaints_published",
    ),
    "enterprise_bulk_altdata_consumer_complaints_retrieve": (
        "ortex._generated.enterprise.bulk",
        "BulkAltdata",
        "consumer_complaints",
    ),
    "enterprise_bulk_altdata_consumer_credit_published_retrieve": (
        "ortex._generated.enterprise.bulk",
        "BulkAltdata",
        "consumer_credit_published",
    ),
    "enterprise_bulk_altdata_consumer_credit_retrieve": (
        "ortex._generated.enterprise.bulk",
        "BulkAltdata",
        "consumer_credit",
    ),
    "enterprise_bulk_altdata_defense_awards_published_retrieve": (
        "ortex._generated.enterprise.bulk",
        "BulkAltdata",
        "defense_awards_published",
    ),
    "enterprise_bulk_altdata_defense_awards_retrieve": (
        "ortex._generated.enterprise.bulk",
        "BulkAltdata",
        "defense_awards",
    ),
    "enterprise_bulk_altdata_dilution_filings_published_retrieve": (
        "ortex._generated.enterprise.bulk",
        "BulkAltdata",
        "dilution_filings_published",
    ),
    "enterprise_bulk_altdata_dilution_filings_retrieve": (
        "ortex._generated.enterprise.bulk",
        "BulkAltdata",
        "dilution_filings",
    ),
    "enterprise_bulk_altdata_drug_prices_published_retrieve": (
        "ortex._generated.enterprise.bulk",
        "BulkAltdata",
        "drug_prices_published",
    ),
    "enterprise_bulk_altdata_drug_prices_retrieve": (
        "ortex._generated.enterprise.bulk",
        "BulkAltdata",
        "drug_prices",
    ),
    "enterprise_bulk_altdata_electricity_retail_share_published_retrieve": (
        "ortex._generated.enterprise.bulk",
        "BulkAltdata",
        "electricity_retail_share_published",
    ),
    "enterprise_bulk_altdata_electricity_retail_share_retrieve": (
        "ortex._generated.enterprise.bulk",
        "BulkAltdata",
        "electricity_retail_share",
    ),
    "enterprise_bulk_altdata_electricity_sales_published_retrieve": (
        "ortex._generated.enterprise.bulk",
        "BulkAltdata",
        "electricity_sales_published",
    ),
    "enterprise_bulk_altdata_electricity_sales_retrieve": (
        "ortex._generated.enterprise.bulk",
        "BulkAltdata",
        "electricity_sales",
    ),
    "enterprise_bulk_altdata_fda_regulatory_events_published_retrieve": (
        "ortex._generated.enterprise.bulk",
        "BulkAltdata",
        "fda_regulatory_events_published",
    ),
    "enterprise_bulk_altdata_fda_regulatory_events_retrieve": (
        "ortex._generated.enterprise.bulk",
        "BulkAltdata",
        "fda_regulatory_events",
    ),
    "enterprise_bulk_altdata_federal_awards_published_retrieve": (
        "ortex._generated.enterprise.bulk",
        "BulkAltdata",
        "federal_awards_published",
    ),
    "enterprise_bulk_altdata_federal_awards_retrieve": (
        "ortex._generated.enterprise.bulk",
        "BulkAltdata",
        "federal_awards",
    ),
    "enterprise_bulk_altdata_filing_red_flags_published_retrieve": (
        "ortex._generated.enterprise.bulk",
        "BulkAltdata",
        "filing_red_flags_published",
    ),
    "enterprise_bulk_altdata_filing_red_flags_retrieve": (
        "ortex._generated.enterprise.bulk",
        "BulkAltdata",
        "filing_red_flags",
    ),
    "enterprise_bulk_altdata_futures_broker_financials_published_retrieve": (
        "ortex._generated.enterprise.bulk",
        "BulkAltdata",
        "futures_broker_financials_published",
    ),
    "enterprise_bulk_altdata_futures_broker_financials_retrieve": (
        "ortex._generated.enterprise.bulk",
        "BulkAltdata",
        "futures_broker_financials",
    ),
    "enterprise_bulk_altdata_game_licenses_published_retrieve": (
        "ortex._generated.enterprise.bulk",
        "BulkAltdata",
        "game_licenses_published",
    ),
    "enterprise_bulk_altdata_game_licenses_retrieve": (
        "ortex._generated.enterprise.bulk",
        "BulkAltdata",
        "game_licenses",
    ),
    "enterprise_bulk_altdata_gaming_revenue_published_retrieve": (
        "ortex._generated.enterprise.bulk",
        "BulkAltdata",
        "gaming_revenue_published",
    ),
    "enterprise_bulk_altdata_gaming_revenue_retrieve": (
        "ortex._generated.enterprise.bulk",
        "BulkAltdata",
        "gaming_revenue",
    ),
    "enterprise_bulk_altdata_holder_distribution_published_retrieve": (
        "ortex._generated.enterprise.bulk",
        "BulkAltdata",
        "holder_distribution_published",
    ),
    "enterprise_bulk_altdata_holder_distribution_retrieve": (
        "ortex._generated.enterprise.bulk",
        "BulkAltdata",
        "holder_distribution",
    ),
    "enterprise_bulk_altdata_insider_clusters_published_retrieve": (
        "ortex._generated.enterprise.bulk",
        "BulkAltdata",
        "insider_clusters_published",
    ),
    "enterprise_bulk_altdata_insider_clusters_retrieve": (
        "ortex._generated.enterprise.bulk",
        "BulkAltdata",
        "insider_clusters",
    ),
    "enterprise_bulk_altdata_insurance_premiums_published_retrieve": (
        "ortex._generated.enterprise.bulk",
        "BulkAltdata",
        "insurance_premiums_published",
    ),
    "enterprise_bulk_altdata_insurance_premiums_retrieve": (
        "ortex._generated.enterprise.bulk",
        "BulkAltdata",
        "insurance_premiums",
    ),
    "enterprise_bulk_altdata_layoff_notices_published_retrieve": (
        "ortex._generated.enterprise.bulk",
        "BulkAltdata",
        "layoff_notices_published",
    ),
    "enterprise_bulk_altdata_layoff_notices_retrieve": (
        "ortex._generated.enterprise.bulk",
        "BulkAltdata",
        "layoff_notices",
    ),
    "enterprise_bulk_altdata_listing_risk_published_retrieve": (
        "ortex._generated.enterprise.bulk",
        "BulkAltdata",
        "listing_risk_published",
    ),
    "enterprise_bulk_altdata_listing_risk_retrieve": (
        "ortex._generated.enterprise.bulk",
        "BulkAltdata",
        "listing_risk",
    ),
    "enterprise_bulk_altdata_llm_token_prices_published_retrieve": (
        "ortex._generated.enterprise.bulk",
        "BulkAltdata",
        "llm_token_prices_published",
    ),
    "enterprise_bulk_altdata_llm_token_prices_retrieve": (
        "ortex._generated.enterprise.bulk",
        "BulkAltdata",
        "llm_token_prices",
    ),
    "enterprise_bulk_altdata_llm_token_volume_published_retrieve": (
        "ortex._generated.enterprise.bulk",
        "BulkAltdata",
        "llm_token_volume_published",
    ),
    "enterprise_bulk_altdata_llm_token_volume_retrieve": (
        "ortex._generated.enterprise.bulk",
        "BulkAltdata",
        "llm_token_volume",
    ),
    "enterprise_bulk_altdata_medical_devices_published_retrieve": (
        "ortex._generated.enterprise.bulk",
        "BulkAltdata",
        "medical_devices_published",
    ),
    "enterprise_bulk_altdata_medical_devices_retrieve": (
        "ortex._generated.enterprise.bulk",
        "BulkAltdata",
        "medical_devices",
    ),
    "enterprise_bulk_altdata_mine_production_published_retrieve": (
        "ortex._generated.enterprise.bulk",
        "BulkAltdata",
        "mine_production_published",
    ),
    "enterprise_bulk_altdata_mine_production_retrieve": (
        "ortex._generated.enterprise.bulk",
        "BulkAltdata",
        "mine_production",
    ),
    "enterprise_bulk_altdata_monthly_revenue_published_retrieve": (
        "ortex._generated.enterprise.bulk",
        "BulkAltdata",
        "monthly_revenue_published",
    ),
    "enterprise_bulk_altdata_monthly_revenue_retrieve": (
        "ortex._generated.enterprise.bulk",
        "BulkAltdata",
        "monthly_revenue",
    ),
    "enterprise_bulk_altdata_mortgage_originations_published_retrieve": (
        "ortex._generated.enterprise.bulk",
        "BulkAltdata",
        "mortgage_originations_published",
    ),
    "enterprise_bulk_altdata_mortgage_originations_retrieve": (
        "ortex._generated.enterprise.bulk",
        "BulkAltdata",
        "mortgage_originations",
    ),
    "enterprise_bulk_altdata_nuclear_output_published_retrieve": (
        "ortex._generated.enterprise.bulk",
        "BulkAltdata",
        "nuclear_output_published",
    ),
    "enterprise_bulk_altdata_nuclear_output_retrieve": (
        "ortex._generated.enterprise.bulk",
        "BulkAltdata",
        "nuclear_output",
    ),
    "enterprise_bulk_altdata_oil_gas_production_published_retrieve": (
        "ortex._generated.enterprise.bulk",
        "BulkAltdata",
        "oil_gas_production_published",
    ),
    "enterprise_bulk_altdata_oil_gas_production_retrieve": (
        "ortex._generated.enterprise.bulk",
        "BulkAltdata",
        "oil_gas_production",
    ),
    "enterprise_bulk_altdata_operating_previews_published_retrieve": (
        "ortex._generated.enterprise.bulk",
        "BulkAltdata",
        "operating_previews_published",
    ),
    "enterprise_bulk_altdata_operating_previews_retrieve": (
        "ortex._generated.enterprise.bulk",
        "BulkAltdata",
        "operating_previews",
    ),
    "enterprise_bulk_altdata_power_generation_published_retrieve": (
        "ortex._generated.enterprise.bulk",
        "BulkAltdata",
        "power_generation_published",
    ),
    "enterprise_bulk_altdata_power_generation_retrieve": (
        "ortex._generated.enterprise.bulk",
        "BulkAltdata",
        "power_generation",
    ),
    "enterprise_bulk_altdata_prescription_volumes_published_retrieve": (
        "ortex._generated.enterprise.bulk",
        "BulkAltdata",
        "prescription_volumes_published",
    ),
    "enterprise_bulk_altdata_prescription_volumes_retrieve": (
        "ortex._generated.enterprise.bulk",
        "BulkAltdata",
        "prescription_volumes",
    ),
    "enterprise_bulk_altdata_private_offerings_published_retrieve": (
        "ortex._generated.enterprise.bulk",
        "BulkAltdata",
        "private_offerings_published",
    ),
    "enterprise_bulk_altdata_private_offerings_retrieve": (
        "ortex._generated.enterprise.bulk",
        "BulkAltdata",
        "private_offerings",
    ),
    "enterprise_bulk_altdata_retail_power_prices_published_retrieve": (
        "ortex._generated.enterprise.bulk",
        "BulkAltdata",
        "retail_power_prices_published",
    ),
    "enterprise_bulk_altdata_retail_power_prices_retrieve": (
        "ortex._generated.enterprise.bulk",
        "BulkAltdata",
        "retail_power_prices",
    ),
    "enterprise_bulk_altdata_rideshare_trips_published_retrieve": (
        "ortex._generated.enterprise.bulk",
        "BulkAltdata",
        "rideshare_trips_published",
    ),
    "enterprise_bulk_altdata_rideshare_trips_retrieve": (
        "ortex._generated.enterprise.bulk",
        "BulkAltdata",
        "rideshare_trips",
    ),
    "enterprise_bulk_altdata_securities_broker_financials_published_retrieve": (
        "ortex._generated.enterprise.bulk",
        "BulkAltdata",
        "securities_broker_financials_published",
    ),
    "enterprise_bulk_altdata_securities_broker_financials_retrieve": (
        "ortex._generated.enterprise.bulk",
        "BulkAltdata",
        "securities_broker_financials",
    ),
    "enterprise_bulk_altdata_share_buybacks_published_retrieve": (
        "ortex._generated.enterprise.bulk",
        "BulkAltdata",
        "share_buybacks_published",
    ),
    "enterprise_bulk_altdata_share_buybacks_retrieve": (
        "ortex._generated.enterprise.bulk",
        "BulkAltdata",
        "share_buybacks",
    ),
    "enterprise_bulk_altdata_solar_interconnections_published_retrieve": (
        "ortex._generated.enterprise.bulk",
        "BulkAltdata",
        "solar_interconnections_published",
    ),
    "enterprise_bulk_altdata_solar_interconnections_retrieve": (
        "ortex._generated.enterprise.bulk",
        "BulkAltdata",
        "solar_interconnections",
    ),
    "enterprise_bulk_altdata_space_launches_published_retrieve": (
        "ortex._generated.enterprise.bulk",
        "BulkAltdata",
        "space_launches_published",
    ),
    "enterprise_bulk_altdata_space_launches_retrieve": (
        "ortex._generated.enterprise.bulk",
        "BulkAltdata",
        "space_launches",
    ),
    "enterprise_bulk_altdata_telecom_subscribers_published_retrieve": (
        "ortex._generated.enterprise.bulk",
        "BulkAltdata",
        "telecom_subscribers_published",
    ),
    "enterprise_bulk_altdata_telecom_subscribers_retrieve": (
        "ortex._generated.enterprise.bulk",
        "BulkAltdata",
        "telecom_subscribers",
    ),
    "enterprise_bulk_altdata_transit_ridership_published_retrieve": (
        "ortex._generated.enterprise.bulk",
        "BulkAltdata",
        "transit_ridership_published",
    ),
    "enterprise_bulk_altdata_transit_ridership_retrieve": (
        "ortex._generated.enterprise.bulk",
        "BulkAltdata",
        "transit_ridership",
    ),
    "enterprise_bulk_altdata_vehicle_registrations_published_retrieve": (
        "ortex._generated.enterprise.bulk",
        "BulkAltdata",
        "vehicle_registrations_published",
    ),
    "enterprise_bulk_altdata_vehicle_registrations_retrieve": (
        "ortex._generated.enterprise.bulk",
        "BulkAltdata",
        "vehicle_registrations",
    ),
    "enterprise_bulk_altdata_vehicle_safety_published_retrieve": (
        "ortex._generated.enterprise.bulk",
        "BulkAltdata",
        "vehicle_safety_published",
    ),
    "enterprise_bulk_altdata_vehicle_safety_retrieve": (
        "ortex._generated.enterprise.bulk",
        "BulkAltdata",
        "vehicle_safety",
    ),
    "enterprise_bulk_availability_retrieve": (
        "ortex._generated.enterprise.bulk",
        "BulkShort",
        "availability",
    ),
    "enterprise_bulk_bonds_short_interest_retrieve": (
        "ortex._generated.enterprise.bulk",
        "BulkBonds",
        "short_interest",
    ),
    "enterprise_bulk_closing_prices_retrieve": (
        "ortex._generated.enterprise.bulk",
        "BulkReference",
        "closing_prices",
    ),
    "enterprise_bulk_ctb_retrieve": (
        "ortex._generated.enterprise.bulk",
        "BulkShort",
        "ctb",
    ),
    "enterprise_bulk_dividends_forecast_vintage_retrieve": (
        "ortex._generated.enterprise.bulk",
        "BulkDividends",
        "forecast_vintage",
    ),
    "enterprise_bulk_dtc_retrieve": (
        "ortex._generated.enterprise.bulk",
        "BulkShort",
        "dtc",
    ),
    "enterprise_bulk_esma_positions_retrieve": (
        "ortex._generated.enterprise.bulk",
        "BulkShort",
        "esma_positions",
    ),
    "enterprise_bulk_free_float_retrieve": (
        "ortex._generated.enterprise.bulk",
        "BulkReference",
        "free_float",
    ),
    "enterprise_bulk_ftd_retrieve": (
        "ortex._generated.enterprise.bulk",
        "BulkShort",
        "ftd",
    ),
    "enterprise_bulk_market_cap_retrieve": (
        "ortex._generated.enterprise.bulk",
        "BulkReference",
        "market_cap",
    ),
    "enterprise_bulk_official_short_interest_retrieve": (
        "ortex._generated.enterprise.bulk",
        "BulkShort",
        "official_short_interest",
    ),
    "enterprise_bulk_short_interest_retrieve": (
        "ortex._generated.enterprise.bulk",
        "BulkShort",
        "short_interest",
    ),
    "enterprise_bulk_short_score_retrieve": (
        "ortex._generated.enterprise.bulk",
        "BulkShort",
        "short_score",
    ),
    "enterprise_bulk_threshold_list_retrieve": (
        "ortex._generated.enterprise.bulk",
        "BulkShort",
        "threshold_list",
    ),
    "enterprise_buybacks_retrieve": (
        "ortex._generated.enterprise.bulk",
        "BulkBuybacks",
        "executions",
    ),
    "enterprise_constituents_retrieve": (
        "ortex._generated.enterprise.bulk",
        "BulkReference",
        "constituents",
    ),
    "enterprise_corporate_actions_retrieve": (
        "ortex._generated.enterprise.bulk",
        "BulkCorporateActions",
        "events",
    ),
    "enterprise_dividends_declarations_retrieve": (
        "ortex._generated.enterprise.bulk",
        "BulkDividends",
        "declarations",
    ),
    "enterprise_dividends_forecasts_retrieve": (
        "ortex._generated.enterprise.bulk",
        "BulkDividends",
        "forecasts",
    ),
    "enterprise_dividends_index_points_expiries_retrieve": (
        "ortex._generated.enterprise.reference",
        "ReferenceDividends",
        "index_points_expiries",
    ),
    "enterprise_dividends_index_points_expiry_constituents_retrieve": (
        "ortex._generated.enterprise.reference",
        "ReferenceDividends",
        "index_points_expiry_constituents",
    ),
    "enterprise_dividends_index_points_retrieve": (
        "ortex._generated.enterprise.reference",
        "ReferenceDividends",
        "index_points",
    ),
    "enterprise_dividends_retrieve": (
        "ortex._generated.enterprise.bulk",
        "BulkDividends",
        "history",
    ),
    "enterprise_dividends_scorecard_retrieve": (
        "ortex._generated.enterprise.reference",
        "ReferenceDividends",
        "scorecard",
    ),
    "enterprise_estimates_analyst_actions_retrieve": (
        "ortex._generated.enterprise.bulk",
        "BulkEstimates",
        "analyst_actions",
    ),
    "enterprise_estimates_consensus_retrieve": (
        "ortex._generated.enterprise.bulk",
        "BulkEstimates",
        "consensus",
    ),
    "enterprise_estimates_reported_results_retrieve": (
        "ortex._generated.enterprise.bulk",
        "BulkEstimates",
        "reported_results",
    ),
    "enterprise_etf_daily_retrieve": (
        "ortex._generated.enterprise.bulk",
        "BulkEtf",
        "daily",
    ),
    "enterprise_etf_flows_retrieve": (
        "ortex._generated.enterprise.bulk",
        "BulkEtf",
        "flows",
    ),
    "enterprise_etf_funds_retrieve": (
        "ortex._generated.enterprise.reference",
        "ReferenceEtf",
        "funds",
    ),
    "enterprise_etf_history_retrieve": (
        "ortex._generated.enterprise.stock",
        "StockEtf",
        "history",
    ),
    "enterprise_etf_holders_retrieve": (
        "ortex._generated.enterprise.stock",
        "StockEtf",
        "holders",
    ),
    "enterprise_etf_holdings_bulk_retrieve": (
        "ortex._generated.enterprise.bulk",
        "BulkEtf",
        "holdings",
    ),
    "enterprise_etf_holdings_changes_retrieve": (
        "ortex._generated.enterprise.stock",
        "StockEtf",
        "holdings_changes",
    ),
    "enterprise_etf_holdings_retrieve": (
        "ortex._generated.enterprise.stock",
        "StockEtf",
        "holdings",
    ),
    "enterprise_etf_implied_demand_retrieve": (
        "ortex._generated.enterprise.bulk",
        "BulkEtf",
        "implied_demand",
    ),
    "enterprise_events_earnings_retrieve": (
        "ortex._generated.enterprise.bulk",
        "BulkEvents",
        "earnings",
    ),
    "enterprise_events_government_trades_retrieve": (
        "ortex._generated.enterprise.bulk",
        "BulkEvents",
        "government_trades",
    ),
    "enterprise_historic_volatility_retrieve": (
        "ortex._generated.enterprise.bulk",
        "BulkVolatility",
        "historic",
    ),
    "enterprise_implied_volatility_retrieve": (
        "ortex._generated.enterprise.bulk",
        "BulkVolatility",
        "implied",
    ),
    "enterprise_index_rebalance_detail_retrieve": (
        "ortex._generated.enterprise.bulk",
        "BulkIndexRebalance",
        "detail",
    ),
    "enterprise_index_rebalance_digest_retrieve": (
        "ortex._generated.enterprise.bulk",
        "BulkIndexRebalance",
        "digest",
    ),
    "enterprise_index_rebalance_index_list_retrieve": (
        "ortex._generated.enterprise.reference",
        "ReferenceIndexRebalance",
        "indices",
    ),
    "enterprise_index_rebalance_overview_retrieve": (
        "ortex._generated.enterprise.bulk",
        "BulkIndexRebalance",
        "overview",
    ),
    "enterprise_indices_changes_retrieve": (
        "ortex._generated.enterprise.bulk",
        "BulkIndices",
        "changes",
    ),
    "enterprise_indices_membership_coverage_retrieve": (
        "ortex._generated.enterprise.reference",
        "ReferenceIndices",
        "membership_coverage",
    ),
    "enterprise_indices_membership_retrieve": (
        "ortex._generated.enterprise.bulk",
        "BulkIndices",
        "membership",
    ),
    "enterprise_indices_spells_retrieve": (
        "ortex._generated.enterprise.bulk",
        "BulkIndices",
        "spells",
    ),
    "enterprise_insider_history_retrieve": (
        "ortex._generated.enterprise.bulk",
        "BulkInsiders",
        "insider_history",
    ),
    "enterprise_insider_transactions_retrieve": (
        "ortex._generated.enterprise.bulk",
        "BulkInsiders",
        "transactions",
    ),
    "enterprise_insiders_coverage_retrieve": (
        "ortex._generated.enterprise.reference",
        "ReferenceInsiders",
        "coverage",
    ),
    "enterprise_insiders_form144_retrieve": (
        "ortex._generated.enterprise.bulk",
        "BulkInsiders",
        "form144",
    ),
    "enterprise_insiders_global_transactions_retrieve": (
        "ortex._generated.enterprise.bulk",
        "BulkInsiders",
        "global_transactions",
    ),
    "enterprise_insiders_holdings_retrieve": (
        "ortex._generated.enterprise.bulk",
        "BulkInsiders",
        "holdings",
    ),
    "enterprise_logos_token_create": (
        "ortex._generated.enterprise.logos",
        "LogosToken",
        "create",
    ),
    "enterprise_market_altdata_ai_compute_capacity_retrieve": (
        "ortex._generated.enterprise.market",
        "MarketAltdata",
        "ai_compute_capacity",
    ),
    "enterprise_market_altdata_air_traffic_retrieve": (
        "ortex._generated.enterprise.market",
        "MarketAltdata",
        "air_traffic",
    ),
    "enterprise_market_altdata_alcohol_sales_retrieve": (
        "ortex._generated.enterprise.market",
        "MarketAltdata",
        "alcohol_sales",
    ),
    "enterprise_market_altdata_capital_expenditure_retrieve": (
        "ortex._generated.enterprise.market",
        "MarketAltdata",
        "capital_expenditure",
    ),
    "enterprise_market_altdata_computing_cost_retrieve": (
        "ortex._generated.enterprise.market",
        "MarketAltdata",
        "computing_cost",
    ),
    "enterprise_market_altdata_construction_spending_retrieve": (
        "ortex._generated.enterprise.market",
        "MarketAltdata",
        "construction_spending",
    ),
    "enterprise_market_altdata_degree_days_retrieve": (
        "ortex._generated.enterprise.market",
        "MarketAltdata",
        "degree_days",
    ),
    "enterprise_market_altdata_drug_prices_retrieve": (
        "ortex._generated.enterprise.market",
        "MarketAltdata",
        "drug_prices",
    ),
    "enterprise_market_altdata_economic_output_retrieve": (
        "ortex._generated.enterprise.market",
        "MarketAltdata",
        "economic_output",
    ),
    "enterprise_market_altdata_electricity_sales_retrieve": (
        "ortex._generated.enterprise.market",
        "MarketAltdata",
        "electricity_sales",
    ),
    "enterprise_market_altdata_freight_capacity_retrieve": (
        "ortex._generated.enterprise.market",
        "MarketAltdata",
        "freight_capacity",
    ),
    "enterprise_market_altdata_futures_positioning_retrieve": (
        "ortex._generated.enterprise.market",
        "MarketAltdata",
        "futures_positioning",
    ),
    "enterprise_market_altdata_gaming_revenue_retrieve": (
        "ortex._generated.enterprise.market",
        "MarketAltdata",
        "gaming_revenue",
    ),
    "enterprise_market_altdata_healthcare_enrollment_retrieve": (
        "ortex._generated.enterprise.market",
        "MarketAltdata",
        "healthcare_enrollment",
    ),
    "enterprise_market_altdata_inflation_retrieve": (
        "ortex._generated.enterprise.market",
        "MarketAltdata",
        "inflation",
    ),
    "enterprise_market_altdata_labor_market_retrieve": (
        "ortex._generated.enterprise.market",
        "MarketAltdata",
        "labor_market",
    ),
    "enterprise_market_altdata_layoff_notices_retrieve": (
        "ortex._generated.enterprise.market",
        "MarketAltdata",
        "layoff_notices",
    ),
    "enterprise_market_altdata_livestock_disease_retrieve": (
        "ortex._generated.enterprise.market",
        "MarketAltdata",
        "livestock_disease",
    ),
    "enterprise_market_altdata_llm_token_prices_retrieve": (
        "ortex._generated.enterprise.market",
        "MarketAltdata",
        "llm_token_prices",
    ),
    "enterprise_market_altdata_llm_token_volume_retrieve": (
        "ortex._generated.enterprise.market",
        "MarketAltdata",
        "llm_token_volume",
    ),
    "enterprise_market_altdata_policy_rates_retrieve": (
        "ortex._generated.enterprise.market",
        "MarketAltdata",
        "policy_rates",
    ),
    "enterprise_market_altdata_positioning_gauge_retrieve": (
        "ortex._generated.enterprise.market",
        "MarketAltdata",
        "positioning_gauge",
    ),
    "enterprise_market_altdata_private_offerings_retrieve": (
        "ortex._generated.enterprise.market",
        "MarketAltdata",
        "private_offerings",
    ),
    "enterprise_market_altdata_retail_power_prices_retrieve": (
        "ortex._generated.enterprise.market",
        "MarketAltdata",
        "retail_power_prices",
    ),
    "enterprise_market_altdata_shipping_traffic_retrieve": (
        "ortex._generated.enterprise.market",
        "MarketAltdata",
        "shipping_traffic",
    ),
    "enterprise_market_altdata_solar_interconnections_retrieve": (
        "ortex._generated.enterprise.market",
        "MarketAltdata",
        "solar_interconnections",
    ),
    "enterprise_market_altdata_trade_flows_retrieve": (
        "ortex._generated.enterprise.market",
        "MarketAltdata",
        "trade_flows",
    ),
    "enterprise_market_altdata_treasury_cash_retrieve": (
        "ortex._generated.enterprise.market",
        "MarketAltdata",
        "treasury_cash",
    ),
    "enterprise_market_altdata_vehicle_registrations_retrieve": (
        "ortex._generated.enterprise.market",
        "MarketAltdata",
        "vehicle_registrations",
    ),
    "enterprise_market_altdata_visitor_arrivals_retrieve": (
        "ortex._generated.enterprise.market",
        "MarketAltdata",
        "visitor_arrivals",
    ),
    "enterprise_market_intelligence_content_retrieve": (
        "ortex._generated.enterprise.bulk",
        "BulkMarketIntelligence",
        "content",
    ),
    "enterprise_market_macro_events_retrieve": (
        "ortex._generated.enterprise.market",
        "MarketEvents",
        "macro_events",
    ),
    "enterprise_options_flow_open_interest_retrieve": (
        "ortex._generated.enterprise.bulk",
        "BulkOptions",
        "flow_open_interest",
    ),
    "enterprise_options_flow_retrieve": (
        "ortex._generated.enterprise.bulk",
        "BulkOptions",
        "flow",
    ),
    "enterprise_options_flow_summary_retrieve": (
        "ortex._generated.enterprise.bulk",
        "BulkOptions",
        "flow_summary",
    ),
    "enterprise_options_pcr_ts_retrieve": (
        "ortex._generated.enterprise.bulk",
        "BulkOptions",
        "pcr_ts",
    ),
    "enterprise_reference_altdata_retrieve": (
        "ortex._generated.enterprise.reference",
        "ReferenceAltdata",
        "catalog",
    ),
    "enterprise_reference_companies_list_retrieve": (
        "ortex._generated.enterprise.reference",
        "ReferenceCompanies",
        "list",
    ),
    "enterprise_reference_exchanges_retrieve": (
        "ortex._generated.enterprise.reference",
        "ReferenceExchanges",
        "list",
    ),
    "enterprise_reference_indices_retrieve": (
        "ortex._generated.enterprise.reference",
        "ReferenceIndices",
        "list",
    ),
    "enterprise_reference_listings_list_retrieve": (
        "ortex._generated.enterprise.reference",
        "ReferenceListings",
        "list",
    ),
    "enterprise_reference_securities_list_retrieve": (
        "ortex._generated.enterprise.reference",
        "ReferenceSecurities",
        "list",
    ),
    "enterprise_reference_themes_catalog_retrieve": (
        "ortex._generated.enterprise.reference",
        "ReferenceThemes",
        "catalog",
    ),
    "enterprise_short_interest_intraday_retrieve": (
        "ortex._generated.enterprise.bulk",
        "BulkShort",
        "short_interest_intraday",
    ),
    "enterprise_stock_activist_filings_retrieve": (
        "ortex._generated.enterprise.stock",
        "StockActivist",
        "filings",
    ),
    "enterprise_stock_altdata_ai_compute_capacity_retrieve": (
        "ortex._generated.enterprise.stock",
        "StockAltdata",
        "ai_compute_capacity",
    ),
    "enterprise_stock_altdata_air_traffic_retrieve": (
        "ortex._generated.enterprise.stock",
        "StockAltdata",
        "air_traffic",
    ),
    "enterprise_stock_altdata_alcohol_sales_retrieve": (
        "ortex._generated.enterprise.stock",
        "StockAltdata",
        "alcohol_sales",
    ),
    "enterprise_stock_altdata_autonomous_vehicles_retrieve": (
        "ortex._generated.enterprise.stock",
        "StockAltdata",
        "autonomous_vehicles",
    ),
    "enterprise_stock_altdata_bank_fundamentals_retrieve": (
        "ortex._generated.enterprise.stock",
        "StockAltdata",
        "bank_fundamentals",
    ),
    "enterprise_stock_altdata_capital_expenditure_retrieve": (
        "ortex._generated.enterprise.stock",
        "StockAltdata",
        "capital_expenditure",
    ),
    "enterprise_stock_altdata_captive_finance_retrieve": (
        "ortex._generated.enterprise.stock",
        "StockAltdata",
        "captive_finance",
    ),
    "enterprise_stock_altdata_clinical_trials_retrieve": (
        "ortex._generated.enterprise.stock",
        "StockAltdata",
        "clinical_trials",
    ),
    "enterprise_stock_altdata_consumer_complaints_retrieve": (
        "ortex._generated.enterprise.stock",
        "StockAltdata",
        "consumer_complaints",
    ),
    "enterprise_stock_altdata_consumer_credit_retrieve": (
        "ortex._generated.enterprise.stock",
        "StockAltdata",
        "consumer_credit",
    ),
    "enterprise_stock_altdata_defense_awards_retrieve": (
        "ortex._generated.enterprise.stock",
        "StockAltdata",
        "defense_awards",
    ),
    "enterprise_stock_altdata_dilution_filings_retrieve": (
        "ortex._generated.enterprise.stock",
        "StockAltdata",
        "dilution_filings",
    ),
    "enterprise_stock_altdata_drug_prices_retrieve": (
        "ortex._generated.enterprise.stock",
        "StockAltdata",
        "drug_prices",
    ),
    "enterprise_stock_altdata_electricity_retail_share_retrieve": (
        "ortex._generated.enterprise.stock",
        "StockAltdata",
        "electricity_retail_share",
    ),
    "enterprise_stock_altdata_electricity_sales_retrieve": (
        "ortex._generated.enterprise.stock",
        "StockAltdata",
        "electricity_sales",
    ),
    "enterprise_stock_altdata_fda_regulatory_events_retrieve": (
        "ortex._generated.enterprise.stock",
        "StockAltdata",
        "fda_regulatory_events",
    ),
    "enterprise_stock_altdata_federal_awards_retrieve": (
        "ortex._generated.enterprise.stock",
        "StockAltdata",
        "federal_awards",
    ),
    "enterprise_stock_altdata_filing_red_flags_retrieve": (
        "ortex._generated.enterprise.stock",
        "StockAltdata",
        "filing_red_flags",
    ),
    "enterprise_stock_altdata_futures_broker_financials_retrieve": (
        "ortex._generated.enterprise.stock",
        "StockAltdata",
        "futures_broker_financials",
    ),
    "enterprise_stock_altdata_game_licenses_retrieve": (
        "ortex._generated.enterprise.stock",
        "StockAltdata",
        "game_licenses",
    ),
    "enterprise_stock_altdata_gaming_revenue_retrieve": (
        "ortex._generated.enterprise.stock",
        "StockAltdata",
        "gaming_revenue",
    ),
    "enterprise_stock_altdata_holder_distribution_retrieve": (
        "ortex._generated.enterprise.stock",
        "StockAltdata",
        "holder_distribution",
    ),
    "enterprise_stock_altdata_insider_clusters_retrieve": (
        "ortex._generated.enterprise.stock",
        "StockAltdata",
        "insider_clusters",
    ),
    "enterprise_stock_altdata_insurance_premiums_retrieve": (
        "ortex._generated.enterprise.stock",
        "StockAltdata",
        "insurance_premiums",
    ),
    "enterprise_stock_altdata_layoff_notices_retrieve": (
        "ortex._generated.enterprise.stock",
        "StockAltdata",
        "layoff_notices",
    ),
    "enterprise_stock_altdata_listing_risk_retrieve": (
        "ortex._generated.enterprise.stock",
        "StockAltdata",
        "listing_risk",
    ),
    "enterprise_stock_altdata_llm_token_prices_retrieve": (
        "ortex._generated.enterprise.stock",
        "StockAltdata",
        "llm_token_prices",
    ),
    "enterprise_stock_altdata_llm_token_volume_retrieve": (
        "ortex._generated.enterprise.stock",
        "StockAltdata",
        "llm_token_volume",
    ),
    "enterprise_stock_altdata_medical_devices_retrieve": (
        "ortex._generated.enterprise.stock",
        "StockAltdata",
        "medical_devices",
    ),
    "enterprise_stock_altdata_mine_production_retrieve": (
        "ortex._generated.enterprise.stock",
        "StockAltdata",
        "mine_production",
    ),
    "enterprise_stock_altdata_monthly_revenue_retrieve": (
        "ortex._generated.enterprise.stock",
        "StockAltdata",
        "monthly_revenue",
    ),
    "enterprise_stock_altdata_mortgage_originations_retrieve": (
        "ortex._generated.enterprise.stock",
        "StockAltdata",
        "mortgage_originations",
    ),
    "enterprise_stock_altdata_nuclear_output_retrieve": (
        "ortex._generated.enterprise.stock",
        "StockAltdata",
        "nuclear_output",
    ),
    "enterprise_stock_altdata_observations_retrieve": (
        "ortex._generated.enterprise.stock",
        "StockAltdata",
        "observations",
    ),
    "enterprise_stock_altdata_oil_gas_production_retrieve": (
        "ortex._generated.enterprise.stock",
        "StockAltdata",
        "oil_gas_production",
    ),
    "enterprise_stock_altdata_operating_previews_retrieve": (
        "ortex._generated.enterprise.stock",
        "StockAltdata",
        "operating_previews",
    ),
    "enterprise_stock_altdata_power_generation_retrieve": (
        "ortex._generated.enterprise.stock",
        "StockAltdata",
        "power_generation",
    ),
    "enterprise_stock_altdata_prescription_volumes_retrieve": (
        "ortex._generated.enterprise.stock",
        "StockAltdata",
        "prescription_volumes",
    ),
    "enterprise_stock_altdata_private_offerings_retrieve": (
        "ortex._generated.enterprise.stock",
        "StockAltdata",
        "private_offerings",
    ),
    "enterprise_stock_altdata_retail_positioning_retrieve": (
        "ortex._generated.enterprise.stock",
        "StockAltdata",
        "retail_positioning",
    ),
    "enterprise_stock_altdata_retail_power_prices_retrieve": (
        "ortex._generated.enterprise.stock",
        "StockAltdata",
        "retail_power_prices",
    ),
    "enterprise_stock_altdata_rideshare_trips_retrieve": (
        "ortex._generated.enterprise.stock",
        "StockAltdata",
        "rideshare_trips",
    ),
    "enterprise_stock_altdata_securities_broker_financials_retrieve": (
        "ortex._generated.enterprise.stock",
        "StockAltdata",
        "securities_broker_financials",
    ),
    "enterprise_stock_altdata_share_buybacks_retrieve": (
        "ortex._generated.enterprise.stock",
        "StockAltdata",
        "share_buybacks",
    ),
    "enterprise_stock_altdata_signals_retrieve": (
        "ortex._generated.enterprise.stock",
        "StockAltdata",
        "signals",
    ),
    "enterprise_stock_altdata_solar_interconnections_retrieve": (
        "ortex._generated.enterprise.stock",
        "StockAltdata",
        "solar_interconnections",
    ),
    "enterprise_stock_altdata_space_launches_retrieve": (
        "ortex._generated.enterprise.stock",
        "StockAltdata",
        "space_launches",
    ),
    "enterprise_stock_altdata_telecom_subscribers_retrieve": (
        "ortex._generated.enterprise.stock",
        "StockAltdata",
        "telecom_subscribers",
    ),
    "enterprise_stock_altdata_transit_ridership_retrieve": (
        "ortex._generated.enterprise.stock",
        "StockAltdata",
        "transit_ridership",
    ),
    "enterprise_stock_altdata_vehicle_registrations_retrieve": (
        "ortex._generated.enterprise.stock",
        "StockAltdata",
        "vehicle_registrations",
    ),
    "enterprise_stock_altdata_vehicle_safety_retrieve": (
        "ortex._generated.enterprise.stock",
        "StockAltdata",
        "vehicle_safety",
    ),
    "enterprise_stock_availability_retrieve": (
        "ortex._generated.enterprise.stock",
        "StockShort",
        "availability",
    ),
    "enterprise_stock_average_volume_retrieve": (
        "ortex._generated.enterprise.stock",
        "StockVolume",
        "average",
    ),
    "enterprise_stock_bond_holders_retrieve": (
        "ortex._generated.enterprise.stock",
        "StockBonds",
        "fund_holders",
    ),
    "enterprise_stock_bond_lending_retrieve": (
        "ortex._generated.enterprise.stock",
        "StockBonds",
        "lending",
    ),
    "enterprise_stock_bonds_short_interest_retrieve": (
        "ortex._generated.enterprise.stock",
        "StockBonds",
        "short_interest",
    ),
    "enterprise_stock_buybacks_retrieve": (
        "ortex._generated.enterprise.stock",
        "StockBuybacks",
        "executions",
    ),
    "enterprise_stock_closing_prices_retrieve": (
        "ortex._generated.enterprise.stock",
        "StockReference",
        "closing_prices",
    ),
    "enterprise_stock_corporate_actions_retrieve": (
        "ortex._generated.enterprise.stock",
        "StockCorporateActions",
        "events",
    ),
    "enterprise_stock_ctb_retrieve": (
        "ortex._generated.enterprise.stock",
        "StockShort",
        "ctb",
    ),
    "enterprise_stock_dividends_forecast_history_retrieve": (
        "ortex._generated.enterprise.stock",
        "StockDividends",
        "forecast_history",
    ),
    "enterprise_stock_dividends_forecast_retrieve": (
        "ortex._generated.enterprise.stock",
        "StockDividends",
        "forecast",
    ),
    "enterprise_stock_dividends_retrieve": (
        "ortex._generated.enterprise.stock",
        "StockDividends",
        "history",
    ),
    "enterprise_stock_dtc_retrieve": (
        "ortex._generated.enterprise.stock",
        "StockShort",
        "dtc",
    ),
    "enterprise_stock_earnings_retrieve": (
        "ortex._generated.enterprise.stock",
        "StockEvents",
        "earnings",
    ),
    "enterprise_stock_esma_positions_retrieve": (
        "ortex._generated.enterprise.stock",
        "StockShort",
        "esma_positions",
    ),
    "enterprise_stock_estimates_analyst_actions_retrieve": (
        "ortex._generated.enterprise.stock",
        "StockEstimates",
        "analyst_actions",
    ),
    "enterprise_stock_estimates_analyst_consensus_retrieve": (
        "ortex._generated.enterprise.stock",
        "StockEstimates",
        "analyst_consensus",
    ),
    "enterprise_stock_estimates_consensus_retrieve": (
        "ortex._generated.enterprise.stock",
        "StockEstimates",
        "consensus",
    ),
    "enterprise_stock_estimates_reported_results_retrieve": (
        "ortex._generated.enterprise.stock",
        "StockEstimates",
        "reported_results",
    ),
    "enterprise_stock_etf_implied_demand_retrieve": (
        "ortex._generated.enterprise.stock",
        "StockEtf",
        "implied_demand",
    ),
    "enterprise_stock_free_float_retrieve": (
        "ortex._generated.enterprise.stock",
        "StockReference",
        "free_float",
    ),
    "enterprise_stock_ftd_retrieve": (
        "ortex._generated.enterprise.stock",
        "StockShort",
        "ftd",
    ),
    "enterprise_stock_fundamentals_balance_retrieve": (
        "ortex._generated.enterprise.stock",
        "StockFundamentals",
        "balance",
    ),
    "enterprise_stock_fundamentals_cash_retrieve": (
        "ortex._generated.enterprise.stock",
        "StockFundamentals",
        "cash",
    ),
    "enterprise_stock_fundamentals_income_retrieve": (
        "ortex._generated.enterprise.stock",
        "StockFundamentals",
        "income",
    ),
    "enterprise_stock_fundamentals_ratios_retrieve": (
        "ortex._generated.enterprise.stock",
        "StockFundamentals",
        "ratios",
    ),
    "enterprise_stock_fundamentals_summary_retrieve": (
        "ortex._generated.enterprise.stock",
        "StockFundamentals",
        "summary",
    ),
    "enterprise_stock_fundamentals_valuation_retrieve": (
        "ortex._generated.enterprise.stock",
        "StockFundamentals",
        "valuation",
    ),
    "enterprise_stock_government_trades_retrieve": (
        "ortex._generated.enterprise.stock",
        "StockEvents",
        "government_trades",
    ),
    "enterprise_stock_historic_volatility_retrieve": (
        "ortex._generated.enterprise.stock",
        "StockVolatility",
        "historic",
    ),
    "enterprise_stock_implied_volatility_retrieve": (
        "ortex._generated.enterprise.stock",
        "StockVolatility",
        "implied",
    ),
    "enterprise_stock_insider_transactions_retrieve": (
        "ortex._generated.enterprise.stock",
        "StockInsiders",
        "transactions",
    ),
    "enterprise_stock_insiders_form144_retrieve": (
        "ortex._generated.enterprise.stock",
        "StockInsiders",
        "form144",
    ),
    "enterprise_stock_insiders_global_transactions_retrieve": (
        "ortex._generated.enterprise.stock",
        "StockInsiders",
        "global_transactions",
    ),
    "enterprise_stock_insiders_holdings_retrieve": (
        "ortex._generated.enterprise.stock",
        "StockInsiders",
        "holdings",
    ),
    "enterprise_stock_institutional_holders_retrieve": (
        "ortex._generated.enterprise.stock",
        "StockInstitutional",
        "holders",
    ),
    "enterprise_stock_isin_history_retrieve": (
        "ortex._generated.enterprise.stock",
        "StockReference",
        "isin_history",
    ),
    "enterprise_stock_listings_retrieve": (
        "ortex._generated.enterprise.stock",
        "StockReference",
        "listings",
    ),
    "enterprise_stock_market_cap_retrieve": (
        "ortex._generated.enterprise.stock",
        "StockReference",
        "market_cap",
    ),
    "enterprise_stock_market_intelligence_content_retrieve": (
        "ortex._generated.enterprise.stock",
        "StockMarketIntelligence",
        "content",
    ),
    "enterprise_stock_official_short_interest_retrieve": (
        "ortex._generated.enterprise.stock",
        "StockShort",
        "official_short_interest",
    ),
    "enterprise_stock_options_chain_retrieve": (
        "ortex._generated.enterprise.stock",
        "StockOptions",
        "chain",
    ),
    "enterprise_stock_options_details_retrieve": (
        "ortex._generated.enterprise.stock",
        "StockOptions",
        "details",
    ),
    "enterprise_stock_options_expiries_retrieve": (
        "ortex._generated.enterprise.stock",
        "StockOptions",
        "expiries",
    ),
    "enterprise_stock_options_flow_retrieve": (
        "ortex._generated.enterprise.stock",
        "StockOptions",
        "flow",
    ),
    "enterprise_stock_options_flow_summary_retrieve": (
        "ortex._generated.enterprise.stock",
        "StockOptions",
        "flow_summary",
    ),
    "enterprise_stock_options_moneyness_ts_retrieve": (
        "ortex._generated.enterprise.stock",
        "StockOptions",
        "moneyness_ts",
    ),
    "enterprise_stock_options_open_interest_ts_retrieve": (
        "ortex._generated.enterprise.stock",
        "StockOptions",
        "open_interest_ts",
    ),
    "enterprise_stock_options_pcr_retrieve": (
        "ortex._generated.enterprise.stock",
        "StockOptions",
        "pcr",
    ),
    "enterprise_stock_options_pcr_ts_retrieve": (
        "ortex._generated.enterprise.stock",
        "StockOptions",
        "pcr_ts",
    ),
    "enterprise_stock_peers_retrieve": (
        "ortex._generated.enterprise.stock",
        "StockPeers",
        "ranked",
    ),
    "enterprise_stock_reports_retrieve": (
        "ortex._generated.enterprise.bulk",
        "BulkMarketIntelligence",
        "stock_reports",
    ),
    "enterprise_stock_scores_retrieve": (
        "ortex._generated.enterprise.bulk",
        "BulkScores",
        "stock_scores",
    ),
    "enterprise_stock_short_interest_intraday_retrieve": (
        "ortex._generated.enterprise.stock",
        "StockShort",
        "short_interest_intraday",
    ),
    "enterprise_stock_short_interest_live_retrieve": (
        "ortex._generated.enterprise.stock",
        "StockShort",
        "short_interest_live",
    ),
    "enterprise_stock_short_interest_retrieve": (
        "ortex._generated.enterprise.stock",
        "StockShort",
        "short_interest",
    ),
    "enterprise_stock_short_score_retrieve": (
        "ortex._generated.enterprise.stock",
        "StockShort",
        "short_score",
    ),
    "enterprise_stock_stock_reports_retrieve": (
        "ortex._generated.enterprise.stock",
        "StockMarketIntelligence",
        "stock_reports",
    ),
    "enterprise_stock_stock_scores_retrieve": (
        "ortex._generated.enterprise.stock",
        "StockScores",
        "stock_scores",
    ),
    "enterprise_stock_themes_company_retrieve": (
        "ortex._generated.enterprise.stock",
        "StockThemes",
        "company",
    ),
    "enterprise_stock_threshold_list_retrieve": (
        "ortex._generated.enterprise.stock",
        "StockShort",
        "threshold_list",
    ),
    "enterprise_stock_ticker_history_retrieve": (
        "ortex._generated.enterprise.stock",
        "StockReference",
        "ticker_history",
    ),
    "etf_flows_retrieve": (
        "ortex._generated.retail.bulk",
        "BulkEtf",
        "flows",
    ),
    "etf_holders_retrieve": (
        "ortex._generated.retail.stock",
        "StockEtf",
        "holders",
    ),
    "etf_holdings_retrieve": (
        "ortex._generated.retail.stock",
        "StockEtf",
        "holdings",
    ),
    "etf_implied_demand_retrieve": (
        "ortex._generated.retail.stock",
        "StockEtf",
        "implied_demand",
    ),
    "events_earnings_retrieve": (
        "ortex._generated.retail.bulk",
        "BulkEvents",
        "earnings",
    ),
    "events_government_trades_retrieve": (
        "ortex._generated.retail.bulk",
        "BulkEvents",
        "government_trades",
    ),
    "institutional_holders_retrieve": (
        "ortex._generated.retail.stock",
        "StockInstitutional",
        "holders",
    ),
    "market_altdata_ai_compute_capacity_retrieve": (
        "ortex._generated.retail.market",
        "MarketAltdata",
        "ai_compute_capacity",
    ),
    "market_altdata_air_traffic_retrieve": (
        "ortex._generated.retail.market",
        "MarketAltdata",
        "air_traffic",
    ),
    "market_altdata_alcohol_sales_retrieve": (
        "ortex._generated.retail.market",
        "MarketAltdata",
        "alcohol_sales",
    ),
    "market_altdata_capital_expenditure_retrieve": (
        "ortex._generated.retail.market",
        "MarketAltdata",
        "capital_expenditure",
    ),
    "market_altdata_computing_cost_retrieve": (
        "ortex._generated.retail.market",
        "MarketAltdata",
        "computing_cost",
    ),
    "market_altdata_construction_spending_retrieve": (
        "ortex._generated.retail.market",
        "MarketAltdata",
        "construction_spending",
    ),
    "market_altdata_degree_days_retrieve": (
        "ortex._generated.retail.market",
        "MarketAltdata",
        "degree_days",
    ),
    "market_altdata_drug_prices_retrieve": (
        "ortex._generated.retail.market",
        "MarketAltdata",
        "drug_prices",
    ),
    "market_altdata_economic_output_retrieve": (
        "ortex._generated.retail.market",
        "MarketAltdata",
        "economic_output",
    ),
    "market_altdata_electricity_sales_retrieve": (
        "ortex._generated.retail.market",
        "MarketAltdata",
        "electricity_sales",
    ),
    "market_altdata_freight_capacity_retrieve": (
        "ortex._generated.retail.market",
        "MarketAltdata",
        "freight_capacity",
    ),
    "market_altdata_futures_positioning_retrieve": (
        "ortex._generated.retail.market",
        "MarketAltdata",
        "futures_positioning",
    ),
    "market_altdata_gaming_revenue_retrieve": (
        "ortex._generated.retail.market",
        "MarketAltdata",
        "gaming_revenue",
    ),
    "market_altdata_healthcare_enrollment_retrieve": (
        "ortex._generated.retail.market",
        "MarketAltdata",
        "healthcare_enrollment",
    ),
    "market_altdata_inflation_retrieve": (
        "ortex._generated.retail.market",
        "MarketAltdata",
        "inflation",
    ),
    "market_altdata_labor_market_retrieve": (
        "ortex._generated.retail.market",
        "MarketAltdata",
        "labor_market",
    ),
    "market_altdata_layoff_notices_retrieve": (
        "ortex._generated.retail.market",
        "MarketAltdata",
        "layoff_notices",
    ),
    "market_altdata_livestock_disease_retrieve": (
        "ortex._generated.retail.market",
        "MarketAltdata",
        "livestock_disease",
    ),
    "market_altdata_llm_token_prices_retrieve": (
        "ortex._generated.retail.market",
        "MarketAltdata",
        "llm_token_prices",
    ),
    "market_altdata_llm_token_volume_retrieve": (
        "ortex._generated.retail.market",
        "MarketAltdata",
        "llm_token_volume",
    ),
    "market_altdata_policy_rates_retrieve": (
        "ortex._generated.retail.market",
        "MarketAltdata",
        "policy_rates",
    ),
    "market_altdata_positioning_gauge_retrieve": (
        "ortex._generated.retail.market",
        "MarketAltdata",
        "positioning_gauge",
    ),
    "market_altdata_private_offerings_retrieve": (
        "ortex._generated.retail.market",
        "MarketAltdata",
        "private_offerings",
    ),
    "market_altdata_retail_power_prices_retrieve": (
        "ortex._generated.retail.market",
        "MarketAltdata",
        "retail_power_prices",
    ),
    "market_altdata_shipping_traffic_retrieve": (
        "ortex._generated.retail.market",
        "MarketAltdata",
        "shipping_traffic",
    ),
    "market_altdata_solar_interconnections_retrieve": (
        "ortex._generated.retail.market",
        "MarketAltdata",
        "solar_interconnections",
    ),
    "market_altdata_trade_flows_retrieve": (
        "ortex._generated.retail.market",
        "MarketAltdata",
        "trade_flows",
    ),
    "market_altdata_treasury_cash_retrieve": (
        "ortex._generated.retail.market",
        "MarketAltdata",
        "treasury_cash",
    ),
    "market_altdata_vehicle_registrations_retrieve": (
        "ortex._generated.retail.market",
        "MarketAltdata",
        "vehicle_registrations",
    ),
    "market_altdata_visitor_arrivals_retrieve": (
        "ortex._generated.retail.market",
        "MarketAltdata",
        "visitor_arrivals",
    ),
    "market_macro_events_retrieve": (
        "ortex._generated.retail.market",
        "MarketEvents",
        "macro_events",
    ),
    "reference_altdata_catalog_retrieve": (
        "ortex._generated.retail.reference",
        "ReferenceAltdata",
        "catalog",
    ),
    "reference_dividends_index_points_retrieve": (
        "ortex._generated.retail.reference",
        "ReferenceDividends",
        "index_points",
    ),
    "reference_dividends_scorecard_retrieve": (
        "ortex._generated.retail.reference",
        "ReferenceDividends",
        "scorecard",
    ),
    "reference_exchanges_list_retrieve": (
        "ortex._generated.retail.reference",
        "ReferenceExchanges",
        "list",
    ),
    "reference_indices_list_retrieve": (
        "ortex._generated.retail.reference",
        "ReferenceIndices",
        "list",
    ),
    "reference_insiders_coverage_retrieve": (
        "ortex._generated.retail.reference",
        "ReferenceInsiders",
        "coverage",
    ),
    "reference_themes_catalog_retrieve": (
        "ortex._generated.retail.reference",
        "ReferenceThemes",
        "catalog",
    ),
    "stock_activist_filings_retrieve": (
        "ortex._generated.retail.stock",
        "StockActivist",
        "filings",
    ),
    "stock_altdata_ai_compute_capacity_retrieve": (
        "ortex._generated.retail.stock",
        "StockAltdata",
        "ai_compute_capacity",
    ),
    "stock_altdata_air_traffic_retrieve": (
        "ortex._generated.retail.stock",
        "StockAltdata",
        "air_traffic",
    ),
    "stock_altdata_alcohol_sales_retrieve": (
        "ortex._generated.retail.stock",
        "StockAltdata",
        "alcohol_sales",
    ),
    "stock_altdata_autonomous_vehicles_retrieve": (
        "ortex._generated.retail.stock",
        "StockAltdata",
        "autonomous_vehicles",
    ),
    "stock_altdata_bank_fundamentals_retrieve": (
        "ortex._generated.retail.stock",
        "StockAltdata",
        "bank_fundamentals",
    ),
    "stock_altdata_capital_expenditure_retrieve": (
        "ortex._generated.retail.stock",
        "StockAltdata",
        "capital_expenditure",
    ),
    "stock_altdata_captive_finance_retrieve": (
        "ortex._generated.retail.stock",
        "StockAltdata",
        "captive_finance",
    ),
    "stock_altdata_clinical_trials_retrieve": (
        "ortex._generated.retail.stock",
        "StockAltdata",
        "clinical_trials",
    ),
    "stock_altdata_consumer_complaints_retrieve": (
        "ortex._generated.retail.stock",
        "StockAltdata",
        "consumer_complaints",
    ),
    "stock_altdata_consumer_credit_retrieve": (
        "ortex._generated.retail.stock",
        "StockAltdata",
        "consumer_credit",
    ),
    "stock_altdata_defense_awards_retrieve": (
        "ortex._generated.retail.stock",
        "StockAltdata",
        "defense_awards",
    ),
    "stock_altdata_dilution_filings_retrieve": (
        "ortex._generated.retail.stock",
        "StockAltdata",
        "dilution_filings",
    ),
    "stock_altdata_drug_prices_retrieve": (
        "ortex._generated.retail.stock",
        "StockAltdata",
        "drug_prices",
    ),
    "stock_altdata_electricity_retail_share_retrieve": (
        "ortex._generated.retail.stock",
        "StockAltdata",
        "electricity_retail_share",
    ),
    "stock_altdata_electricity_sales_retrieve": (
        "ortex._generated.retail.stock",
        "StockAltdata",
        "electricity_sales",
    ),
    "stock_altdata_fda_regulatory_events_retrieve": (
        "ortex._generated.retail.stock",
        "StockAltdata",
        "fda_regulatory_events",
    ),
    "stock_altdata_federal_awards_retrieve": (
        "ortex._generated.retail.stock",
        "StockAltdata",
        "federal_awards",
    ),
    "stock_altdata_filing_red_flags_retrieve": (
        "ortex._generated.retail.stock",
        "StockAltdata",
        "filing_red_flags",
    ),
    "stock_altdata_futures_broker_financials_retrieve": (
        "ortex._generated.retail.stock",
        "StockAltdata",
        "futures_broker_financials",
    ),
    "stock_altdata_game_licenses_retrieve": (
        "ortex._generated.retail.stock",
        "StockAltdata",
        "game_licenses",
    ),
    "stock_altdata_gaming_revenue_retrieve": (
        "ortex._generated.retail.stock",
        "StockAltdata",
        "gaming_revenue",
    ),
    "stock_altdata_holder_distribution_retrieve": (
        "ortex._generated.retail.stock",
        "StockAltdata",
        "holder_distribution",
    ),
    "stock_altdata_insider_clusters_retrieve": (
        "ortex._generated.retail.stock",
        "StockAltdata",
        "insider_clusters",
    ),
    "stock_altdata_insurance_premiums_retrieve": (
        "ortex._generated.retail.stock",
        "StockAltdata",
        "insurance_premiums",
    ),
    "stock_altdata_layoff_notices_retrieve": (
        "ortex._generated.retail.stock",
        "StockAltdata",
        "layoff_notices",
    ),
    "stock_altdata_listing_risk_retrieve": (
        "ortex._generated.retail.stock",
        "StockAltdata",
        "listing_risk",
    ),
    "stock_altdata_llm_token_prices_retrieve": (
        "ortex._generated.retail.stock",
        "StockAltdata",
        "llm_token_prices",
    ),
    "stock_altdata_llm_token_volume_retrieve": (
        "ortex._generated.retail.stock",
        "StockAltdata",
        "llm_token_volume",
    ),
    "stock_altdata_medical_devices_retrieve": (
        "ortex._generated.retail.stock",
        "StockAltdata",
        "medical_devices",
    ),
    "stock_altdata_mine_production_retrieve": (
        "ortex._generated.retail.stock",
        "StockAltdata",
        "mine_production",
    ),
    "stock_altdata_monthly_revenue_retrieve": (
        "ortex._generated.retail.stock",
        "StockAltdata",
        "monthly_revenue",
    ),
    "stock_altdata_mortgage_originations_retrieve": (
        "ortex._generated.retail.stock",
        "StockAltdata",
        "mortgage_originations",
    ),
    "stock_altdata_nuclear_output_retrieve": (
        "ortex._generated.retail.stock",
        "StockAltdata",
        "nuclear_output",
    ),
    "stock_altdata_observations_retrieve": (
        "ortex._generated.retail.stock",
        "StockAltdata",
        "observations",
    ),
    "stock_altdata_oil_gas_production_retrieve": (
        "ortex._generated.retail.stock",
        "StockAltdata",
        "oil_gas_production",
    ),
    "stock_altdata_operating_previews_retrieve": (
        "ortex._generated.retail.stock",
        "StockAltdata",
        "operating_previews",
    ),
    "stock_altdata_power_generation_retrieve": (
        "ortex._generated.retail.stock",
        "StockAltdata",
        "power_generation",
    ),
    "stock_altdata_prescription_volumes_retrieve": (
        "ortex._generated.retail.stock",
        "StockAltdata",
        "prescription_volumes",
    ),
    "stock_altdata_private_offerings_retrieve": (
        "ortex._generated.retail.stock",
        "StockAltdata",
        "private_offerings",
    ),
    "stock_altdata_retail_positioning_retrieve": (
        "ortex._generated.retail.stock",
        "StockAltdata",
        "retail_positioning",
    ),
    "stock_altdata_retail_power_prices_retrieve": (
        "ortex._generated.retail.stock",
        "StockAltdata",
        "retail_power_prices",
    ),
    "stock_altdata_rideshare_trips_retrieve": (
        "ortex._generated.retail.stock",
        "StockAltdata",
        "rideshare_trips",
    ),
    "stock_altdata_securities_broker_financials_retrieve": (
        "ortex._generated.retail.stock",
        "StockAltdata",
        "securities_broker_financials",
    ),
    "stock_altdata_share_buybacks_retrieve": (
        "ortex._generated.retail.stock",
        "StockAltdata",
        "share_buybacks",
    ),
    "stock_altdata_signals_retrieve": (
        "ortex._generated.retail.stock",
        "StockAltdata",
        "signals",
    ),
    "stock_altdata_solar_interconnections_retrieve": (
        "ortex._generated.retail.stock",
        "StockAltdata",
        "solar_interconnections",
    ),
    "stock_altdata_space_launches_retrieve": (
        "ortex._generated.retail.stock",
        "StockAltdata",
        "space_launches",
    ),
    "stock_altdata_telecom_subscribers_retrieve": (
        "ortex._generated.retail.stock",
        "StockAltdata",
        "telecom_subscribers",
    ),
    "stock_altdata_transit_ridership_retrieve": (
        "ortex._generated.retail.stock",
        "StockAltdata",
        "transit_ridership",
    ),
    "stock_altdata_vehicle_registrations_retrieve": (
        "ortex._generated.retail.stock",
        "StockAltdata",
        "vehicle_registrations",
    ),
    "stock_altdata_vehicle_safety_retrieve": (
        "ortex._generated.retail.stock",
        "StockAltdata",
        "vehicle_safety",
    ),
    "stock_availability_retrieve": (
        "ortex._generated.retail.stock",
        "StockShort",
        "availability",
    ),
    "stock_buybacks_executions_retrieve": (
        "ortex._generated.retail.stock",
        "StockBuybacks",
        "executions",
    ),
    "stock_corporate_actions_events_retrieve": (
        "ortex._generated.retail.stock",
        "StockCorporateActions",
        "events",
    ),
    "stock_ctb_retrieve": (
        "ortex._generated.retail.stock",
        "StockShort",
        "ctb",
    ),
    "stock_dividends_forecast_history_retrieve": (
        "ortex._generated.retail.stock",
        "StockDividends",
        "forecast_history",
    ),
    "stock_dividends_forecast_retrieve": (
        "ortex._generated.retail.stock",
        "StockDividends",
        "forecast",
    ),
    "stock_dividends_history_retrieve": (
        "ortex._generated.retail.stock",
        "StockDividends",
        "history",
    ),
    "stock_earnings_retrieve": (
        "ortex._generated.retail.stock",
        "StockEvents",
        "earnings",
    ),
    "stock_esma_positions_retrieve": (
        "ortex._generated.retail.stock",
        "StockShort",
        "esma_positions",
    ),
    "stock_estimates_analyst_actions_retrieve": (
        "ortex._generated.retail.stock",
        "StockEstimates",
        "analyst_actions",
    ),
    "stock_estimates_analyst_consensus_retrieve": (
        "ortex._generated.retail.stock",
        "StockEstimates",
        "analyst_consensus",
    ),
    "stock_estimates_consensus_retrieve": (
        "ortex._generated.retail.stock",
        "StockEstimates",
        "consensus",
    ),
    "stock_estimates_reported_results_retrieve": (
        "ortex._generated.retail.stock",
        "StockEstimates",
        "reported_results",
    ),
    "stock_fundamentals_balance_retrieve": (
        "ortex._generated.retail.stock",
        "StockFundamentals",
        "balance",
    ),
    "stock_fundamentals_cash_retrieve": (
        "ortex._generated.retail.stock",
        "StockFundamentals",
        "cash",
    ),
    "stock_fundamentals_income_retrieve": (
        "ortex._generated.retail.stock",
        "StockFundamentals",
        "income",
    ),
    "stock_fundamentals_ratios_retrieve": (
        "ortex._generated.retail.stock",
        "StockFundamentals",
        "ratios",
    ),
    "stock_fundamentals_summary_retrieve": (
        "ortex._generated.retail.stock",
        "StockFundamentals",
        "summary",
    ),
    "stock_fundamentals_valuation_retrieve": (
        "ortex._generated.retail.stock",
        "StockFundamentals",
        "valuation",
    ),
    "stock_government_trades_retrieve": (
        "ortex._generated.retail.stock",
        "StockEvents",
        "government_trades",
    ),
    "stock_insiders_form144_retrieve": (
        "ortex._generated.retail.stock",
        "StockInsiders",
        "form144",
    ),
    "stock_insiders_global_transactions_retrieve": (
        "ortex._generated.retail.stock",
        "StockInsiders",
        "global_transactions",
    ),
    "stock_insiders_holdings_retrieve": (
        "ortex._generated.retail.stock",
        "StockInsiders",
        "holdings",
    ),
    "stock_insiders_transactions_retrieve": (
        "ortex._generated.retail.stock",
        "StockInsiders",
        "transactions",
    ),
    "stock_market_intelligence_content_retrieve": (
        "ortex._generated.retail.stock",
        "StockMarketIntelligence",
        "content",
    ),
    "stock_official_short_interest_retrieve": (
        "ortex._generated.retail.stock",
        "StockShort",
        "official_short_interest",
    ),
    "stock_options_chain_retrieve": (
        "ortex._generated.retail.stock",
        "StockOptions",
        "chain",
    ),
    "stock_options_details_retrieve": (
        "ortex._generated.retail.stock",
        "StockOptions",
        "details",
    ),
    "stock_options_expiries_retrieve": (
        "ortex._generated.retail.stock",
        "StockOptions",
        "expiries",
    ),
    "stock_options_flow_retrieve": (
        "ortex._generated.retail.stock",
        "StockOptions",
        "flow",
    ),
    "stock_options_flow_summary_retrieve": (
        "ortex._generated.retail.stock",
        "StockOptions",
        "flow_summary",
    ),
    "stock_options_moneyness_ts_retrieve": (
        "ortex._generated.retail.stock",
        "StockOptions",
        "moneyness_ts",
    ),
    "stock_options_open_interest_ts_retrieve": (
        "ortex._generated.retail.stock",
        "StockOptions",
        "open_interest_ts",
    ),
    "stock_options_pcr_retrieve": (
        "ortex._generated.retail.stock",
        "StockOptions",
        "pcr",
    ),
    "stock_options_pcr_ts_retrieve": (
        "ortex._generated.retail.stock",
        "StockOptions",
        "pcr_ts",
    ),
    "stock_peers_ranked_retrieve": (
        "ortex._generated.retail.stock",
        "StockPeers",
        "ranked",
    ),
    "stock_reference_closing_prices_retrieve": (
        "ortex._generated.retail.stock",
        "StockReference",
        "closing_prices",
    ),
    "stock_reference_free_float_retrieve": (
        "ortex._generated.retail.stock",
        "StockReference",
        "free_float",
    ),
    "stock_reference_isin_history_retrieve": (
        "ortex._generated.retail.stock",
        "StockReference",
        "isin_history",
    ),
    "stock_reference_listings_retrieve": (
        "ortex._generated.retail.stock",
        "StockReference",
        "listings",
    ),
    "stock_reference_market_cap_retrieve": (
        "ortex._generated.retail.stock",
        "StockReference",
        "market_cap",
    ),
    "stock_reference_ticker_history_retrieve": (
        "ortex._generated.retail.stock",
        "StockReference",
        "ticker_history",
    ),
    "stock_scores_stock_scores_retrieve": (
        "ortex._generated.retail.stock",
        "StockScores",
        "stock_scores",
    ),
    "stock_short_dtc_retrieve": (
        "ortex._generated.retail.stock",
        "StockShort",
        "dtc",
    ),
    "stock_short_ftd_retrieve": (
        "ortex._generated.retail.stock",
        "StockShort",
        "ftd",
    ),
    "stock_short_interest_retrieve": (
        "ortex._generated.retail.stock",
        "StockShort",
        "short_interest",
    ),
    "stock_short_score_retrieve": (
        "ortex._generated.retail.stock",
        "StockShort",
        "short_score",
    ),
    "stock_short_short_interest_intraday_retrieve": (
        "ortex._generated.retail.stock",
        "StockShort",
        "short_interest_intraday",
    ),
    "stock_short_short_interest_live_retrieve": (
        "ortex._generated.retail.stock",
        "StockShort",
        "short_interest_live",
    ),
    "stock_short_threshold_list_retrieve": (
        "ortex._generated.retail.stock",
        "StockShort",
        "threshold_list",
    ),
    "stock_themes_company_retrieve": (
        "ortex._generated.retail.stock",
        "StockThemes",
        "company",
    ),
    "stock_volatility_historic_retrieve": (
        "ortex._generated.retail.stock",
        "StockVolatility",
        "historic",
    ),
    "stock_volatility_implied_retrieve": (
        "ortex._generated.retail.stock",
        "StockVolatility",
        "implied",
    ),
    "stock_volume_average_retrieve": (
        "ortex._generated.retail.stock",
        "StockVolume",
        "average",
    ),
    "universes_constituents_add": (
        "ortex._generated.retail.universes",
        "UniverseConstituents",
        "add",
    ),
    "universes_constituents_list": (
        "ortex._generated.retail.universes",
        "UniverseConstituents",
        "list",
    ),
    "universes_constituents_remove": (
        "ortex._generated.retail.universes",
        "UniverseConstituents",
        "remove",
    ),
    "universes_create": (
        "ortex._generated.retail.universes",
        "Universes",
        "create",
    ),
    "universes_delete": (
        "ortex._generated.retail.universes",
        "Universe",
        "delete",
    ),
    "universes_list": (
        "ortex._generated.retail.universes",
        "Universes",
        "list",
    ),
    "universes_rename": (
        "ortex._generated.retail.universes",
        "Universe",
        "rename",
    ),
    "universes_retrieve": (
        "ortex._generated.retail.universes",
        "Universe",
        "retrieve",
    ),
}
