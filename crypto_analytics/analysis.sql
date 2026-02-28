-- ---------------------------------------------------------
-- MENTOR EXPLANATION: Data Analysis with SQL
-- ---------------------------------------------------------
-- This file contains SQL queries to analyze the populated data.
-- In a real company, Business Intelligence (BI) analysts connect
-- Dashboard tools (Tableau/PowerBI) to the database. These queries
-- represent the exact logic the dashboards run behind the scenes.
-- ---------------------------------------------------------

-- 1. Top 5 Gainers (24h)
-- Tells investors which coins are experiencing the highest pump.
SELECT name, symbol, price_change_24h, current_price 
FROM crypto_market 
ORDER BY price_change_24h DESC 
LIMIT 5;

-- 2. Top 5 by Market Cap
-- The undisputed titans of the crypto world.
SELECT name, symbol, market_cap 
FROM crypto_market 
ORDER BY market_cap DESC 
LIMIT 5;

-- 3. Average Market Cap
-- Simple mathematical grouping.
SELECT ROUND(AVG(market_cap), 2) AS average_market_cap 
FROM crypto_market;

-- 4. Total Crypto Market Value (of top 20 covered)
-- The combined financial gravity of the analyzed cryptocurrencies.
SELECT SUM(market_cap) AS total_market_value_top_20
FROM crypto_market;

-- 5. Volatility Ranking (Most explosive coins by activity)
-- Uses our Custom Feature Engineered column precisely!
SELECT name, symbol, volatility_score, current_price 
FROM crypto_market 
ORDER BY volatility_score DESC 
LIMIT 5;
