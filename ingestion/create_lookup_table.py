import psycopg
import sys

DB_PARAMS = "dbname=project_horizon user=postgres host=localhost"

def create_table_via_python():
    print("🚀 Connecting to project_horizon database via Python...")
    try:
        with psycopg.connect(DB_PARAMS) as conn:
            with conn.cursor() as cur:
                # 1. Create the master country harmonization lookup table
                cur.execute("""
                    CREATE TABLE IF NOT EXISTS countries_lookup (
                        id SERIAL PRIMARY KEY,
                        country_name VARCHAR(100) NOT NULL,
                        iso_alpha3 CHAR(3) UNIQUE NOT NULL,
                        iso_numeric INT UNIQUE NOT NULL,
                        is_active BOOLEAN DEFAULT TRUE,
                        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                    );
                """)
                
                # 2. Add high-performance indexing fields for our API views
                cur.execute("""
                    CREATE INDEX IF NOT EXISTS idx_countries_numeric ON countries_lookup(iso_numeric);
                    CREATE INDEX IF NOT EXISTS idx_countries_alpha3 ON countries_lookup(iso_alpha3);
                """)
                
                conn.commit()
                print("✅ Table 'countries_lookup' and corresponding search indexes verified successfully!")
                
    except Exception as e:
        print(f"❌ Database execution fault: {e}", file=sys.stderr)

if __name__ == "__main__":
    create_table_via_python()