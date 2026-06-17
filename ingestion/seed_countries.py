import psycopg

# Connection string pointing to your password-free local loop
DB_CONN = "dbname=project_horizon user=postgres host=127.0.0.1 port=5432"

def seed_master_countries():
    # Initial alignment dictionary: maps names, ISO Alpha-3, and UN M49 Numeric codes
    country_data = [
        ("Australia", "AUS", 36),
        ("United States", "USA", 840),
        ("United Kingdom", "GBR", 826),
        ("Germany", "DEU", 276),
        ("Japan", "JPN", 392)
    ]
    
    try:
        with psycopg.connect(DB_CONN) as conn:
            with conn.cursor() as cur:
                print("Seeding master country alignment dictionary...")
                
                # Using upsert syntax to gracefully ignore duplicates if re-run
                cur.executemany("""
                    INSERT INTO master_countries (country_name, iso_alpha3, m49_numeric)
                    VALUES (%s, %s, %s)
                    ON CONFLICT (iso_alpha3) DO NOTHING;
                """, country_data)
                
                conn.commit()
                print("Successfully seeded harmonization layer! 🎉")
    except Exception as e:
        print(f"An error occurred while seeding the database: {e}")

if __name__ == "__main__":
    seed_master_countries()