import requests
import pandas as pd

def get_batch_api_data(subject="python"):
    url = f"https://openlibrary.org/subjects/{subject}.json?limit=10"
    response = requests.get(url)
    data = response.json()
    
    # Flattening the 'works' list into a table
    df = pd.json_normalize(data['works'])
    # Selecting specific columns for our DB
    df = df[['title', 'key', 'first_publish_year']]
    print(f"Batch pulled {len(df)} book records.")
    return df