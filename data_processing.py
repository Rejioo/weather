import pandas as pd
import sqlite3
from pathlib import Path

# Paths
BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"
DATA_DIR.mkdir(exist_ok=True)
EXCEL_PATH = BASE_DIR / "testset.xlsx"
DB_PATH = DATA_DIR / "weather.db"

def process_and_store_data():
    print("Reading Excel file...")
    df = pd.read_excel(EXCEL_PATH, engine="openpyxl")

    # Rename columns for readability
    rename_map = {
        'datetime_utc': 'datetime',
        '_conds': 'condition',
        '_dewptm': 'dew_point',
        '_heatindexm': 'heat_index',
        '_hum': 'humidity',
        '_pressurem': 'pressure',
        '_tempm': 'temperature',
        '_wspdm': 'wind_speed'
    }
    df.rename(columns=rename_map, inplace=True)

    # Convert datetime & handle missing values
    df['datetime'] = pd.to_datetime(df['datetime'], errors='coerce')
    df.dropna(subset=['datetime'], inplace=True)
    df.fillna(method='ffill', inplace=True)

    # Add date components
    df['year'] = df['datetime'].dt.year
    df['month'] = df['datetime'].dt.month
    df['day'] = df['datetime'].dt.day

    # Store to SQLite
    print("Creating SQLite database...")
    conn = sqlite3.connect(DB_PATH)
    df.to_sql("weather_data", conn, if_exists="replace", index=False)
    conn.close()
    print(f"✅ Done! Database saved at: {DB_PATH}")

if __name__ == "__main__":
    process_and_store_data()
