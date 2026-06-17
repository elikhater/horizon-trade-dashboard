import sys
import os
import time

# Add the root directory to the python path so it can find the ingestion module imports
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from ingestion.un_comtrade_fetcher import fetch_and_stream_comtrade
from ingestion.wits_fetcher import fetch_and_stream_wits

def run_global_intelligence_refresh():
    print("=================================================================")
    print("🔄 PROJECT HORIZON: AUTOMATED BULK DATA ORCHESTRATOR 🔄")
    print("=================================================================\n")
    
    # Target high-value manufacturing and trading hubs for social content potential
    # Format: (UN_M49_Numeric_String, ISO_Alpha3_String, Common_Name)
    target_countries = [
        ("36", "AUS", "Australia"),
        ("840", "USA", "United States"),
        ("826", "GBR", "United Kingdom"),
        ("276", "DEU", "Germany"),
        ("392", "JPN", "Japan")
    ]
    
    # We pull a multi-year range so our database Window Functions have baselines to calculate growth!
    periods_comtrade = "2023,2024"
    periods_wits = "2023:2024"
    
    for m49, iso3, name in target_countries:
        print(f"🌍 Starting Ingestion Profile: [ {name.upper()} ]")
        print("-" * 50)
        
        # 1. Fire UN Comtrade Stream Loader
        print(f"📡 Triggering UN Comtrade Data Engine for {name}...")
        fetch_and_stream_comtrade(reporter_code=m49, periods=periods_comtrade)
        
        # API Cooling Buffer to stay within public rate limits safely
        print("⏳ Cooling connection pool (5 seconds)...")
        time.sleep(5)
        
        print(f"🎉 Completed Ingestion Loop for {name}!\n")
        
    print("=================================================================")
    print("✅ GLOBAL TRADE DATABASE REFRESH COMPLETE! ALL DATASETS LIVE.")
    print("=================================================================")

if __name__ == "__main__":
    run_global_intelligence_refresh()