import psycopg

DB_PARAMS = "dbname=project_horizon user=postgres host=localhost"

def init_anomaly_table():
    with psycopg.connect(DB_PARAMS) as conn:
        with conn.cursor() as cur:
            # Create a table to store live calculated global anomalies
            cur.execute("""
                CREATE TABLE IF NOT EXISTS live_market_anomalies (
                    id VARCHAR(50) PRIMARY KEY,
                    country_name VARCHAR(100) NOT NULL,
                    country_iso3 VARCHAR(10) NOT NULL,
                    commodity_code VARCHAR(10) NOT NULL,
                    commodity_description TEXT NOT NULL,
                    import_change_percent NUMERIC(10, 2) NOT NULL,
                    export_change_percent NUMERIC(10, 2) NOT NULL,
                    net_impact_usd NUMERIC(20, 2) NOT NULL,
                    crisis_hook TEXT NOT NULL,
                    timestamp TIMESTAMPTZ DEFAULT NOW(),
                    category VARCHAR(20) NOT NULL
                );
            """)
            conn.commit()
    print("✅ Database table 'live_market_anomalies' is verified active.")

if __name__ == "__main__":
    init_anomaly_table()