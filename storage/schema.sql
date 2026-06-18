-- Enable UUID extension for secure, non-sequential IDs
CREATE EXTENSION IF NOT EXISTS "uuid-ossp";

-- 1. Classifications Table (HS Codes, SITC Codes)
CREATE TABLE IF NOT EXISTS commodity_classifications (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    code VARCHAR(10) NOT NULL UNIQUE,
    description TEXT NOT NULL,
    classification_type VARCHAR(10) NOT NULL -- 'HS', 'SITC'
);

-- 2. Core Trade Flows Table
CREATE TABLE IF NOT EXISTS trade_flows (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    reporter_country_code VARCHAR(3) NOT NULL, -- Stored as raw string (handles both numeric '36' and alpha 'AUS')
    partner_country_code VARCHAR(3) NOT NULL,  
    commodity_code VARCHAR(10) REFERENCES commodity_classifications(code),
    flow_type VARCHAR(10) NOT NULL,            -- 'Import', 'Export', 'Re-export'
    trade_value_usd NUMERIC(18, 2) NOT NULL,
    net_weight_kg NUMERIC(18, 2),
    trade_year INT NOT NULL,
    source_api VARCHAR(20) NOT NULL,          -- 'UN_COMTRADE' or 'WITS'
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

-- Indexing guarded with IF NOT EXISTS to prevent relation collision errors
CREATE INDEX IF NOT EXISTS idx_trade_flows_year ON trade_flows(trade_year);
CREATE INDEX IF NOT EXISTS idx_trade_flows_reporter ON trade_flows(reporter_country_code);
CREATE INDEX IF NOT EXISTS idx_trade_flows_commodity ON trade_flows(commodity_code);

-- 3. Master lookup table for harmonizing different source definitions
CREATE TABLE IF NOT EXISTS master_countries (
    id SERIAL PRIMARY KEY,
    country_name VARCHAR(100) NOT NULL,
    iso_alpha3 CHAR(3) UNIQUE NOT NULL,
    m49_numeric INT UNIQUE NOT NULL
);

CREATE INDEX IF NOT EXISTS idx_countries_alpha3 ON master_countries(iso_alpha3);
CREATE INDEX IF NOT EXISTS idx_countries_m49 ON master_countries(m49_numeric);

-- 4. Harmonized Trade Analysis View 
-- Dynamically matches UN Comtrade data and WITS data safely using text comparisons
CREATE OR REPLACE VIEW unified_trade_data AS
SELECT 
    mc.country_name,
    mc.iso_alpha3,
    mc.m49_numeric,
    tf.source_api,
    tf.trade_year AS year,
    tf.trade_value_usd,
    tf.commodity_code,
    tf.flow_type
FROM trade_flows tf
JOIN master_countries mc ON (
    (tf.source_api = 'UN_COMTRADE' AND tf.reporter_country_code = mc.m49_numeric::text)
    OR 
    (tf.source_api = 'WITS' AND tf.reporter_country_code = mc.iso_alpha3)
);

--
--
-- START ANOMALY DETECTION ENGINE 2025 06 17
--
--
-- 5. Trend Discovery & Anomaly Detection View
-- Calculates Year-over-Year (YoY) value metrics and isolates multi-tier market anomalies
CREATE OR REPLACE VIEW global_trade_anomalies AS
WITH annual_commodity_totals AS (
    -- Aggregate trade values by country, source, commodity, flow, and year
    SELECT 
        country_name,
        iso_alpha3,
        source_api,
        commodity_code,
        flow_type,
        year,
        SUM(trade_value_usd) AS current_year_value
    FROM unified_trade_data
    GROUP BY country_name, iso_alpha3, source_api, commodity_code, flow_type, year
),
yoy_calculations AS (
    -- Use SQL Window functions to pair the current year's data with the prior year's data
    SELECT 
        country_name,
        iso_alpha3,
        source_api,
        commodity_code,
        flow_type,
        year AS current_year,
        current_year_value,
        LAG(current_year_value) OVER(
            PARTITION BY country_name, iso_alpha3, source_api, commodity_code, flow_type 
            ORDER BY year
        ) AS prior_year_value
    FROM annual_commodity_totals
)
SELECT 
    current_year,
    country_name,
    iso_alpha3,
    source_api,
    commodity_code,
    flow_type,
    prior_year_value,
    current_year_value,
    (current_year_value - prior_year_value) AS absolute_growth_usd,
    ROUND(
        CASE 
            WHEN prior_year_value IS NULL OR prior_year_value = 0 THEN 0
            ELSE ((current_year_value - prior_year_value) / prior_year_value) * 100
        END, 2
    ) AS yoy_growth_percentage,
    -- CENTRALIZED ANOMALY CATEGORIZATION MATRIX (Weaved in cleanly)
    CASE
        WHEN (current_year_value - prior_year_value) > 0 AND (((current_year_value - prior_year_value) / prior_year_value) * 100) > 50 THEN 'SUPPLY_SURGE'
        WHEN (current_year_value - prior_year_value) < 0 AND (((current_year_value - prior_year_value) / prior_year_value) * -100) > 30 THEN 'IMPORT_PLUMMET'
        WHEN commodity_code = 'TOTAL' THEN 'MACRO_BALANCE_ANCHOR'
        ELSE 'STANDARD_TRACKING'
    END as anomaly_category
FROM yoy_calculations
-- Exclude data points where a previous year baseline doesn't exist to avoid empty percentage calculations
WHERE prior_year_value IS NOT NULL AND prior_year_value > 0;
