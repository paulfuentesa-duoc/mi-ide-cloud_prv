import pandas as pd
import time

# Import all three ingestion sources
from ingestion.get_csv_data import get_csv_data
from ingestion.batch_source import get_batch_api_data
from ingestion.realtime_source import fetch_live_weather

def run_orchestrator():
    # Our in-memory storage container
    data_warehouse = {}

    print("--- 1. INGESTING STATIC CSV ---")
    data_warehouse['pasajeros'] = get_csv_data()

    print("\n--- 2. INGESTING BATCH API (BOOKS) ---")
    data_warehouse['books'] = get_batch_api_data("cooking")
  
    print("\n--- 3. INGESTING REAL-TIME (WEATHER) ---")
    weather_snapshots = []
    
    # We take 3 snapshots to simulate a stream
    for i in range(3):
        print(f"  > Snapshot {i+1}...")
        df_snap = fetch_live_weather()
        if not df_snap.empty:
            weather_snapshots.append(df_snap)
        time.sleep(1) # Short delay
    
    if weather_snapshots:
        data_warehouse['weather_history'] = pd.concat(weather_snapshots, ignore_index=True)
    else:
        data_warehouse['weather_history'] = pd.DataFrame()

    # --- FINAL DISPLAY ---
    print("\n" + "="*40)
    print("      PIPELINE SUMMARY (IN-MEMORY)      ")
    print("="*40)
    
    for table_name, df in data_warehouse.items():
        print(f"\n📍 TABLE: {table_name}")
        if not df.empty:
            print(f"Rows: {len(df)} | Columns: {list(df.columns)}")
            print(df.head(2))
        else:
            print("Empty Table (Check connection)")

    return data_warehouse

if __name__ == "__main__":
    results = run_orchestrator()