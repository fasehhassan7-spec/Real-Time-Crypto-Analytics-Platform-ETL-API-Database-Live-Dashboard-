import streamlit as st
import pandas as pd
import psycopg2
from streamlit_autorefresh import st_autorefresh

# ---------------------------------------------------------
# MENTOR EXPLANATION: The Live Dashboard
# ---------------------------------------------------------
# We use Streamlit because it turns Python scripts into interactive
# web apps instantly. No HTML/CSS needed!
# The dashboard directly queries our PostgreSQL database. 
# Because our ETL runs every 5 minutes (updating the DB in the background), 
# our dashboard shows real-time changes!
# ---------------------------------------------------------

# Auto-refresh the page every 60 seconds (60000 milliseconds)
# This fulfills the 'Live Behavior Requirement'
st_autorefresh(interval=60000, key="datahub_refresh")

import os
from dotenv import load_dotenv

load_dotenv()

DATABASE_URL = os.getenv("DATABASE_URL")

# Connect & Fetch Data (Cached slightly to avoid DB spam on every tiny interaction)
@st.cache_data(ttl=10)
def fetch_data():
    conn = psycopg2.connect(DATABASE_URL)
    # Using Pandas to read SQL directly into a DataFrame!
    query = "SELECT * FROM crypto_market ORDER BY market_cap DESC;"
    df = pd.read_sql(query, conn)
    conn.close()
    return df

st.set_page_config(page_title="Crypto Live Analytics", layout="wide", page_icon="📈")
st.title("🚀 Real-Time Cryptocurrency Analytics")
st.markdown("Automated ETL Pipeline: **CoinGecko API → Pandas → PostgreSQL → Streamlit**")

# Fetch fresh data
try:
    df = fetch_data()
except Exception as e:
    st.error(f"Database connection failed. Is PostgreSQL running? Error: {e}")
    st.stop()

if df.empty:
    st.warning("No data found! Please run the ETL Pipeline script (etl_pipeline.py) first.")
    st.stop()

# --- KPI CARDS ---
st.markdown("### 📊 Market Overview")
col1, col2, col3, col4 = st.columns(4)

total_market_cap = df['market_cap'].sum()
highest_gainer = df.loc[df['price_change_24h'].idxmax()]
most_volatile = df.loc[df['volatility_score'].idxmax()]
avg_price = df['current_price'].mean()

col1.metric("Total Market Cap", f"${total_market_cap:,.0f}")
col2.metric(f"🔥 Highest Gainer ({highest_gainer['symbol'].upper()})", f"${highest_gainer['current_price']}", f"{highest_gainer['price_change_24h']}%")
col3.metric(f"⚡ Most Volatile", most_volatile['symbol'].upper(), f"Score: {most_volatile['volatility_score']:,.0f}")
col4.metric("Average Price (Top 20)", f"${avg_price:,.2f}")

st.divider()

# --- CHARTS ---
colA, colB = st.columns(2)

with colA:
    st.subheader("💰 Market Capitalization (Top 10)")
    top_10_mc = df.head(10).sort_values(by="market_cap", ascending=True)
    st.bar_chart(data=top_10_mc.set_index("symbol")["market_cap"], use_container_width=True)

with colB:
    st.subheader("📈 24h Price Change (%)")
    st.line_chart(data=df.set_index("symbol")["price_change_24h"], use_container_width=True)

colC, colD = st.columns(2)

with colC:
    st.subheader("⚖️ Volume Comparison")
    st.bar_chart(data=df.set_index("symbol")["total_volume"], color="#ffaa00", use_container_width=True)

with colD:
    st.subheader("🌪️ Volatility Ranking")
    top_10_vol = df.sort_values(by="volatility_score", ascending=False).head(10)
    st.bar_chart(data=top_10_vol.set_index("symbol")["volatility_score"], color="#ff4444", use_container_width=True)

st.divider()
st.markdown(f"*Last extracted from DB at: {df['extraction_timestamp'].iloc[0]}*")
