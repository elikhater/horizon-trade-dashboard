import psycopg

DB_CONN = "dbname=project_horizon user=postgres host=127.0.0.1 port=5432"

def generate_viral_social_package():
    try:
        with psycopg.connect(DB_CONN) as conn:
            with conn.cursor() as cur:
                print("Analyzing active database anomalies for high-CTR content package generation...")
                
                # Isolate the highest absolute growth spike currently sitting inside the database anomalies view
                cur.execute("""
                    SELECT current_year, country_name, commodity_code, yoy_growth_percentage, absolute_growth_usd
                    FROM global_trade_anomalies
                    WHERE yoy_growth_percentage > 15
                    ORDER BY absolute_growth_usd DESC LIMIT 1;
                """)
                
                anomaly = cur.fetchone()
                if not anomaly:
                    print("⚠️ System Notification: No trade anomalies met the high-growth viral content threshold.")
                    return
                    
                year, country, hs_code, growth, absolute_delta = anomaly
                
                print("\n" + "="*70)
                print(f"🎬 AUTOMATED INSTAGRAM CONTENT KIT: {country.upper()} HOOK")
                print("="*70)
                
                print("\n📌 OPTIMIZED POST HOOK OPTIONS (Text Overlay on Reel Start):")
                print(f" 1. 'The quiet economic shift in {country} that nobody is talking about... 🤫'")
                print(f" 2. 'Why did {country} just increase orders for code {hs_code} parts by +{growth}%?'")
                print(f" 3. 'Follow the smart money. This global trading data tells a wild story... 📊'")
                
                print("\n📝 COPY-PASTE CAPTION GENERATOR:")
                print(f"\"Something massive is brewing in {country}'s industrial sectors. 📉✈️\n\n"
                      f"Our analytical trading engine just scraped the latest official global trade networks "
                      f"and isolated a massive anomaly. During the {year} tracking intervals, "
                      f"total transactional volumes for commodity sector {hs_code} accelerated by a jaw-dropping "
                      f"+{growth}% year-over-year!\n\n"
                      f"This translates to an absolute structural spending spike of +${absolute_delta:,.2f} USD "
                      f"flooding into this market segment alone. In macroeconomics, moves this fast usually point "
                      f"to aggressive infrastructure projects, supply chain rerouting, or hidden manufacturing expansions.\n\n"
                      f"Want to track these trends before they hit mainstream business media? Download our app "
                      f"via the link in bio to monitor real-time global trade anomalies with active ad revenue monetization metrics! 📲💡\"")
                
                print("\n🚀 TARGET HIGHER-RETENTION HASHTAG PACKS:")
                print("#macroeconomics #globaltrade #dataanalytics #marketinsights #supplychain "
                      f"#{country.lower()}business #uncomtrade #financialintelligence #horizonanalytics #viralmarketing")
                
                print("\n🎯 AUDIENCE CATEGORIZATION SCOPE:")
                print(" -> Primary Interest Nodes: Day Traders, Geopolitical Analysts, Supply Chain Managers.")
                print(" -> Visual Recommendation: Pair with 'docs/viral_trend_chart.png' as an Instagram Carousel Post.")
                print("="*70)

    except Exception as e:
        print(f"Social data package generator failure: {e}")

if __name__ == "__main__":
    generate_viral_social_package()