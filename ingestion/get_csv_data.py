import pandas as pd

def get_csv_data():
    url = "ingestion/Titanic.csv"
    df = pd.read_csv(url)
    print(f"{len(df)} filas extraidas desde archivo Titanic.csv")
    return df

