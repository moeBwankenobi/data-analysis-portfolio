# Data Analysis Portfolio

Welcome to my Data Analysis Portfolio! This repository contains two main projects demonstrating my skills in **Python data analysis** and **SQL database analysis**.

## Projects

### 1. Python Data Analysis
- Interactive Coffee Shop Dashboard built with Python and Streamlit.
- Explore sales metrics, payment distribution, and revenue trends.
- **Folder:** `python_data_analysis`

### 2. SQL Data Analysis
- Coffee shop data loaded into SQLite.
- Perform SQL queries to calculate revenue, trends, and insights.
- **Folder:** `sql_data_analysis`

## Skills Highlighted
- Python (pandas, matplotlib, seaborn, Streamlit)
- SQL (SQLite)
- Data cleaning and transformation
- Interactive dashboards
- Business insights

Python Project README.md (python_data_analysis/README.md)
markdown
Copy code
# Python Coffee Shop Dashboard

## Overview
This project demonstrates a **Python-powered interactive dashboard** analyzing coffee shop sales data.

## Features
- Filter sales by **date** and **coffee product**.
- View **total revenue**, **total sales**, and **payment method distribution**.
- Interactive **charts** with Streamlit for quick insights.
- Handles datasets with multiple CSV files.

## Folder Structure
python_data_analysis/
├─ datasets/ # CSV files
├─ visuals/ # Saved chart images
├─ coffee_shop_dashboard.py # Streamlit dashboard
├─ load_data_to_sqlite.py # Script to load CSV to SQLite
└─ README.md

markdown
Copy code

## How to Run
1. Install requirements:

```bash
pip install pandas matplotlib seaborn streamlit sqlite3
Run the dashboard:

bash
Copy code
streamlit run coffee_shop_dashboard.py
Explore the interactive filters and metrics.

Visuals
Daily revenue trends

Revenue by coffee type

Payment method distribution

yaml
Copy code

---

### **SQL Project README.md (`sql_data_analysis/README.md`)**

```markdown
# SQL Coffee Shop Analysis

## Overview
This project uses **SQLite** to analyze coffee shop sales data.

## Features
- Load CSV datasets into SQLite database.
- Run queries to calculate:
  - Total revenue per coffee type
  - Payment method analysis
  - Daily revenue trends
- Export insights to CSV for reporting.

## Folder Structure
sql_data_analysis/
├─ datasets/ # CSV files
├─ visuals/ # Chart images (if any)
├─ load_data_to_sqlite.py
├─ sql_dashboard.py # Python script querying SQLite
└─ README.md

markdown
Copy code

## How to Run
1. Load the data:

```bash
python load_data_to_sqlite.py
Run SQL dashboard:

bash
Copy code
python sql_dashboard.py
Explore SQL queries and exported insights.