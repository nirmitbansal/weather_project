# src/config.py
from dotenv import load_dotenv
import os
load_dotenv()

DB = {
    "user": os.getenv("DB_USER", "nirmitbansal"),
    "password": os.getenv("DB_PASS", "nirmit@2708"),
    "host": os.getenv("DB_HOST", "127.0.0.1"),
    "port": int(os.getenv("DB_PORT", 3306)),
    "database": os.getenv("DB_NAME", "weather_db"),
}

KAGGLE = {
    "dataset_slug": os.getenv("KAGGLE_DATASET", ""),
    "download_path": os.getenv("DATA_RAW_PATH", "data/raw"),
}
