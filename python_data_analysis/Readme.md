# ☕ Coffee Shop Interactive Dashboard

This is a **Python-based interactive dashboard** for analyzing coffee shop sales data.  
It allows you to explore sales metrics, visualize trends, and download filtered data. This project is designed as a portfolio-ready demonstration of **Python, Pandas, SQLite, and Streamlit** skills.

---

## 🗂 Project Structure


---

## ⚙️ Features

- **Interactive date filter:** View sales between selected start and end dates.
- **Product filter:** Select one or multiple coffee products.
- **Key metrics:** Total revenue, total transactions, and average sale.
- **Revenue charts:**  
  - Revenue by coffee product  
  - Daily revenue trends  
  - Payment method distribution (Card vs Cash)
- **Raw data table:** Optional display of filtered data.
- **Download:** Export filtered data as CSV for further analysis.

---

## 🛠 Technologies Used

- **Python 3.14**
- **Pandas** for data manipulation
- **SQLite** for storing and querying sales data
- **Streamlit** for interactive dashboard
- **Matplotlib** for visualizations

---

## 🚀 How to Run

1. **Clone the repository**:

```bash
git clone https://github.com/YOUR_GITHUB_USERNAME/python_data_analysis.git
cd python_data_analysis
Install dependencies:

pip install pandas streamlit matplotlib


Load data into SQLite:

python load_data_to_sqlite.py


Run the Streamlit dashboard:

python -m streamlit run coffee_shop_dashboard.py


The dashboard will open in your default web browser.

Use the sidebar to filter dates and coffee products.

Interact with charts and metrics in real-time.