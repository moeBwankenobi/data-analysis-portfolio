-- ============================================================
-- Coffee Shop Sales Analysis (SQL Version)
-- Author: Brandon Moe
-- Purpose: Mirror Python analysis
-- ============================================================

-- =============================
-- 1. Total Revenue and Total Transactions
-- =============================
SELECT COUNT(*) AS total_transactions,
       ROUND(SUM(money), 2) AS total_revenue,
       ROUND(AVG(money), 2) AS average_sale
FROM coffee_sales;


-- =============================
-- 2. Revenue by Coffee Product
-- =============================
SELECT coffee_name,
       ROUND(SUM(money), 2) AS revenue
FROM coffee_sales
GROUP BY coffee_name
ORDER BY revenue DESC;


-- =============================
-- 3. Daily Revenue Trend
-- =============================
-- Extract date only and sum revenue per day
SELECT DATE(datetime) AS sale_date,
       ROUND(SUM(money), 2) AS daily_revenue
FROM coffee_sales
GROUP BY sale_date
ORDER BY sale_date;


-- =============================
-- 4. Payment Method Analysis
-- =============================
SELECT cash_type AS payment_method,
       COUNT(*) AS transactions,
       ROUND(SUM(money), 2) AS total_revenue
FROM coffee_sales
GROUP BY cash_type;
