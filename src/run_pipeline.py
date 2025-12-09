# src/run_pipeline.py
from extract import load_raw_csv
from transform import standardize
from load import load_parquet
import os
import pandas as pd

def run():
    # 1. extract
    df = load_raw_csv()
    os.makedirs("data/processed", exist_ok=True)
    df.to_csv("data/processed/raw_copy.csv", index=False)
    print("Saved raw_copy.csv")

    # 2. transform
    cleaned = standardize(df)
    cleaned.to_parquet("data/processed/cleaned_weather.parquet", index=False)
    print("Saved cleaned_weather.parquet rows:", len(cleaned))

    # 3. load
    load_parquet("data/processed/cleaned_weather.parquet")

if __name__ == "__main__":
    run()
