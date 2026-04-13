# ingestion/realtime_source.py
import requests
import pandas as pd

def fetch_live_crypto_snapshot():
    """
    Fetches a single current snapshot of Bitcoin data.
    """
    url = "https://api.coincap.io/v2/assets/bitcoin"
    try:
        response = requests.get(url)
        response.raise_for_status() # Check for errors
        data = response.json()['data']
        
        # Create a single-row DataFrame
        df = pd.DataFrame([data])
        
        # Clean up: keep only what we need
        return df[['symbol', 'priceUsd', 'supply', 'changePercent24Hr']]
    except Exception as e:
        print(f"Error fetching real-time data: {e}")
        return pd.DataFrame() # Return empty DF on failure