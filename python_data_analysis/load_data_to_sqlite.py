# load_data_to_sqlite.py
import pandas as pd
import sqlite3
import os

# Paths
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATASET_PATH = os.path.join(BASE_DIR, "datasets", "index_1.csv")  # your CSV file
DB_PATH = os.path.join(BASE_DIR, "coffee_sales.db")  # SQLite database

# Check CSV exists
if not os.path.exists(DATASET_PATH):
    print(f"CSV not found: {DATASET_PATH}")
    exit(1)

# Load CSV
df = pd.read_csv(DATASET_PATH)

# Connect to SQLite
conn = sqlite3.connect(DB_PATH)
cursor = conn.cursor()

# Drop table if exists
cursor.execute("DROP TABLE IF EXISTS coffee_sales")
cursor.execute("""
CREATE TABLE coffee_sales (
    date TEXT,
    datetime TEXT,
    cash_type TEXT,
    card REAL,
    money REAL,
    coffee_name TEXT
)
""")

# Insert data into SQLite
df.to_sql("coffee_sales", conn, if_exists="replace", index=False)
conn.commit()
conn.close()

print(f"Data loaded successfully into {DB_PATH}")
