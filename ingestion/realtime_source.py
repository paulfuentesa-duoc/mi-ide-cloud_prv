import requests
import pandas as pd

def fetch_live_weather():
    """
    Acts as our real-time source. Fetches current weather for London.
    """
    url = "https://api.open-meteo.com/v1/forecast?latitude=-33.453654&longitude=-70.573846&current_weather=true"
    try:
        response = requests.get(url, timeout=5)
        response.raise_for_status()
        # Extract the 'current_weather' dictionary
        data = response.json()['current_weather']
        return pd.DataFrame([data])
    except Exception as e:
        print(f"⚠️ Weather API failed: {e}")
        return pd.DataFrame()