-- ============================================================
-- SALES ANALYTICS – ANALYTICAL QUERIES
-- ============================================================
-- These queries run against the star-schema defined in
-- 01_create_schema.sql. Each query answers a key business
-- question and can be used directly for Power BI datasets.
-- ============================================================

USE sales_analytics;


-- ============================================================
-- 1. TOTAL REVENUE BY MARKET
-- Business Question: Which markets generate the highest revenue?
-- ============================================================
SELECT
    m.market_name,
    m.country,
    SUM(t.sales_amount)                       AS total_revenue,
    SUM(t.sales_qty)                          AS total_quantity,
    SUM(t.profit)                             AS total_profit,
    ROUND(SUM(t.profit) / NULLIF(SUM(t.sales_amount), 0) * 100, 2) AS profit_margin_pct
FROM fact_transactions t
JOIN dim_markets m ON t.market_code = m.market_code
GROUP BY m.market_name, m.country
ORDER BY total_revenue DESC;


-- ============================================================
-- 2. MONTHLY REVENUE TREND
-- Business Question: What are the monthly sales trends?
-- ============================================================
SELECT
    d.year,
    d.month,
    d.month_name,
    SUM(t.sales_amount)   AS monthly_revenue,
    SUM(t.sales_qty)      AS monthly_quantity,
    COUNT(DISTINCT t.order_id) AS order_count
FROM fact_transactions t
JOIN dim_date d ON t.order_date = d.date_key
GROUP BY d.year, d.month, d.month_name
ORDER BY d.year, d.month;


-- ============================================================
-- 3. TOP 20 SELLING PRODUCTS
-- Business Question: What are the top-performing products?
-- ============================================================
SELECT
    p.product_code,
    p.product_name,
    p.category,
    SUM(t.sales_amount)   AS total_revenue,
    SUM(t.sales_qty)      AS total_quantity,
    SUM(t.profit)         AS total_profit,
    ROUND(SUM(t.profit) / NULLIF(SUM(t.sales_amount), 0) * 100, 2) AS margin_pct
FROM fact_transactions t
JOIN dim_products p ON t.product_code = p.product_code
GROUP BY p.product_code, p.product_name, p.category
ORDER BY total_revenue DESC
LIMIT 20;


-- ============================================================
-- 4. TOP 20 CUSTOMERS BY REVENUE
-- Business Question: Who are the most valuable customers?
-- ============================================================
SELECT
    c.customer_code,
    c.customer_name,
    c.customer_type,
    c.region,
    SUM(t.sales_amount)        AS lifetime_revenue,
    SUM(t.sales_qty)           AS lifetime_quantity,
    COUNT(DISTINCT t.order_id) AS total_orders,
    ROUND(SUM(t.sales_amount) / COUNT(DISTINCT t.order_id), 2) AS avg_order_value
FROM fact_transactions t
JOIN dim_customers c ON t.customer_code = c.customer_code
GROUP BY c.customer_code, c.customer_name, c.customer_type, c.region
ORDER BY lifetime_revenue DESC
LIMIT 20;


-- ============================================================
-- 5. SALES QUANTITY BY REGION
-- Business Question: How does sales volume compare across regions?
-- ============================================================
SELECT
    c.region,
    SUM(t.sales_qty)           AS total_quantity,
    SUM(t.sales_amount)        AS total_revenue,
    COUNT(DISTINCT t.customer_code) AS unique_customers,
    COUNT(DISTINCT t.order_id) AS total_orders
FROM fact_transactions t
JOIN dim_customers c ON t.customer_code = c.customer_code
GROUP BY c.region
ORDER BY total_revenue DESC;


-- ============================================================
-- 6. PROFIT MARGIN BY PRODUCT CATEGORY
-- Business Question: Which categories are the most profitable?
-- ============================================================
SELECT
    p.category,
    SUM(t.sales_amount)       AS total_revenue,
    SUM(t.cost_amount)        AS total_cost,
    SUM(t.profit)             AS total_profit,
    ROUND(SUM(t.profit) / NULLIF(SUM(t.sales_amount), 0) * 100, 2) AS profit_margin_pct,
    SUM(t.sales_qty)          AS total_quantity
FROM fact_transactions t
JOIN dim_products p ON t.product_code = p.product_code
GROUP BY p.category
ORDER BY profit_margin_pct DESC;


-- ============================================================
-- 7. YEAR-OVER-YEAR REVENUE GROWTH
-- Business Question: How fast is revenue growing?
-- ============================================================
WITH yearly AS (
    SELECT
        d.year,
        SUM(t.sales_amount) AS annual_revenue
    FROM fact_transactions t
    JOIN dim_date d ON t.order_date = d.date_key
    GROUP BY d.year
)
SELECT
    y.year,
    y.annual_revenue,
    LAG(y.annual_revenue) OVER (ORDER BY y.year) AS prev_year_revenue,
    ROUND(
        (y.annual_revenue - LAG(y.annual_revenue) OVER (ORDER BY y.year))
        / NULLIF(LAG(y.annual_revenue) OVER (ORDER BY y.year), 0) * 100,
        2
    ) AS yoy_growth_pct
FROM yearly y
ORDER BY y.year;


-- ============================================================
-- 8. QUARTERLY PERFORMANCE COMPARISON
-- Business Question: How do quarters compare across years?
-- ============================================================
SELECT
    d.year,
    d.quarter,
    SUM(t.sales_amount)        AS quarterly_revenue,
    SUM(t.sales_qty)           AS quarterly_quantity,
    COUNT(DISTINCT t.order_id) AS quarterly_orders
FROM fact_transactions t
JOIN dim_date d ON t.order_date = d.date_key
GROUP BY d.year, d.quarter
ORDER BY d.year, d.quarter;


-- ============================================================
-- 9. CUSTOMER SEGMENTATION SUMMARY
-- Business Question: Revenue breakdown by customer segment
-- ============================================================
SELECT
    c.customer_type                             AS segment,
    COUNT(DISTINCT c.customer_code)             AS customer_count,
    SUM(t.sales_amount)                         AS segment_revenue,
    ROUND(SUM(t.sales_amount) / COUNT(DISTINCT t.order_id), 2) AS avg_order_value,
    SUM(t.profit)                               AS segment_profit
FROM fact_transactions t
JOIN dim_customers c ON t.customer_code = c.customer_code
GROUP BY c.customer_type
ORDER BY segment_revenue DESC;


-- ============================================================
-- 10. UNDERPERFORMING MARKETS
-- Business Question: Which markets are underperforming?
-- ============================================================
SELECT
    m.market_name,
    m.country,
    SUM(t.sales_amount) AS total_revenue,
    SUM(t.profit)       AS total_profit,
    ROUND(SUM(t.profit) / NULLIF(SUM(t.sales_amount), 0) * 100, 2) AS margin_pct
FROM fact_transactions t
JOIN dim_markets m ON t.market_code = m.market_code
GROUP BY m.market_name, m.country
HAVING SUM(t.profit) / NULLIF(SUM(t.sales_amount), 0) < 0.15
ORDER BY margin_pct ASC;
