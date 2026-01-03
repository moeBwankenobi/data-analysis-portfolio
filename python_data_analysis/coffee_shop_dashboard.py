# coffee_shop_dashboard.py
import os
import pandas as pd
import sqlite3
import streamlit as st
import matplotlib.pyplot as plt

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(BASE_DIR, "coffee_sales.db")

# Check if database exists
if not os.path.exists(DB_PATH):
    st.error(f"Database not found: {DB_PATH}. Run load_data_to_sqlite.py first.")
    st.stop()

# Load data from SQLite
try:
    conn = sqlite3.connect(DB_PATH)
    df = pd.read_sql_query("SELECT * FROM coffee_sales", conn)
    conn.close()
except Exception as e:
    st.error(f"Error loading database: {e}")
    st.stop()

# Convert datetime
df['datetime'] = pd.to_datetime(df['datetime'])
df['date_only'] = df['datetime'].dt.date

# --- FIX: Ensure numeric columns ---
df['card'] = pd.to_numeric(df['card'], errors='coerce').fillna(0)
df['money'] = pd.to_numeric(df['money'], errors='coerce').fillna(0)

# --- Streamlit UI ---
st.title("☕ Coffee Shop Interactive Dashboard")
st.markdown("Filter by date and coffee product to explore sales metrics and trends.")

# Sidebar filters
start_date = st.sidebar.date_input("Start Date", df['date_only'].min())
end_date = st.sidebar.date_input("End Date", df['date_only'].max())
coffee_products = st.sidebar.multiselect(
    "Select Coffee Product(s)",
    options=df['coffee_name'].unique(),
    default=list(df['coffee_name'].unique())
)

# Filter data
filtered_df = df[
    (df['date_only'] >= start_date) &
    (df['date_only'] <= end_date) &
    (df['coffee_name'].isin(coffee_products))
]

# Metrics
st.subheader("Key Metrics")
total_revenue = (filtered_df['card'] + filtered_df['money']).sum()
total_transactions = len(filtered_df)
average_sale = total_revenue / total_transactions if total_transactions else 0

st.metric("Total Revenue", f"${total_revenue:,.2f}")
st.metric("Total Transactions", total_transactions)
st.metric("Average Sale", f"${average_sale:,.2f}")

# Revenue by coffee product
st.subheader("Revenue by Coffee Product")
revenue_by_product = filtered_df.groupby('coffee_name')[['card','money']].sum().sum(axis=1)
fig, ax = plt.subplots()
revenue_by_product.plot(kind='bar', ax=ax, color='sienna')
ax.set_ylabel("Revenue ($)")
ax.set_xlabel("Coffee Product")
ax.set_title("Revenue by Coffee Product")
st.pyplot(fig)

# Daily revenue trend
st.subheader("Daily Revenue Trend")
daily_revenue = filtered_df.groupby('date_only')[['card','money']].sum().sum(axis=1)
fig2, ax2 = plt.subplots()
daily_revenue.plot(kind='line', ax=ax2, marker='o')
ax2.set_ylabel("Revenue ($)")
ax2.set_xlabel("Date")
ax2.set_title("Daily Revenue Trend")
st.pyplot(fig2)

# Payment method distribution
st.subheader("Payment Method Distribution")
payment_summary = {'Card': filtered_df['card'].sum(), 'Cash': filtered_df['money'].sum()}
fig3, ax3 = plt.subplots()
ax3.pie(payment_summary.values(), labels=payment_summary.keys(), autopct='%1.1f%%', startangle=90)
ax3.set_title("Payment Method Distribution")
st.pyplot(fig3)

# Show raw data
if st.checkbox("Show Raw Data"):
    st.dataframe(filtered_df)

# Download filtered data
csv = filtered_df.to_csv(index=False).encode('utf-8')
st.download_button(
    label="Download Filtered Data as CSV",
    data=csv,
    file_name="filtered_coffee_sales.csv",
    mime='text/csv'
)
