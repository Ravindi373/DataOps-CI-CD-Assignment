import os
from pathlib import Path
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent.parent
RAW_PATH = BASE_DIR / 'data' / 'raw' / 'customers.csv'
PROCESSED_DIR = BASE_DIR / 'data' / 'processed'
OUTPUT_PATH = PROCESSED_DIR / 'cleaned_customer.csv'

def extract():
    df = pd.read_csv(RAW_PATH)
    return df

def transform(df):
    cleaned_df = df.dropna()
    return cleaned_df

def load(df):
    PROCESSED_DIR.mkdir(parents=True, exist_ok=True)
    df.to_csv(OUTPUT_PATH, index=False)

def main():
    df = extract()
    cleaned_df = transform(df)
    load(cleaned_df)

    print("ETL process completed successfully.")

if __name__ == "__main__":
    main()
