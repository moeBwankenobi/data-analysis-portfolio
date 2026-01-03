# ============================================================
# COFFEE SHOP SALES ANALYSIS
# Author: Brandon Moe
# Purpose:
#   End-to-end exploratory data analysis project for a
#   data analyst portfolio.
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

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

DATASETS_DIR = os.path.join(BASE_DIR, "Datasets")
VISUALS_DIR = os.path.join(BASE_DIR, "visuals")

os.makedirs(VISUALS_DIR, exist_ok=True)

print(f"Base directory: {BASE_DIR}")
print(f"Visuals directory: {VISUALS_DIR}")


# ==============================
# 3. LOAD DATA
# ==============================

data_file = os.path.join(DATASETS_DIR, "index_1.csv")
df = pd.read_csv(data_file)

print("\nDataset loaded.")
print("Columns:", df.columns.tolist())


# ==============================
# 4. DATA CLEANING & PREP
# ==============================

df.columns = df.columns.str.strip().str.lower()

df["datetime"] = pd.to_datetime(df["datetime"], errors="coerce")
df["money"] = pd.to_numeric(df["money"], errors="coerce")

df = df.dropna(subset=["money"])

print("\nCleaned data preview:")
print(df.head())


# ==============================
# 5. EXPLORATORY ANALYSIS
# ==============================

total_transactions = len(df)
total_revenue = df["money"].sum()
average_sale = df["money"].mean()

print("\n--- KEY METRICS ---")
print(f"Transactions: {total_transactions}")
print(f"Total revenue: ${total_revenue:,.2f}")
print(f"Average sale: ${average_sale:,.2f}")

revenue_by_coffee = (
    df.groupby("coffee_name")["money"]
    .sum()
    .sort_values(ascending=False)
)

daily_revenue = (
    df.groupby(df["datetime"].dt.date)["money"]
    .sum()
)

payment_counts = df["cash_type"].value_counts()


# ==============================
# 6. VISUALIZATIONS (IMPROVED)
# ==============================

# ---- Plot 1: Revenue by Coffee Type ----
plt.figure(figsize=(11, 6))
revenue_by_coffee.plot(kind="bar", edgecolor="black")
plt.title("Revenue by Coffee Type", fontsize=14, fontweight="bold")
plt.xlabel("Coffee Type")
plt.ylabel("Revenue ($)")
plt.xticks(rotation=45, ha="right")
plt.grid(axis="y", linestyle="--", alpha=0.6)

coffee_plot_path = os.path.join(VISUALS_DIR, "revenue_by_coffee.png")
plt.savefig(coffee_plot_path, bbox_inches="tight")
plt.close()

print("Saved: revenue_by_coffee.png")


# ---- Plot 2: Daily Revenue Trend ----
plt.figure(figsize=(11, 5))
daily_revenue.plot(marker="o")
plt.title("Daily Revenue Trend", fontsize=14, fontweight="bold")
plt.xlabel("Date")
plt.ylabel("Revenue ($)")
plt.grid(True, linestyle="--", alpha=0.6)

daily_plot_path = os.path.join(VISUALS_DIR, "daily_revenue.png")
plt.savefig(daily_plot_path, bbox_inches="tight")
plt.close()

print("Saved: daily_revenue.png")


# ---- Plot 3: Payment Type Distribution ----
plt.figure(figsize=(6, 6))
payment_counts.plot(
    kind="pie",
    autopct="%1.1f%%",
    startangle=90,
    wedgeprops={"edgecolor": "black"}
)
plt.title("Payment Method Distribution", fontweight="bold")
plt.ylabel("")

payment_plot_path = os.path.join(VISUALS_DIR, "payment_distribution.png")
plt.savefig(payment_plot_path, bbox_inches="tight")
plt.close()

print("Saved: payment_distribution.png")


# ==============================
# 7. EXPORT SUMMARY METRICS
# ==============================

summary_df = pd.DataFrame({
    "metric": [
        "total_transactions",
        "total_revenue",
        "average_sale"
    ],
    "value": [
        total_transactions,
        total_revenue,
        average_sale
    ]
})

summary_path = os.path.join(BASE_DIR, "summary_metrics.csv")
summary_df.to_csv(summary_path, index=False)

print("Saved: summary_metrics.csv")


# ==============================
# 8. SCRIPT COMPLETE
# ==============================

print("\nAnalysis complete. All outputs generated successfully.")
