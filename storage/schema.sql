-- Enable UUID extension for secure, non-sequential IDs
CREATE EXTENSION IF NOT EXISTS "uuid-ossp";

-- 1. Classifications Table (HS Codes, SITC Codes)
CREATE TABLE commodity_classifications (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    code VARCHAR(10) NOT NULL UNIQUE,
    description TEXT NOT NULL,
    classification_type VARCHAR(10) NOT NULL -- 'HS', 'SITC'
);

-- 2. Core Trade Flows Table
CREATE TABLE trade_flows (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    reporter_country_code VARCHAR(3) NOT NULL, -- ISO 3 Alpha
    partner_country_code VARCHAR(3) NOT NULL,  -- ISO 3 Alpha
    commodity_code VARCHAR(10) REFERENCES commodity_classifications(code),
    flow_type VARCHAR(10) NOT NULL,            -- 'Import', 'Export', 'Re-export'
    trade_value_usd NUMERIC(18, 2) NOT NULL,
    net_weight_kg NUMERIC(18, 2),
    trade_year INT NOT NULL,
    source_api VARCHAR(20) NOT NULL,          -- 'UN_COMTRADE' or 'WITS'
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

-- Indexing for high-performance analytical queries
CREATE INDEX idx_trade_flows_year ON trade_flows(trade_year);
CREATE INDEX idx_trade_flows_reporter ON trade_flows(reporter_country_code);
CREATE INDEX idx_trade_flows_commodity ON trade_flows(commodity_code);