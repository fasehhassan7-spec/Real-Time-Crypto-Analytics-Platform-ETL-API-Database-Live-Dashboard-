# 🚀 Real-Time Crypto Analytics Platform

Welcome to your comprehensive Data Engineering capstone project! I am your AI Mentor, and I've structured this repository perfectly for your learning and demonstration.

## 🗂️ Project Structure

Your project contains the following essential files:
- `docker-compose.yml`: Instantly boots up a localized PostgreSQL server.
- `requirements.txt`: Contains all necessary Python packges (`pandas`, `streamlit`, `psycopg2`, etc.).
- `db_setup.py`: Task 1 - Sets up the relational database, table schemas, and indexes.
- `extract.py`: Task 2 - Communicates with the CoinGecko API safely.
- `transform.py`: Task 3 - Cleans missing values and generates new Feature Engineering metrics.
- `load.py`: Task 4 - Employs professional UPSERT mechanics to load data.
- `etl_pipeline.py`: Task 5 - Automates Extract > Transform > Load every 5 minutes continuously.
- `analysis.sql`: Task 6 - Provides raw KPI queries.
- `dashboard.py`: Task 7 - The real-time visual representation of your backend.

---

## 🎬 How to Run & Demonstrate Live Behavior

Follow these steps exactly to see the magic happen:

1. **Start the Database** 
   Ensure Docker Desktop is running. Open a terminal in this directory and type:
   ```bash
   docker-compose up -d
   ```
   *(This downloads and runs PostgreSQL in the background).*

2. **Install Dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Initialize the Schema**
   ```bash
   python db_setup.py
   ```
   *(You'll see a success message about transactions committing).*

4. **Start the Engine (ETL Pipeline)**
   Keep this terminal open!
   ```bash
   python etl_pipeline.py
   ```
   *(It will run an initial ingestion right immediately. It will then passively wait and run every 5 minutes forever).*

5. **Start the Live Dashboard**
   Open a *new* terminal window in this directory:
   ```bash
   streamlit run dashboard.py
   ```
   *(This will open a beautiful live dashboard in your browser. Because of `st_autorefresh`, it updates every 60 seconds. When `etl_pipeline.py` inserts new CoinGecko data periodically, Streamlit will automatically pull those new values and update the charts dynamically!)*

---

## 💡 Viva / Interview Tips!

Be ready to explain these concepts like a senior engineer:

1. **"Why did you use UPSERT?" (ON CONFLICT DO UPDATE)**
   > "In data pipelines, jobs might fail and restart. If I ran standard INSERTs and the job restarted, I would get redundant, double-counted rows (e.g. two entries of Bitcoin). UPSERT guarantees **Idempotency** — running the same job 10 times results in the exact same pristine database state as running it once."

2. **"Why separate Extract, Transform, and Load into different files?"**
   > "Modularity and blast radius control. If the database (`Load`) crashes, `Extract` and `Transform` still function fine and can dump temporary backups locally. If the API goes down, we have our raw JSON saves. Tight coupling introduces tight failure."

3. **"What is Feature Engineering?"**
   > "It is the process of generating new, highly valuable data points out of existing data. I created a `volatility_score` by multiplying the Absolute Price Change by Total Volume. This tells our investors instantly which coins have the wildest momentum."

4. **"Why use Indexes?"**
   > "Like an index at the back of a textbook, it allows the database engine to find specific timestamps or high market-cap rows instantly (`O(log n)`) instead of doing a costly Full Table Scan (`O(n)`). It makes dashboards lightning fast."

---

## ⚠️ Common Beginner Mistakes and How We Avoided Them

- **Mistake**: Forgetting Data Types in Pandas.
  - **Avoided**: We strictly dropped missing values (`.dropna()`) ensuring SQL wouldn't reject our insertions due to empty mathematical constraints.
- **Mistake**: Inserting Data 1 Row at a Time.
  - **Avoided**: We used `psycopg2.extras.execute_values` which performs **Batch Insertion**. It shoots 20 rows into the database in one single query, drastically saving network latency.
- **Mistake**: Leaving Broken Database Contexts.
  - **Avoided**: All our database connection scripts use `try/except/finally` structures where `conn.rollback()` acts as a safety harness to undo half-finished jobs if a crash occurred.

Good luck! You now have a tangible, production-style streaming data application.
