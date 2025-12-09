# src/transform.py
import pandas as pd
import numpy as np

def parse_dates(df):
    # standardize date column
    for c in df.columns:
        if 'date' in c.lower():
            df['date'] = pd.to_datetime(df[c], errors='coerce')
            break
    return df

def convert_temperature(df):
    # Try common temperature column names
    col = None
    for cand in ['temp_c', 'temp', 'temperature', 'avg_temp', 'tavg']:
        if cand in df.columns:
            col = cand
            break
    if col is None:
        df['temp_c'] = None
        df['temp_f'] = None
        return df

    df['temp_raw'] = pd.to_numeric(df[col], errors='coerce')
    median = df['temp_raw'].median(skipna=True)
    if median is None:
        df['temp_c'] = None
        df['temp_f'] = None
    else:
        if median > 60:  # likely Fahrenheit
            df['temp_c'] = (df['temp_raw'] - 32) * 5.0/9.0
        else:
            df['temp_c'] = df['temp_raw']
        df['temp_f'] = df['temp_c'] * 9.0/5.0 + 32
    return df

def standardize(df, city_name="Delhi"):
    df = parse_dates(df)
    df = convert_temperature(df)
    df['city'] = city_name
    # pick humidity and wind/precipitation if present
    for h in ['humidity', 'hum']:
        if h in df.columns:
            df['humidity'] = pd.to_numeric(df[h], errors='coerce')
            break
    for w in ['wind_kph', 'wind_speed', 'wind']:
        if w in df.columns:
            df['wind_kph'] = pd.to_numeric(df[w], errors='coerce')
            break
    for p in ['precipitation', 'rain', 'precip']:
        if p in df.columns:
            df['precipitation_mm'] = pd.to_numeric(df[p], errors='coerce')
            break
    df = df.drop_duplicates(subset=['date', 'city'])
    df = df.dropna(subset=['date'])  # must have date
    # final select
    out = pd.DataFrame({
        'date': pd.to_datetime(df['date']).dt.date,
        'city': df['city'],
        'temp_c': df.get('temp_c'),
        'temp_f': df.get('temp_f'),
        'humidity': df.get('humidity'),
        'wind_kph': df.get('wind_kph'),
        'precipitation_mm': df.get('precipitation_mm'),
        'description': df.get('weather') if 'weather' in df.columns else None
    })
    return out

if __name__ == "__main__":
    raw = pd.read_csv("data/processed/raw_copy.csv")
    cleaned = standardize(raw)
    cleaned.to_parquet("data/processed/cleaned_weather.parquet", index=False)
    print("Transformed and saved to data/processed/cleaned_weather.parquet. Rows:", len(cleaned))
