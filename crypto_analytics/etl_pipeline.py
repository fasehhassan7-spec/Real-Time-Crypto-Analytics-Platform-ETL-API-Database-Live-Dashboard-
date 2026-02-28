import time
import schedule
from datetime import datetime

# Import our custom modules (our engine pieces)
from extract import extract_data
from transform import transform_data
from load import load_data

# ---------------------------------------------------------
# MENTOR EXPLANATION: ETL Orchestration
# ---------------------------------------------------------
# We successfully built the individual pieces: Extract, Transform, Load.
# Orchestration is simply putting the engine together and ensuring
# it runs automatically without human intervention.
# 
# In multi-million dollar corporations, engineers use Apache Airflow or 
# Prefect to build this. Here, we use the simple Python `schedule` library!
# We also log everything to the terminal, acting as our control center.
# ---------------------------------------------------------

def run_etl():
    print("\n" + "━"*60)
    print(f"🔄 ETL Job Executing at {datetime.now().strftime('%H:%M:%S')}")
    print("━"*60)
    
    # 1. Extract Phase
    raw_json = extract_data()
    
    if raw_json is not None:
        # 2. Transform Phase
        clean_dataframe = transform_data(raw_json)
        
        if clean_dataframe is not None:
            # 3. Load Phase
            load_data(clean_dataframe)
            
    print(f"✅ ETL Job Successfully Finished at {datetime.now().strftime('%H:%M:%S')}")
    print("━"*60 + "\n")

if __name__ == "__main__":
    print("🌟 Booting up your Real-Time ETL Pipeline Controller 🌟")
    print("Executing the initial run right now...")
    
    # Run once immediately
    run_etl()
    
    # Schedule to automate updates every 5 minutes
    print("⏰ Schedule Activated: Running every 5 minutes. (Press CTRL+C to quit)\n")
    schedule.every(5).minutes.do(run_etl)
    
    # Infinite loop to keep the scheduler watching the clock
    while True:
        schedule.run_pending()
        time.sleep(1)
