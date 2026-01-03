# ============================================================
# COFFEE SHOP SALES ANALYSIS
# Author: Brandon Moe
# Purpose:
#   End-to-end exploratory data analysis project for a
#   data analyst portfolio.
#
#   This script:
#   1. Loads coffee shop sales data
#   2. Cleans and validates the dataset
#   3. Performs exploratory analysis
#   4. Generates and saves visualizations
#
# ============================================================


# ==============================
# 1. IMPORT LIBRARIES
# ==============================

import os
import pandas as pd
import matplotlib.pyplot as plt


# ==============================
# 2. PROJECT PATH SETUP
# ==============================

# Get the absolute path of this script
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# Define paths for datasets and visuals
DATASETS_DIR = os.path.join(BASE_DIR, "Datasets")
VISUALS_DIR = os.path.join(BASE_DIR, "visuals")

# Ensure visuals directory exists
os.makedirs(VISUALS_DIR, exist_ok=True)

print(f"Project base directory: {BASE_DIR}")
print(f"Visuals will be saved to: {VISUALS_DIR}")


# ==============================
# 3. LOAD DATA
# ==============================

# Path to dataset
data_file = os.path.join(DATASETS_DIR, "index_1.csv")

# Load CSV into DataFrame
df = pd.read_csv(data_file)

print("\nDataset loaded successfully.")
print("Columns found:", df.columns.tolist())


# ==============================
# 4. DATA CLEANING & PREPARATION
# ==============================

# Standardize column names
df.columns = df.columns.str.strip().str.lower()

# Convert datetime column
df["datetime"] = pd.to_datetime(df["datetime"], errors="coerce")

# Ensure money column is numeric
df["money"] = pd.to_numeric(df["money"], errors="coerce")

# Drop rows with missing revenue
df = df.dropna(subset=["money"])

print("\nData cleaning complete.")
print(df.head())


# ==============================
# 5. EXPLORATORY DATA ANALYSIS
# ==============================

# Basic metrics
total_transactions = len(df)
total_revenue = df["money"].sum()
average_sale = df["money"].mean()

print("\n--- Key Metrics ---")
print(f"Total transactions: {total_transactions}")
print(f"Total revenue: ${total_revenue:,.2f}")
print(f"Average sale: ${average_sale:,.2f}")

# Revenue by coffee type
revenue_by_coffee = (
    df.groupby("coffee_name")["money"]
    .sum()
    .sort_values(ascending=False)
)

# Revenue by day
daily_revenue = (
    df.groupby(df["datetime"].dt.date)["money"]
    .sum()
)


# ==============================
# 6. VISUALIZATIONS
# ==============================

# ---- Plot 1: Revenue by Coffee Type ----
plt.figure(figsize=(10, 6))
revenue_by_coffee.plot(kind="bar")
plt.title("Revenue by Coffee Type")
plt.xlabel("Coffee Name")
plt.ylabel("Revenue ($)")
plt.xticks(rotation=45, ha="right")

coffee_plot_path = os.path.join(VISUALS_DIR, "revenue_by_coffee.png")
plt.savefig(coffee_plot_path, bbox_inches="tight")
plt.close()

print("Saved: revenue_by_coffee.png")


# ---- Plot 2: Daily Revenue Trend ----
plt.figure(figsize=(10, 5))
daily_revenue.plot(kind="line")
plt.title("Daily Revenue Over Time")
plt.xlabel("Date")
plt.ylabel("Revenue ($)")

daily_plot_path = os.path.join(VISUALS_DIR, "daily_revenue.png")
plt.savefig(daily_plot_path, bbox_inches="tight")
plt.close()

print("Saved: daily_revenue.png")


# ---- Plot 3: Payment Type Distribution ----
payment_counts = df["cash_type"].value_counts()

plt.figure(figsize=(6, 6))
payment_counts.plot(kind="pie", autopct="%1.1f%%", startangle=90)
plt.title("Payment Type Distribution")
plt.ylabel("")

payment_plot_path = os.path.join(VISUALS_DIR, "payment_distribution.png")
plt.savefig(payment_plot_path, bbox_inches="tight")
plt.close()

print("Saved: payment_distribution.png")


# ==============================
# 7. EXPORT SUMMARY DATA
# ==============================

summary_path = os.path.join(BASE_DIR, "summary_metrics.csv")

summary_df = pd.DataFrame({
    "metric": ["total_transactions", "total_revenue", "average_sale"],
    "value": [total_transactions, total_revenue, average_sale]
})

summary_df.to_csv(summary_path, index=False)

print("Saved: summary_metrics.csv")


# ==============================
# 8. SCRIPT COMPLETE
# ==============================

print("\nAnalysis complete. All outputs saved successfully.")

