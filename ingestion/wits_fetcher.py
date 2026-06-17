import psycopg
import requests
import time

DB_CONN = "dbname=project_horizon user=postgres host=127.0.0.1 port=5432"

TARGET_ISO_COUNTRIES = ["USA", "DEU", "CHN", "JPN", "AUS"]

def fetch_global_wits():
    print("=================================================================")
    print("🌐 WORLD BANK WITS CLIENT: GLOBAL PRODUCTION SCALE-OUT OVERVIEW")
    print("=================================================================")
    
    for iso_code in TARGET_ISO_COUNTRIES:
        print(f"\n📡 Querying WITS Macro Indicators for Country Code: {iso_code}...")
        wits_url = f"http://api.worldbank.org/v2/en/country/{iso_code}/indicator/TX.VAL.MRCH.CD.WT"
        
        params = {'date': '2023:2024', 'format': 'json', 'per_page': 100}
        
        try:
            response = requests.get(wits_url, params=params, timeout=45)
            if response.status_code != 200:
                print(f"❌ WITS Node rejected request for {iso_code}. Code: {response.status_code}")
                continue
                
            payload = response.json()
            if len(payload) < 2 or not payload[1]:
                print(f"⚠️ No active metrics returned for {iso_code}.")
                continue
                
            wits_records = payload[1]
            batch_records = []
            
            with psycopg.connect(DB_CONN) as conn:
                with conn.cursor() as cur:
                    cur.execute("""
                        INSERT INTO commodity_classifications (code, description, classification_type)
                        VALUES ('TOTAL', 'Total Merchandise Trade - Macro Indicator', 'SITC')
                        ON CONFLICT (code) DO NOTHING;
                    """)
                    
                    for record in wits_records:
                        reporter = record.get('country', {}).get('id', iso_code)
                        partner = 'WLD'
                        cmd_code = 'TOTAL'
                        flow_type = 'Export'
                        raw_value = record.get('value')
                        value = float(raw_value) if raw_value is not None else 0.0
                        year = int(record.get('date'))
                        
                        batch_records.append((reporter, partner, cmd_code, flow_type, value, None, year, 'WITS'))
                        
                    cur.executemany("""
                        INSERT INTO trade_flows (
                            reporter_country_code, partner_country_code, commodity_code,
                            flow_type, trade_value_usd, net_weight_kg, trade_year, source_api
                        ) VALUES (%s, %s, %s, %s, %s, %s, %s, %s);
                    """, batch_records)
                    
                    conn.commit()
                    print(f"🎉 Success! Streamed {len(batch_records)} macro indicator lines for {iso_code}.")
            
            time.sleep(1)
            
        except Exception as e:
            print(f"❌ Ingestion break encountered for WITS code {iso_code}: {e}")

if __name__ == "__main__":
    fetch_global_wits()