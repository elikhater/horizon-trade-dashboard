import psycopg

DB_CONN = "dbname=project_horizon user=postgres host=127.0.0.1 port=5432"

def compile_viral_media_brief():
    try:
        with psycopg.connect(DB_CONN) as conn:
            with conn.cursor() as cur:
                # Query the latest active anomalies
                cur.execute("""
                    SELECT current_year, country_name, commodity_code, prior_year_value, current_year_value, yoy_growth_percentage, absolute_growth_usd 
                    FROM global_trade_anomalies 
                    WHERE yoy_growth_percentage > 50 
                    ORDER BY absolute_growth_usd DESC LIMIT 1;
                """)
                
                anomaly = cur.fetchone()
                if not anomaly:
                    print("No high-growth media candidates available inside current database partitions.")
                    return
                
                year, country, hs_code, prior_val, curr_val, pct, absolute = anomaly
                
                print("=================================================================")
                print("🚀 PROJECT HORIZON: INSTAGRAM REEL / POST CREATIVE BRIEF 🚀")
                print("=================================================================\n")
                print(f"🎬 VIDEO HOOK: 'The world economy is shifting, and nobody noticed this country...'")
                print(f"📈 METRIC OVERVIEW: In {year}, {country} orders of HS-{hs_code} items spiked by +{pct}%\n")
                
                print("📊 VISUALIZATION DATA MATRIX (For Charts/Maps):")
                print(f" -> Prior Year Value:   ${prior_val:,.2f}")
                print(f" -> Current Year Value: ${curr_val:,.2f}")
                print(f" -> Net Value Increase: +${absolute:,.2f}\n")
                
                print("📉 TREND TIMELINE GRAPH:")
                prior_bar = "█" * 10
                curr_bar = "█" * int(10 * (curr_val / prior_val))
                print(f"   Prior Year:   {prior_bar}")
                print(f"   Current Year: {curr_bar} (+{pct}% Surge!)\n")
                
                print("📝 AUTOMATED REEL SCRIPT:")
                print(" [0-5s]: Show an animated map zooming into Australia with text: 'Something weird is happening here.'")
                print(f" [5-15s]: Reveal the line chart showing imports of advanced energy/electrical components shifting from ${prior_val:,.0f} to ${curr_val:,.0f}.")
                print(" [15-30s]: Voiceover: 'This usually means massive factory expansions are underway. Keep an eye on this sector.'")
                print("=================================================================")

    except Exception as e:
        print(f"Content compilation failure: {e}")

if __name__ == "__main__":
    compile_viral_media_brief()