from http.server import BaseHTTPRequestHandler, HTTPServer
import json
import psycopg

DB_CONN = "dbname=project_horizon user=postgres host=127.0.0.1 port=5432"
PORT = 8080

class MobileAppAPIGateway(BaseHTTPRequestHandler):
    def do_GET(self):
        # Establish endpoint routes matching mobile requests
        if self.path == '/api/trends':
            self.send_response(200)
            self.send_header('Content-Type', 'application/json')
            # Enable CORS so your mobile app can read the API from any device loop
            self.send_header('Access-Control-Allow-Origin', '*')
            self.end_headers()
            
            trends_payload = []
            try:
                with psycopg.connect(DB_CONN) as conn:
                    with conn.cursor() as cur:
            # Modified to pull from both anomalies and raw flows if YoY isn't calculated yet
                        cur.execute("""
                            SELECT 
                                COALESCE(current_year, trade_year) AS year,
                                COALESCE(country_name, reporter_country_code) AS country,
                                commodity_code,
                                COALESCE(yoy_growth_percentage, 0.0) AS growth,
                                COALESCE(absolute_growth_usd, trade_value_usd) AS value
                            FROM trade_flows tf
                            LEFT JOIN global_trade_anomalies gta ON tf.commodity_code = gta.commodity_code AND tf.trade_year = gta.current_year
                            LEFT JOIN master_countries mc ON tf.reporter_country_code = mc.iso_alpha3 OR tf.reporter_country_code = mc.m49_numeric::text
                            ORDER BY value DESC LIMIT 10;
                        """)
                        for row in cur.fetchall():
                            trends_payload.append({
                                "year": row[0],
                                "country": row[1],
                                "commodity_code": row[2],
                                "yoy_growth_percentage": float(row[3]),
                                "absolute_growth_usd": float(row[4]),
                                "show_ad_interstitial": True # Flag telling the app UI to fire a Google AdMob frame
                            })
            except Exception as e:
                trends_payload = {"error": f"Database gateway failure: {e}"}
                
            # Write the JSON back to the mobile application connection stream
            self.wfile.write(json.dumps(trends_payload).encode('utf-8'))
        else:
            self.send_response(404)
            self.end_headers()
            self.wfile.write(b"Endpoint not found.")

def run_server():
    server_address = ('', PORT)
    httpd = HTTPServer(server_address, MobileAppAPIGateway)
    print(f"📡 Project Horizon Mobile API Gateway live on port {PORT}... Ready for app connections!")
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        print("\nShutting down API server nodes safely.")
        httpd.server_close()

if __name__ == "__main__":
    run_server()