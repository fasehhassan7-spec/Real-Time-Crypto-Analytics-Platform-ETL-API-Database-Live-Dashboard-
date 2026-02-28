import psycopg2
from psycopg2 import sql

# ---------------------------------------------------------
# MENTOR EXPLANATION: Database Setup & Transactions
# ---------------------------------------------------------
# Think of a database like a highly-secured filing cabinet.
# To put data inside, we first need to open the drawer (connection),
# create folders with specific formats (tables with schemas),
# and organize them so we can find things fast (indexes).
#
# TRANSACTIONS (Commit & Rollback):
# Imagine writing an essay in pen. A transaction is like writing
# it on a whiteboard first. If it looks good, you take a photo
# and "save" it (COMMIT). If you mess up, or the power goes out,
# you wipe it clean and start over (ROLLBACK). This ensures your
# database never has half-finished, corrupted, or messy data.
# ---------------------------------------------------------

import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# We no longer use localhost credentials. We use the Supabase connection string.
DATABASE_URL = os.getenv("DATABASE_URL")

def setup_database():
    conn = None
    try:
        # 1. Connect to PostgreSQL
        print("🔌 Connecting to PostgreSQL...")
        conn = psycopg2.connect(DATABASE_URL)
        cur = conn.cursor()

        # 2. Create Table: crypto_market
        print("🔨 Creating table 'crypto_market' schema...")
        create_table_query = """
        CREATE TABLE IF NOT EXISTS crypto_market (
            id VARCHAR(50) PRIMARY KEY,
            symbol VARCHAR(20) NOT NULL,
            name VARCHAR(100) NOT NULL,
            current_price NUMERIC(15, 6),
            market_cap NUMERIC(20, 2),
            total_volume NUMERIC(20, 2),
            price_change_24h NUMERIC(15, 6),
            volatility_score NUMERIC(30, 6),
            extraction_timestamp TIMESTAMP NOT NULL
        );
        """
        cur.execute(create_table_query)

        # 3. Add Indexes for faster querying
        # Why Index? Like a book's index, it helps the database find rows instantly
        # (e.g., matching the timestamp) instead of reading the entire table top to bottom.
        print("⚡ Adding indexes for optimization...")
        cur.execute("CREATE INDEX IF NOT EXISTS idx_market_cap ON crypto_market(market_cap DESC);")
        cur.execute("CREATE INDEX IF NOT EXISTS idx_timestamp ON crypto_market(extraction_timestamp DESC);")

        # 4. Commit the transaction
        conn.commit()
        print("✅ Database setup completed successfully! Changes committed.")

    except Exception as e:
        if conn:
            # If anything goes wrong, wipe the whiteboard!
            conn.rollback()
            print("⏪ Transaction Failed. Rollback executed.")
        print(f"❌ Error setting up database: {e}")
    finally:
        if conn:
            cur.close()
            conn.close()
            print("🔒 Connection closed.")

if __name__ == "__main__":
    setup_database()
