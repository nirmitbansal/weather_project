# src/extract.py
import os
import pandas as pd
from config import KAGGLE

def find_csv(raw_dir="data/raw"):
    for f in os.listdir(raw_dir):
        if f.lower().endswith(".csv"):
            return os.path.join(raw_dir, f)
    return None

def load_raw_csv(path=None):
    if path is None:
        path = find_csv(KAGGLE['download_path'])
    if path is None:
        raise FileNotFoundError("No CSV found in data/raw - please place dataset CSV there.")
    df = pd.read_csv(path)
    print("Extracted CSV:", path, "shape:", df.shape)
    return df

if __name__ == "__main__":
    df = load_raw_csv()
    os.makedirs("data/processed", exist_ok=True)
    df.to_csv("data/processed/raw_copy.csv", index=False)
    print("Saved raw_copy to data/processed/raw_copy.csv")
