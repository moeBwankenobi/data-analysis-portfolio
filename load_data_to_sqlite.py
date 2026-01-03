from pathlib import Path
import pandas as pd
import sqlite3

# ----------------------------
# Paths
# ----------------------------
BASE_DIR = Path.home() / "Desktop" / "Portfolio"
DATASET_PATH = BASE_DIR / "datasets" / "index_1.csv"  # <-- Corrected path
DB_PATH = BASE_DIR / "coffee_sales.db"

print("Trying to read CSV from:", DATASET_PATH)

# ----------------------------
# Load CSV into DataFrame
# ----------------------------
df = pd.read_csv(DATASET_PATH)

print("CSV Loaded Successfully")
print(df.head())

# ----------------------------
# Create SQLite database
# ----------------------------
conn = sqlite3.connect(DB_PATH)

df.to_sql(
    name="coffee_sales",
    con=conn,
    if_exists="replace",
    index=False
)

conn.close()

print("Database created successfully!")
print(f"Database location: {DB_PATH}")

