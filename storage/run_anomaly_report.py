import psycopg

# Connection details to your local, password-free PostgreSQL database
DB_CONN = "dbname=project_horizon user=postgres host=127.0.0.1 port=5432"

def check_market_anomalies():
    try:
        with psycopg.connect(DB_CONN) as conn:
            with conn.cursor() as cur:
                print("Scanning global trade layers for anomalies (>50% YoY shift)... \n")
                
                # Query our compiled anomaly detection view
                cur.execute("""
                    SELECT current_year, country_name, commodity_code, yoy_growth_percentage, absolute_growth_usd 
                    FROM global_trade_anomalies 
                    WHERE yoy_growth_percentage > 50;
                """)
                
                records = cur.fetchall()
                if not records:
                    print("System Stable. No significant trade spikes detected in current dataset.")
                    return
                
                for row in records:
                    year, country, commodity, percentage, growth = row
                    print("🚨 TREND ANOMALY DETECTED! 🚨")
                    print(f" -> Analysis Year: {year}")
                    print(f" -> Region/Country: {country}")
                    print(f" -> Commodity HS Code: {commodity}")
                    print(f" -> Year-over-Year Growth: +{percentage}%")
                    print(f" -> Volume Surge: +${growth:,.2f} USD\n")
                    print(f"💡 Instagram Reel Blueprint:")
                    print(f"   Hook: 'Something wild is happening in {country}.'")
                    print(f"   Story: They suddenly increased their orders of category {commodity} components by {percentage}% in a single year!'")
                    print("-" * 65)
                    
    except Exception as e:
        print(f"Report execution failed: {e}")

if __name__ == "__main__":
    check_market_anomalies()