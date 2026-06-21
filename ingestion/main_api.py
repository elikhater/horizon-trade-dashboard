from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import psycopg

app = FastAPI(title="Project Horizon - Macro Intelligence Gateway")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

DB_PARAMS = "dbname=project_horizon user=postgres host=localhost"

@app.get("/api/anomalies")
def get_market_anomalies():
    try:
        # Pull live computed trade stories straight out of PostgreSQL storage
        with psycopg.connect(DB_PARAMS) as conn:
            with conn.cursor() as cur:
                cur.execute("""
                    SELECT id, country_name, country_iso3, commodity_code, commodity_description,
                           import_change_percent, export_change_percent, net_impact_usd, crisis_hook, category
                    FROM live_market_anomalies
                    ORDER BY timestamp DESC;
                """)
                rows = cur.fetchall()
                
                # Transform database records cleanly into standard frontend camelCase collections
                feed = []
                for r in rows:
                    feed.append({
                        "id": r[0],
                        "countryName": r[1],
                        "countryIso3": r[2],
                        "commodityCode": r[3],
                        "commodityDescription": r[4],
                        "importChangePercent": float(r[5]),
                        "exportChangePercent": float(r[6]),
                        "netImpactUsd": float(r[7]),
                        "crisisHook": r[8],
                        "category": r[9]
                    })
                return feed
    except Exception as e:
        return {"error": f"Failed to retrieve operational database feed views: {e}"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main_api:app", host="127.0.0.1", port=8000, reload=True)