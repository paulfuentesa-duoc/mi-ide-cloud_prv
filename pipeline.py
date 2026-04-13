import pandas as pd
import time

# Import all three ingestion sources
from ingestion.get_csv_data import get_csv_data
from ingestion.batch_source import get_batch_api_data
from ingestion.realtime_source import fetch_live_crypto_snapshot

def run_orchestrator():
    # Our in-memory storage container
    data_warehouse = {}

    print("--- 1. INGESTING STATIC CSV ---")
    data_warehouse['pasajeros'] = get_csv_data()

    print("\n--- 2. INGESTING BATCH API (BOOKS) ---")
    data_warehouse['books'] = get_batch_api_data("data-science")

    print("\n--- 3. INGESTING REAL-TIME (CRYPTO) ---")
    # We will simulate a stream by calling the source 3 times
    crypto_snapshots = []
    for i in range(3):
        print(f"  > Snapshot {i+1}...")
        snapshot = fetch_live_crypto_snapshot()
        
        # Add a local timestamp to see when we grabbed it
        snapshot['collected_at'] = time.strftime('%H:%M:%S')
        crypto_snapshots.append(snapshot)
        
        time.sleep(2) # Wait 2 seconds between snapshots
    
    # Combine snapshots into one "History" DataFrame
    data_warehouse['crypto_history'] = pd.concat(crypto_snapshots, ignore_index=True)

    # --- FINAL DISPLAY ---
    print("\n" + "="*30)
    print("PIPELINE SUMMARY (IN-MEMORY)")
    print("="*30)
    
    for key in data_warehouse:
        print(f"\nTable: {key}")
        print(data_warehouse[key].head(2)) # Show top 2 rows of each

    return data_warehouse

if __name__ == "__main__":
    results = run_orchestrator()