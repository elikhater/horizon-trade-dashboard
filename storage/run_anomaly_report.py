import psycopg

DB_CONN = "dbname=project_horizon user=postgres host=127.0.0.1 port=5432"

def scan_multi_tier_anomalies():
    try:
        with psycopg.connect(DB_CONN) as conn:
            with conn.cursor() as cur:
                print("Scanning global trade layers for Multi-Tier Economic Anomalies... \n")
                
                # Query our upgraded category tracking matrix
                cur.execute("""
                    SELECT current_year, country_name, commodity_code, flow_type, yoy_growth_percentage, absolute_growth_usd, anomaly_category
                    FROM global_trade_anomalies 
                    WHERE anomaly_category IN ('SUPPLY_SURGE', 'IMPORT_PLUMMET')
                    ORDER BY ABS(absolute_growth_usd) DESC;
                """)
                
                records = cur.fetchall()
                if not records:
                    print("System Stable. No multi-tier macro deviations isolated in current dataset partitions.")
                    return
                
                for row in records:
                    year, country, commodity, flow, percentage, delta, category = row
                    
                    if category == 'SUPPLY_SURGE':
                        print(f"🚨 [ALERT: SUPPLY SURGE DETECTED] 🚨")
                        print(f" -> Perimeter: {country} | HS-{commodity} ({flow})")
                        print(f" -> Shift Delta: +{percentage}% YoY | Surge: +${delta:,.2f} USD")
                        print(f"💡 Instagram Reel Blueprint:")
                        print(f"   Hook: 'Something wild is happening in {country}.'")
                        print(f"   Story: They suddenly increased orders of category {commodity} components by {percentage}% in a single year!'")
                        
                    elif category == 'IMPORT_PLUMMET':
                        print(f"📉 [ALERT: IMPORT PLUMMET / CRISIS DETECTION] 📉")
                        print(f" -> Perimeter: {country} | HS-{commodity} ({flow})")
                        print(f" -> Shift Delta: {percentage}% YoY | Retraction: -${abs(delta):,.2f} USD")
                        print(f"💡 Instagram Reel Blueprint:")
                        print(f"   Hook: 'A hidden crisis is unfolding inside {country}...'")
                        print(f"   Story: Industrial demand for component class {commodity} just absolutely collapsed by {percentage}%! This means factory lines are freezing.'")
                        
                    print("-" * 75)
                    
    except Exception as e:
        print(f"Report diagnostic engine execution failed: {e}")

if __name__ == "__main__":
    scan_multi_tier_anomalies()