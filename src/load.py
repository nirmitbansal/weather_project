# src/load.py
import urllib.parse
import pandas as pd
from sqlalchemy import create_engine
from config import DB

def get_engine():
    user = DB['user']
    pw = DB['password'] or ""
    # URL-encode the password so special chars (like @, :) don't break the URI
    pw_quoted = urllib.parse.quote_plus(pw)
    host = DB['host']
    port = DB['port']
    db = DB['database']
    uri = f"mysql+pymysql://{user}:{pw_quoted}@{host}:{port}/{db}?charset=utf8mb4"
    engine = create_engine(uri, pool_pre_ping=True)
    return engine

def load_parquet(parquet_path="data/processed/cleaned_weather.parquet", table_name="weather_cleaned"):
    df = pd.read_parquet(parquet_path)
    engine = get_engine()
    # write to MySQL using pandas to_sql (for small/medium datasets)
    df.to_sql(table_name, con=engine, if_exists='append', index=False, method='multi', chunksize=1000)
    print(f"Loaded {len(df)} rows into {table_name}")

if __name__ == "__main__":
    load_parquet()
