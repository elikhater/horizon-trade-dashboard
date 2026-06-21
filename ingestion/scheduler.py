import time
import sys
import psycopg
from datetime import datetime
from analyzer import calculate_anomaly_and_story
from models import init_anomaly_table, DB_PARAMS

CHECK_INTERVAL_SECONDS = 3600

# Simulated incoming raw trade streams from UN Comtrade and WITS networks
def get_raw_global_ingestion_stream():
    return [
        {"country": "Australia", "iso3": "AUS", "hs": "85", "desc": "Electrical Machinery & Electronics Equipment", "imp": 300000000.0, "exp": 25000000.0, "hist_imp": 100000000.0, "hist_exp": 161800000.0},
        {"country": "Germany", "iso3": "DEU", "hs": "87", "desc": "Motor Vehicles & Parts", "imp": 858000000.0, "exp": 920000000.0, "hist_imp": 350000000.0, "hist_exp": 818000000.0},
        {"country": "Japan", "iso3": "JPN", "hs": "84", "desc": "Nuclear Reactors, Boilers, Machinery", "imp": 120000000.0, "exp": 96000000.0, "hist_imp": 207000000.0, "hist_exp": 308700000.0},
        {"country": "Brazil", "iso3": "BRA", "hs": "12", "desc": "Oil Seeds, Oleagic Fruits, Grain", "imp": 4500000.0, "exp": 620000000.0, "hist_imp": 4200000.0, "hist_exp": 180000000.0}
    ]

def execute_pipeline():
    print(f"\n--- 🕒 Processing Pipeline Cycle Executed: {datetime.now()} ---")
    try:
        raw_data = get_raw_global_ingestion_stream()
        
        with psycopg.connect(DB_PARAMS) as conn:
            with conn.cursor() as cur:
                for entry in raw_data:
                    # Stage 1 & 2: Ingest and Analyze through our short story engine
                    result = calculate_anomaly_and_story(
                        entry["country"], entry["iso3"], entry["hs"], entry["desc"],
                        entry["imp"], entry["exp"], entry["hist_imp"], entry["hist_exp"]
                    )
                    
                    if result["category"] == "Normal":
                        continue  # Keep the database focused purely on commercial opportunities
                        
                    # Stage 3: Write the analyzed insights directly into PostgreSQL storage
                    cur.execute("""
                        INSERT INTO live_market_anomalies 
                        (id, country_name, country_iso3, commodity_code, commodity_description, import_change_percent, export_change_percent, net_impact_usd, crisis_hook, category, timestamp)
                        VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, NOW())
                        ON CONFLICT (id) DO UPDATE SET
                            import_change_percent = EXCLUDED.import_change_percent,
                            export_change_percent = EXCLUDED.export_change_percent,
                            net_impact_usd = EXCLUDED.net_impact_usd,
                            crisis_hook = EXCLUDED.crisis_hook,
                            category = EXCLUDED.category,
                            timestamp = NOW();
                    """, (
                        result["id"], result["country_name"], result["country_iso3"], result["commodity_code"],
                        result["commodity_description"], result["import_change_percent"], result["export_change_percent"],
                        result["net_impact_usd"], result["crisis_hook"], result["category"]
                    ))
                conn.commit()
        print("✅ Global anomalies and narrative hooks saved to PostgreSQL.")
    except Exception as e:
        print(f"❌ Pipeline run-time structural failure: {e}", file=sys.stderr)

def main():
    init_anomaly_table()
    print("🚀 Project Horizon Production Ingestion Scheduler Active.")
    execute_pipeline()
    
    try:
        while True:
            time.sleep(CHECK_INTERVAL_SECONDS)
            execute_pipeline()
    except KeyboardInterrupt:
        print("\n🛑 Pipeline engine gracefully paused.")

if __name__ == "__main__":
    main()