import pandas as pd
from datetime import datetime

# ---------------------------------------------------------
# MENTOR EXPLANATION: The Transform Layer
# ---------------------------------------------------------
# Real-world data is extremely messy! In Data Engineering, we ALWAYS 
# clean it before allowing it anywhere near our main database.
#
# Goals:
# 1. Clean up missing values (Nulls/NaNs) so math operations don't fail later.
# 2. Keep only the columns we actually need (reducing storage cost).
# 3. FEATURE ENGINEERING: Creating new valuable data points from existing ones.
#    Here, we calculate Volatility Score = abs(Price Change) * Volume.
#    This helps analysts see which coin is heavily traded AND wildly fluctuating.
# ---------------------------------------------------------

def transform_data(raw_data):
    if not raw_data:
        print("⚠️ No raw data received. Skipping transform.")
        return None
        
    print(f"[{datetime.now().strftime('%H:%M:%S')}] 🛠️ Starting Transform Layer...")
    
    # Load JSON directly into a Pandas DataFrame (Python's Excel)
    df = pd.DataFrame(raw_data)
    
    # Keep only the columns we care about
    columns_needed = [
        'id', 'symbol', 'name', 'current_price', 
        'market_cap', 'total_volume', 'price_change_24h'
    ]
    
    # Filter columns safely
    df = df[[col for col in columns_needed if col in df.columns]]
    
    # --- 1. HANDLE NULL VALUES ---
    # Drop completely broken rows where crucial pricing fields are missing
    df.dropna(subset=['current_price', 'market_cap'], inplace=True)
    # Fill minor missing number patches with 0 instead of Null
    df.fillna(0, inplace=True)
    
    # --- 2. FEATURE ENGINEERING ---
    # Volatility Score tells us how crazy the market is for this coin right now
    df['volatility_score'] = df['price_change_24h'].abs() * df['total_volume']
    
    # --- 3. ADD TIMESTAMP ---
    # Essential for tracking WHEN the database was populated (time-series)
    df['extraction_timestamp'] = datetime.now()
    
    print(f"✅ Transformation complete. Sent {len(df)} cleaned rows forward.")
    return df

if __name__ == "__main__":
    print("This file contains the logic to transform. Run ETL Pipeline instead!")
