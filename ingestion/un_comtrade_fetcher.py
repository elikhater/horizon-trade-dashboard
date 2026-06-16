import os
import requests
import psycopg

# Database connection credentials targeting your local trusted Postgres engine
DB_PARAMS = {
    "host": "localhost",
    "dbname": "postgres",
    "user": "postgres",
    "port": 5432
}

def fetch_comtrade_data(reporter_code="36", period="2024", flow_code="M"):
    """
    Fetches aggregate trade data from the UN Comtrade Preview API.
    Default filters: Reporter 36 (Australia), Period 2024, Flow M (Imports)
    """
    print(f"📡 Requesting UN Comtrade data for Reporter {reporter_code}, Period {period}...")
    
    url = "https://comtradeapi.un.org/public/v1/preview/C/A/HS"
    params = {
        "reporterCode": reporter_code,
        "period": period,
        "flowCode": flow_code,
        "cmdCode": "TOTAL" # High-level aggregate data for rapid verification
    }
    
    try:
        response = requests.get(url, params=params, timeout=30)
        response.raise_for_status()
        data = response.json()
        return data.get('data', [])
    except Exception as e:
        print(f"❌ Failed to fetch data from UN Comtrade: {e}")
        return []

def save_to_database(records):
    """Inserts raw trade data records into our native local PostgreSQL storage layer."""
    if not records:
        print("⚠️ No data available to write to database.")
        return

    try:
        # Connect to your local native Postgres engine using Psycopg3
        conn = psycopg.connect(**DB_PARAMS)
        cur = conn.cursor()
        
        # Exact column layout mapping to your schema.sql structure
        sql_copy = """
            COPY trade_flows (
                reporter_country_code, 
                partner_country_code, 
                commodity_code, 
                flow_type, 
                trade_value_usd, 
                trade_year, 
                source_api
            ) FROM STDIN
        """
        
        # High-performance streaming block for bulk records via COPY
        with cur.copy(sql_copy) as copy:
            for r in records:
                # Map standard UN Comtrade values to match your specific schema requirements
                flow_map = {'M': 'Import', 'X': 'Export'}
                raw_flow = r.get('flowCode', 'M')
                mapped_flow = flow_map.get(raw_flow, 'Import')

                copy.write_row((
                    str(r.get('reporterCode'))[:3],   # reporter_country_code
                    str(r.get('partnerCode', '0'))[:3], # partner_country_code
                    r.get('cmdCode', 'TOTAL'),         # commodity_code
                    mapped_flow,                       # flow_type
                    float(r.get('primaryValue', 0.0)),  # trade_value_usd
                    int(r.get('period', 0)),           # trade_year
                    'UN_COMTRADE'                      # source_api
                ))
        
        conn.commit()
        print(f"✅ Successfully ingested {len(records)} live trade rows natively into your PostgreSQL tables!")
        
        cur.close()
        conn.close()
    except Exception as e:
        print(f"❌ Database insertion failed: {e}")

if __name__ == "__main__":
    # Fire the workflow execution cycle
    trade_data = fetch_comtrade_data()
    save_to_database(trade_data)