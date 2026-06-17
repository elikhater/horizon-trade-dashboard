import psycopg
import matplotlib.pyplot as plt
import os

# Core cluster database string
DB_CONN = "dbname=project_horizon user=postgres host=127.0.0.1 port=5432"
OUTPUT_DIR = "docs"

def generate_viral_chart():
    # Ensure our save target directory exists
    if not os.path.exists(OUTPUT_DIR):
        os.makedirs(OUTPUT_DIR)
        
    try:
        with psycopg.connect(DB_CONN) as conn:
            with conn.cursor() as cur:
                print("Extracting high-value anomaly matrices from database view...")
                
                # Fetch our highest value trend candidate
                cur.execute("""
                    SELECT current_year, country_name, commodity_code, prior_year_value, current_year_value, yoy_growth_percentage
                    FROM global_trade_anomalies 
                    WHERE yoy_growth_percentage > 10
                    ORDER BY absolute_growth_usd DESC LIMIT 1;
                """)
                
                record = cur.fetchone()
                if not record:
                    print("⚠️ No trending records present in database to render.")
                    return
                
                year, country, hs_code, prior_val, curr_val, pct = record
                prior_year = year - 1
                
                print(f"-> Selected Candidate: {country} | HS-{hs_code} (+{pct}% Surge)")
                
                # --- MATPLOTLIB DESIGN ENGINE ---
                plt.style.use('dark_background') # Dark mode for high visual retention
                fig, ax = plt.subplots(figsize=(6, 6))
                
                years = [str(prior_year), str(year)]
                values_in_millions = [float(prior_val) / 1_000_000, float(curr_val) / 1_000_000]
                
                # Generate a high-contrast bar plot layout
                bars = ax.bar(years, values_in_millions, color=['#475569', '#38bdf8'], width=0.5, edgecolor='none')
                
                # Visual spine adjustments
                ax.spines['top'].set_visible(False)
                ax.spines['right'].set_visible(False)
                ax.spines['left'].set_color('#475569')
                ax.spines['bottom'].set_color('#475569')
                
                # Add explicit data point labels atop the bars
                for bar in bars:
                    height = bar.get_height()
                    ax.annotate(f"${height:,.1f}M",
                                xy=(bar.get_x() + bar.get_width() / 2, height),
                                xytext=(0, 5),  
                                textcoords="offset points",
                                ha='center', va='bottom', fontsize=12, fontweight='bold', color='#f8fafc')
                
                # Typography Titles
                plt.title(f"HIDDEN ECONOMIC TREND ACCELERATION\n{country.upper()} | Commodity HS-{hs_code}\n", 
                          fontsize=12, fontweight='bold', color='#f8fafc', loc='center')
                plt.ylabel("Trade Value (Millions USD)", fontsize=10, color='#94a3b8')
                
                # FIXED: Changed weight='extrabold' to fontweight='bold' to avoid platform font parser error
                ax.text(0.5, max(values_in_millions) * 0.5, f"+{pct}%\nSURGE", 
                        fontsize=18, fontweight='bold', color='#38bdf8', ha='center', 
                        bbox=dict(facecolor='#0f172a', alpha=0.8, edgecolor='none'))
                
                plt.tight_layout()
                
                output_path = os.path.join(OUTPUT_DIR, "viral_trend_chart.png")
                plt.savefig(output_path, dpi=200, facecolor='#0f172a')
                plt.close()
                
                print(f"🎉 Asset creation successful! Visual chart locked at: {output_path}")

    except Exception as e:
        print(f"Media generation engine crash: {e}")

if __name__ == "__main__":
    generate_viral_chart()