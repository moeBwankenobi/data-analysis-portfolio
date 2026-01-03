# ============================================================
# Coffee Shop Interactive Dashboard
# ============================================================

import streamlit as st
import pandas as pd
import sqlite3
import matplotlib.pyplot as plt

# ----------------------------
# Dashboard Title
# ----------------------------
st.title("☕ Coffee Shop Sales Dashboard")
st.write("Interactive dashboard showing sales metrics, trends, and insights.")

# ----------------------------
# Connect to Database
# ----------------------------
conn = sqlite3.connect("coffee_sales.db")
df = pd.read_sql_query("SELECT * FROM coffee_sales", conn)

# Close connection (we loaded data into df)
conn.close()

# ----------------------------
# Key Metrics
# ----------------------------
total_revenue = df['money'].sum()
average_sale = df['money'].mean()
total_transactions = df.shape[0]

col1, col2, col3 = st.columns(3)
col1.metric("Total Revenue ($)", f"{total_revenue:,.2f}")
col2.metric("Average Sale ($)", f"{average_sale:,.2f}")
col3.metric("Total Transactions", f"{total_transactions}")

# ----------------------------
# Revenue by Coffee Product
# ----------------------------
st.subheader("Revenue by Coffee Product")
revenue_by_coffee = df.groupby('coffee_name')['money'].sum().sort_values(ascending=False)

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
df['date_only'] = pd.to_datetime(df['datetime']).dt.date
daily_revenue = df.groupby('date_only')['money'].sum()

fig2, ax2 = plt.subplots(figsize=(10,6))
daily_revenue.plot(kind='line', marker='o', color='green', ax=ax2)
ax2.set_ylabel("Revenue ($)")
ax2.set_xlabel("Date")
ax2.set_title("Daily Revenue Trend")
plt.xticks(rotation=45)
st.pyplot(fig2)

# ----------------------------
# Payment Method Analysis
# ----------------------------
st.subheader("Payment Method Distribution")
payment_counts = df['cash_type'].value_counts()

fig3, ax3 = plt.subplots(figsize=(6,6))
payment_counts.plot(kind='pie', autopct='%1.1f%%', startangle=90, colors=['#ff9999','#66b3ff','#99ff99'], ax=ax3)
ax3.set_ylabel("")
ax3.set_title("Payment Method Distribution")
st.pyplot(fig3)

# ----------------------------
# Insights Section
# ----------------------------
st.subheader("📊 Business Insights")
st.write("""
- The most popular coffee product by revenue: **{}**  
- Payment method distribution shows **card payments dominate**  
- Peak revenue days can be identified in the daily revenue trend chart  
""".format(revenue_by_coffee.idxmax()))
