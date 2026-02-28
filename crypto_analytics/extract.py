import requests
import json
import os
from datetime import datetime

# ---------------------------------------------------------
# MENTOR EXPLANATION: The Extract Layer
# ---------------------------------------------------------
# In the real world, data lives everywhere. Here, it lives on CoinGecko.
# 'Extracting' means securely calling their API to fetch the latest data.
# 
# We must ALWAYS handle errors (e.g., what if the API is down?) and
# save the RAW data to local JSON files. 
# Why save raw data? Because if our parsing/transformation code breaks later,
# we still have the raw copy to try again without losing historical API responses!
# This is called building a "Data Lake" mentality.
# ---------------------------------------------------------

API_URL = "https://api.coingecko.com/api/v3/coins/markets"
PARAMS = {
    "vs_currency": "usd",
    "order": "market_cap_desc",
    "per_page": 20,
    "page": 1,
    "sparkline": False
}

def extract_data():
    print(f"[{datetime.now().strftime('%H:%M:%S')}] 🚀 Starting Extraction Layer...")
    try:
        response = requests.get(API_URL, params=PARAMS)
        
        # Validate response: .raise_for_status() crashes safely if response is not 200 OK
        response.raise_for_status() 
        data = response.json()
        
        # Save raw data locally for auditing/logging
        os.makedirs("data/raw", exist_ok=True)
        timestamp_str = datetime.now().strftime("%Y%m%d_%H%M%S")
        filepath = f"data/raw/crypto_raw_{timestamp_str}.json"
        
        with open(filepath, 'w') as f:
            json.dump(data, f)
            
        print(f"✅ Extracted {len(data)} coins successfully. Saved safely to {filepath}")
        return data
        
    except requests.exceptions.HTTPError as err:
        print(f"❌ Rate limit or API error: {err}")
        return None
    except Exception as e:
        print(f"❌ Unexpected Error: {e}")
        return None

if __name__ == "__main__":
    extracted = extract_data()
    if extracted:
        print("Data is ready for Transform Layer!")
