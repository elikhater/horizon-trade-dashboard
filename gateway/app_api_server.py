from http.server import BaseHTTPRequestHandler, HTTPServer
import json
import psycopg

# Connection string for your local PostgreSQL instance
DB_CONN = "dbname=project_horizon user=postgres host=127.0.0.1 port=5432"
PORT = 8080

class MobileAppAPIGateway(BaseHTTPRequestHandler):
    def do_GET(self):
        # Establish route boundaries matching mobile app web fetches
        if self.path == '/api/trends':
            self.send_response(200)
            self.send_header('Content-Type', 'application/json')
            # Enable Cross-Origin Resource Sharing (CORS) for external app connection wrappers
            self.send_header('Access-Control-Allow-Origin', '*')
            self.end_headers()
            
            trends_payload = []
            try:
                with psycopg.connect(DB_CONN) as conn:
                    with conn.cursor() as cur:
                        # Extract all anomalies calculated over unified sources
                        cur.execute("""
                            SELECT current_year, country_name, commodity_code, yoy_growth_percentage, absolute_growth_usd 
                            FROM global_trade_anomalies 
                            WHERE yoy_growth_percentage > 10
                            ORDER BY yoy_growth_percentage DESC;
                        """)
                        for row in cur.fetchall():
                            trends_payload.append({
                                "year": row[0],
                                "country": row[1],
                                "commodity_code": row[2],
                                "yoy_growth_percentage": float(row[3]),
                                "absolute_growth_usd": float(row[4]),
                                "show_ad_interstitial": True # Ad Injection flag for monetization layer
                            })
            except Exception as e:
                trends_payload = {"error": f"Database gateway failure: {e}"}
                
            # Write JSON data packet to network output stream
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