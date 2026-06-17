import psycopg
import requests
import time

# Core relational database connection path
DB_CONN = "dbname=project_horizon user=postgres host=127.0.0.1 port=5432"

# World Bank WITS Data API Endpoint (Example targets: Australia 'AUS', Total Commodities)
WITS_API_URL = "http://api.worldbank.org/v2/en/country/AUS/indicator/TX.VAL.MRCH.CD.WT"

def fetch_and_stream_wits(periods="2023:2024"):
    """
    Queries the World Bank WITS API cluster for macroeconomic trade metrics
    and batch-streams them straight into Project Horizon's local storage engine.
    """
    params = {
        'date': periods,
        'format': 'json',
        'per_page': 100
    }
    
    print(f"Connecting to World Bank WITS API Gateway...")
    print(f" -> Target Scope: Country 'AUS' (Australia), Time Range: {periods}")
    
    try:
        # Request data payload from the World Bank API nodes
        response = requests.get(WITS_API_URL, params=params, timeout=45)
        
        if response.status_code != 200:
            print(f"WITS Server rejected request. Status Code: {response.status_code}")
            return
            
        payload = response.json()
        
        # World Bank API returns a wrapper list: [metadata_dict, data_list]
        if len(payload) < 2 or not payload[1]:
            print("No valid trade indicator rows found for this search scope.")
            return
            
        wits_records = payload[1]
        print(f"Successfully retrieved {len(wits_records)} macroeconomic data points! Initializing stream...")
        
        with psycopg.connect(DB_CONN) as conn:
            with conn.cursor() as cur:
                
                # Pre-register our general code to satisfy any foreign keys safely
                cur.execute("""
                    INSERT INTO commodity_classifications (code, description, classification_type)
                    VALUES ('TOTAL', 'Total Merchandise Trade - Macro Indicator', 'SITC')
                    ON CONFLICT (code) DO NOTHING;
                """)
                
                batch_records = []
                for record in wits_records:
                    # Parse the flat World Bank schema fields
                    reporter = record.get('country', {}).get('id', 'AUS') # Returns alphabetical string 'AUS'
                    partner = 'WLD' # Standardized 3-alpha identifier for global aggregate trade metrics
                    cmd_code = 'TOTAL'
                    flow_type = 'Export' # Target indicator is Total Merchandise Exports
                    
                    raw_value = record.get('value')
                    value = float(raw_value) if raw_value is not None else 0.0
                    year = int(record.get('date'))
                    
                    batch_records.append((reporter, partner, cmd_code, flow_type, value, None, year, 'WITS'))
                
                # Bulk high-speed stream insertion
                cur.executemany("""
                    INSERT INTO trade_flows (
                        reporter_country_code, partner_country_code, commodity_code,
                        flow_type, trade_value_usd, net_weight_kg, trade_year, source_api
                    ) VALUES (%s, %s, %s, %s, %s, %s, %s, %s);
                """, batch_records)
                
                conn.commit()
                print(f"🎉 Ingestion Success! Streamed {len(batch_records)} macro-rows from WITS into trade_flows.")
                
    except Exception as e:
        print(f"WITS Data ingestion loop crashed: {e}")

if __name__ == "__main__":
    fetch_and_stream_wits()