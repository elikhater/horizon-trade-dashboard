import urllib.request
import json
import time

API_URL = "http://localhost:8080/api/trends"

def simulate_mobile_app_interface():
    print("=================================================================")
    print("📱 PROJECT HORIZON: MOBILE CLIENT UI EMULATOR")
    print("=================================================================")
    print("🔄 Initializing system handshake... Fetching live API trend feeds...\n")
    
    try:
        # Request the JSON packet from your active API gateway server
        response = urllib.request.urlopen(API_URL, timeout=5)
        data_packet = response.read().decode('utf-8')
        trends_list = json.loads(data_packet)
        
        if not trends_list or "error" in trends_list:
            print("⚠️ App Interface State: No active market metrics returned from server.")
            return
            
        print(f"✅ Download Complete! Loaded {len(trends_list)} trends. Rendering App Screens...\n")
        time.sleep(1)
        
        # Simulating the UI listing loops on a smartphone screen
        for index, item in enumerate(trends_list, 1):
            print(f"📺 SCREEN ITEM #{index} [Commodity HS-{item['commodity_code']}]")
            print(f"   📍 Region: {item['country'].upper()}")
            print(f"   📈 Performance: +{item['yoy_growth_percentage']}% Year-over-Year Shift")
            print(f"   💵 Net Value Delta: +${item['absolute_growth_usd']:,.2f} USD")
            print("   --------------------------------------------------------------")
            
            # TRIGGER THE COMMERCIAL MONETIZATION LAYER:
            # If the API packet tells us an ad is configured for this threshold, trigger the interstitial window frame!
            if item.get('show_ad_interstitial'):
                print("   [🔒 GOOGLE ADMOB FRAME ENGAGED]")
                print("   >> INTERSTITIAL VIDEO AD LOOP RUNNING: 'Watch to unlock deeper analytics...'")
                print("   [🔓 AD COMPLETED - CONTINUING USER CONTENT STREAM]")
                print("   --------------------------------------------------------------")
                time.sleep(1.5)
                
        print("\n🏁 Screen rendering cycles completed successfully. App status: Stable.")
        print("=================================================================")

    except Exception as e:
        print(f"❌ Connection Failure: Could not reach the API Gateway ({e}).")
        print("💡 Resolution Guide: Make sure your server is running in another terminal window via:")
        print("   python gateway/app_api_server.py")

if __name__ == "__main__":
    simulate_mobile_app_interface()