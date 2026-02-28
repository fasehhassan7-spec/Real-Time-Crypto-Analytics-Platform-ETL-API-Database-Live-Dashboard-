import psycopg2
from psycopg2 import extras
from datetime import datetime

# ---------------------------------------------------------
# MENTOR EXPLANATION: The Load Layer & UPSERT Mastery
# ---------------------------------------------------------
# We are uploading our clean data into the PostgreSQL database.
# 
# BATCH INSERTS:
# We are sending 20 rows simultaneously using `execute_values`.
# Analogy: Carrying 20 groceries in one bag versus walking back to the 
# car 20 separate times. Batching makes pipelines 100x faster!
#
# UPSERT (Update if exists, Insert if new):
# What happens if Bitcoin is already in our Database from 5 mins ago? 
# We DO NOT want duplicate rows!
# The `ON CONFLICT (id) DO UPDATE` command checks:
# "Is this ID already here? If YES -> Replace prices. If NO -> Enter as new item."
# Idempotency is deeply valued in Data Engineering!
# ---------------------------------------------------------

import os
from dotenv import load_dotenv

load_dotenv()

DATABASE_URL = os.getenv("DATABASE_URL")

def load_data(df):
    if df is None or df.empty:
        print("⚠️ No clean data to load.")
        return

    print(f"[{datetime.now().strftime('%H:%M:%S')}] 💾 Starting Load Layer...")
    
    # Convert DataFrame out of Pandas into a basic List of Tuples for SQL
    data_tuples = [tuple(x) for x in df.to_numpy()]
    
    # The magical UPSERT Query
    insert_query = """
        INSERT INTO crypto_market (
            id, symbol, name, current_price, market_cap, 
            total_volume, price_change_24h, volatility_score, extraction_timestamp
        ) VALUES %s
        ON CONFLICT (id) 
        DO UPDATE SET 
            current_price = EXCLUDED.current_price,
            market_cap = EXCLUDED.market_cap,
            total_volume = EXCLUDED.total_volume,
            price_change_24h = EXCLUDED.price_change_24h,
            volatility_score = EXCLUDED.volatility_score,
            extraction_timestamp = EXCLUDED.extraction_timestamp;
    """

    conn = None
    try:
        conn = psycopg2.connect(DATABASE_URL)
        cur = conn.cursor()
        
        # Execute values is highly optimized for huge batch insertions
        extras.execute_values(cur, insert_query, data_tuples)
        
        conn.commit()
        print(f"✅ Loaded {len(df)} records into the database securely!")
        
    except Exception as e:
        if conn:
            conn.rollback() # Never leave half-written data
        print(f"❌ Error loading data: {e}")
    finally:
        if conn:
            cur.close()
            conn.close()

if __name__ == "__main__":
    print("This file contains the logic to load. Run ETL Pipeline instead!")
