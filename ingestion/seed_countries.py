import psycopg

def seed_lookup_table():
    # Connect using modern psycopg3 loop format (passwordless local fallback)
    conn = psycopg.connect(
        dbname="project_horizon",
        user="postgres",
        host="localhost",
        port="5432"
    )
    cursor = conn.cursor()
    
    # Create the normalization table if it doesn't exist
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS country_lookup (
            id SERIAL PRIMARY KEY,
            country_name VARCHAR(100) NOT NULL,
            iso3 VARCHAR(3) UNIQUE NOT NULL,
            comtrade_num INT UNIQUE NOT NULL
        );
    """)
    
    # Sample master dataset linking the variations
    countries_data = [
        ("Australia", "AUS", 36),
        ("United States", "USA", 842),
        ("Germany", "DEU", 276),
        ("Japan", "JPN", 392),
        ("China", "CHN", 156)
    ]
    
    # Insert data safely
    for name, iso3, num in countries_data:
        cursor.execute("""
            INSERT INTO country_lookup (country_name, iso3, comtrade_num)
            VALUES (%s, %s, %s)
            ON CONFLICT (iso3) DO NOTHING;
        """, (name, iso3, num))
        
    conn.commit()
    print("✅ Country lookup table created and seeded successfully!")
    cursor.close()
    conn.close()

if __name__ == "__main__":
    seed_lookup_table()