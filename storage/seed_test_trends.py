import psycopg

DB_CONN = "dbname=project_horizon user=postgres host=127.0.0.1 port=5432"

def inject_mock_trends():
    # 1. Register the target HS Code item in the parent classification index first
    mock_classification = ("8504", "Electrical transformers, static converters and inductors", "HS")
    
    # 2. Seed a massive 200% trend spike for Australia importing electronic machinery
    # Year 2024: $5,000,000 | Year 2025: $15,000,000
    mock_flows = [
        ("AUS", "USA", "8504", "Import", 5000000.00, 2024, "WITS"),
        ("AUS", "USA", "8504", "Import", 15000000.00, 2025, "WITS")
    ]
    
    try:
        with psycopg.connect(DB_CONN) as conn:
            with conn.cursor() as cur:
                print("Registering required commodity classifications...")
                
                # Using an upsert mechanism to prevent error if the commodity is already registered
                cur.execute("""
                    INSERT INTO commodity_classifications (code, description, classification_type)
                    VALUES (%s, %s, %s)
                    ON CONFLICT (code) DO NOTHING;
                """, mock_classification)
                
                print("Injecting sample trade data for viral trend exploration...")
                # Safe parameterized child array query execution loop
                cur.executemany("""
                    INSERT INTO trade_flows (
                        reporter_country_code, 
                        partner_country_code, 
                        commodity_code,
                        flow_type, 
                        trade_value_usd, 
                        trade_year, 
                        source_api
                    ) VALUES (%s, %s, %s, %s, %s, %s, %s);
                """, mock_flows)
                
                conn.commit()
                print("Viral mock data successfully injected! ⚡")
    except Exception as e:
        print(f"Injection failed: {e}")

if __name__ == "__main__":
    inject_mock_trends()