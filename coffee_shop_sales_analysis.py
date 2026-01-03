# ============================================================
# Coffee Shop Sales Analysis (Python + SQLite)
# ============================================================

import sqlite3
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# ----------------------------
# Paths
# ----------------------------
BASE_DIR = Path.home() / "Desktop" / "Portfolio"
DB_PATH = BASE_DIR / "coffee_sales.db"
VISUALS_DIR = BASE_DIR / "visuals"

# Create visuals folder if it doesn't exist
VISUALS_DIR.mkdir(exist_ok=True)

# ----------------------------
# Connect to SQLite Database
# ----------------------------
conn = sqlite3.connect(DB_PATH)

# ----------------------------
# Load data into pandas DataFrame
# ----------------------------
df = pd.read_sql_query("SELECT * FROM coffee_sales", conn)
print("Data loaded from database:")
print(df.head())

# ----------------------------
# 1. Total Revenue and Average Sale
# ----------------------------
total_revenue = df['money'].sum()
average_sale = df['money'].mean()

print(f"\nTotal Revenue: ${total_revenue:.2f}")
print(f"Average Sale: ${average_sale:.2f}")

# ----------------------------
# 2. Revenue by Coffee Product
# ----------------------------
revenue_by_coffee = df.groupby('coffee_name')['money'].sum().sort_values(ascending=False)
print("\nRevenue by Coffee Product:")
print(revenue_by_coffee)

# Plot bar chart
plt.figure(figsize=(10,6))
revenue_by_coffee.plot(kind='bar', color='sienna')
plt.title("Revenue by Coffee Product")
plt.ylabel("Revenue ($)")
plt.xlabel("Coffee Name")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig(VISUALS_DIR / "revenue_by_coffee.png")
plt.close()

# ----------------------------
# 3. Daily Revenue Trend
# ----------------------------
df['date_only'] = pd.to_datetime(df['datetime']).dt.date
daily_revenue = df.groupby('date_only')['money'].sum()

print("\nDaily Revenue:")
print(daily_revenue)

# Plot line chart
plt.figure(figsize=(10,6))
daily_revenue.plot(kind='line', marker='o', color='green')
plt.title("Daily Revenue Trend")
plt.ylabel("Revenue ($)")
plt.xlabel("Date")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig(VISUALS_DIR / "daily_revenue_trend.png")
plt.close()

# ----------------------------
# 4. Payment Method Analysis
# ----------------------------
payment_counts = df['cash_type'].value_counts()
print("\nTransactions by Payment Method:")
print(payment_counts)

# Plot pie chart
plt.figure(figsize=(6,6))
payment_counts.plot(kind='pie', autopct='%1.1f%%', startangle=90, colors=['#ff9999','#66b3ff','#99ff99'])
plt.title("Payment Method Distribution")
plt.ylabel("")
plt.tight_layout()
plt.savefig(VISUALS_DIR / "payment_method_distribution.png")
plt.close()

# ----------------------------
# Close database connection
# ----------------------------
conn.close()

print("\n✅ Analysis complete. Visuals saved in:", VISUALS_DIR)
