# ============================================================
# Coffee Shop Interactive Dashboard (Portfolio Version)
# ============================================================

import streamlit as st
import pandas as pd
import sqlite3
import matplotlib.pyplot as plt

# ----------------------------
# Dashboard Config
# ----------------------------
st.set_page_config(page_title="Coffee Shop Dashboard", layout="wide")
st.title("☕ Coffee Shop Interactive Dashboard")
st.write("Filter by date and coffee product to explore sales metrics and trends.")

# ----------------------------
# Connect to SQLite Database
# ----------------------------
conn = sqlite3.connect("coffee_sales.db")
df = pd.read_sql_query("SELECT * FROM coffee_sales", conn)
conn.close()

# Convert datetime column to pandas datetime
df['datetime'] = pd.to_datetime(df['datetime'])
df['date_only'] = df['datetime'].dt.date  # Python date objects for Streamlit filters

# ----------------------------
# Sidebar Filters
# ----------------------------
st.sidebar.header("Filters")

# Date filter
min_date = df['date_only'].min()
max_date = df['date_only'].max()
start_date = st.sidebar.date_input("Start Date", min_date)
end_date = st.sidebar.date_input("End Date", max_date)

# Coffee product filter
coffee_products = df['coffee_name'].unique().tolist()
selected_coffee = st.sidebar.multiselect(
    "Select Coffee Product(s)",
    coffee_products,
    default=coffee_products
)

# Apply filters using Python date comparison
df_filtered = df[
    (df['date_only'] >= start_date) &
    (df['date_only'] <= end_date) &
    (df['coffee_name'].isin(selected_coffee))
]

# ----------------------------
# Key Metrics
# ----------------------------
total_revenue = df_filtered['money'].sum()
average_sale = df_filtered['money'].mean() if not df_filtered.empty else 0
total_transactions = df_filtered.shape[0]

col1, col2, col3 = st.columns(3)
col1.metric("Total Revenue ($)", f"{total_revenue:,.2f}")
col2.metric("Average Sale ($)", f"{average_sale:,.2f}")
col3.metric("Total Transactions", f"{total_transactions}")

# ----------------------------
# Revenue by Coffee Product
# ----------------------------
st.subheader("Revenue by Coffee Product")
revenue_by_coffee = df_filtered.groupby('coffee_name')['money'].sum().sort_values(ascending=False)

fig1, ax1 = plt.subplots(figsize=(10,6))
revenue_by_coffee.plot(kind='bar', color='sienna', ax=ax1)
ax1.set_ylabel("Revenue ($)")
ax1.set_xlabel("Coffee Name")
ax1.set_title("Revenue by Coffee Product")
plt.xticks(rotation=45)
st.pyplot(fig1)

# ----------------------------
# Daily Revenue Trend
# ----------------------------
st.subheader("Daily Revenue Trend")
daily_revenue = df_filtered.groupby('date_only')['money'].sum()

fig2, ax2 = plt.subplots(figsize=(10,6))
daily_revenue.plot(kind='line', marker='o', color='green', ax=ax2)
ax2.set_ylabel("Revenue ($)")
ax2.set_xlabel("Date")
ax2.set_title("Daily Revenue Trend")
plt.xticks(rotation=45)
st.pyplot(fig2)

# ----------------------------
# Payment Method Distribution
# ----------------------------
st.subheader("Payment Method Distribution")
payment_counts = df_filtered['cash_type'].value_counts()

fig3, ax3 = plt.subplots(figsize=(6,6))
payment_counts.plot(kind='pie', autopct='%1.1f%%', startangle=90,
                    colors=['#ff9999','#66b3ff','#99ff99'], ax=ax3)
ax3.set_ylabel("")
ax3.set_title("Payment Method Distribution")
st.pyplot(fig3)

# ----------------------------
# Download Filtered Data
# ----------------------------
st.subheader("Download Filtered Data")
csv = df_filtered.to_csv(index=False)
st.download_button(
    label="Download CSV",
    data=csv,
    file_name="coffee_sales_filtered.csv",
    mime="text/csv"
)

# ----------------------------
# Dynamic Business Insights
# ----------------------------
st.subheader("📊 Business Insights")
if not df_filtered.empty:
    most_profitable_coffee = revenue_by_coffee.idxmax()
    peak_day = daily_revenue.idxmax()
    peak_revenue = daily_revenue.max()
    dominant_payment = payment_counts.idxmax()

    st.write(f"- Most profitable coffee product: **{most_profitable_coffee}**")
    st.write(f"- Peak revenue day: **{peak_day}** with **${peak_revenue:,.2f}** in sales")
    st.write(f"- Most used payment method: **{dominant_payment}**")
else:
    st.write("No data available for selected filters.")

# ----------------------------
# Show Raw Data Option
# ----------------------------
if st.checkbox("Show Raw Data"):
    st.dataframe(df_filtered)

