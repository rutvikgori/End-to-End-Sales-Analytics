-- ============================================================
-- Walmart Sales Analytics – Analytical Queries
-- ============================================================
-- 10 business-critical queries for Walmart weekly sales data.
-- ============================================================

-- ─────────────────────────────────────────────────────────────
-- Q1: Top 10 Highest-Performing Stores by Total Revenue
-- ─────────────────────────────────────────────────────────────
SELECT
    store,
    SUM(weekly_sales)                       AS total_revenue,
    AVG(weekly_sales)                       AS avg_weekly_sales,
    ROUND(STDDEV(weekly_sales), 2)          AS sales_volatility,
    COUNT(*)                                AS weeks_tracked
FROM walmart_sales
GROUP BY store
ORDER BY total_revenue DESC
LIMIT 10;

-- ─────────────────────────────────────────────────────────────
-- Q2: Holiday vs Non-Holiday Sales Comparison
-- ─────────────────────────────────────────────────────────────
SELECT
    CASE WHEN holiday_flag = 1 THEN 'Holiday Week' ELSE 'Regular Week' END AS week_type,
    COUNT(*)                                AS total_weeks,
    ROUND(AVG(weekly_sales), 2)             AS avg_sales,
    ROUND(SUM(weekly_sales), 2)             AS total_sales,
    ROUND(MAX(weekly_sales), 2)             AS peak_sales,
    ROUND(
        (AVG(CASE WHEN holiday_flag = 1 THEN weekly_sales END) -
         AVG(CASE WHEN holiday_flag = 0 THEN weekly_sales END))
        / AVG(CASE WHEN holiday_flag = 0 THEN weekly_sales END) * 100,
    2) AS holiday_lift_pct
FROM walmart_sales
GROUP BY week_type;

-- ─────────────────────────────────────────────────────────────
-- Q3: Monthly Sales Trend (All Stores Aggregated)
-- ─────────────────────────────────────────────────────────────
SELECT
    year,
    month,
    ROUND(SUM(weekly_sales), 2)             AS total_sales,
    ROUND(AVG(weekly_sales), 2)             AS avg_sales_per_store,
    COUNT(DISTINCT store)                   AS active_stores
FROM walmart_sales
GROUP BY year, month
ORDER BY year, month;

-- ─────────────────────────────────────────────────────────────
-- Q4: Year-over-Year Growth by Store
-- ─────────────────────────────────────────────────────────────
WITH yearly AS (
    SELECT
        store,
        year,
        SUM(weekly_sales) AS annual_sales
    FROM walmart_sales
    GROUP BY store, year
)
SELECT
    a.store,
    a.year                                  AS current_year,
    a.annual_sales                          AS current_sales,
    b.annual_sales                          AS prev_year_sales,
    ROUND(
        (a.annual_sales - b.annual_sales) / b.annual_sales * 100, 2
    )                                       AS yoy_growth_pct
FROM yearly a
LEFT JOIN yearly b ON a.store = b.store AND a.year = b.year + 1
WHERE b.annual_sales IS NOT NULL
ORDER BY yoy_growth_pct DESC;

-- ─────────────────────────────────────────────────────────────
-- Q5: Seasonal Performance Analysis
-- ─────────────────────────────────────────────────────────────
SELECT
    season,
    COUNT(*)                                AS total_records,
    ROUND(AVG(weekly_sales), 2)             AS avg_sales,
    ROUND(SUM(weekly_sales), 2)             AS total_sales,
    ROUND(AVG(temperature), 1)              AS avg_temp,
    ROUND(AVG(fuel_price), 3)               AS avg_fuel
FROM walmart_sales
GROUP BY season
ORDER BY total_sales DESC;

-- ─────────────────────────────────────────────────────────────
-- Q6: Impact of Unemployment on Sales
-- ─────────────────────────────────────────────────────────────
SELECT
    CASE
        WHEN unemployment < 6  THEN 'Low (<6%)'
        WHEN unemployment < 8  THEN 'Medium (6-8%)'
        ELSE 'High (>8%)'
    END                                     AS unemployment_bracket,
    COUNT(*)                                AS observations,
    ROUND(AVG(weekly_sales), 2)             AS avg_sales,
    ROUND(AVG(cpi), 2)                      AS avg_cpi,
    ROUND(AVG(fuel_price), 3)               AS avg_fuel
FROM walmart_sales
GROUP BY unemployment_bracket
ORDER BY avg_sales DESC;

-- ─────────────────────────────────────────────────────────────
-- Q7: Best and Worst Sales Weeks (All Time)
-- ─────────────────────────────────────────────────────────────
(
    SELECT 'Best Week' AS label, store, sale_date, weekly_sales, holiday_flag
    FROM walmart_sales
    ORDER BY weekly_sales DESC
    LIMIT 5
)
UNION ALL
(
    SELECT 'Worst Week' AS label, store, sale_date, weekly_sales, holiday_flag
    FROM walmart_sales
    ORDER BY weekly_sales ASC
    LIMIT 5
);

-- ─────────────────────────────────────────────────────────────
-- Q8: Temperature Correlation with Sales
-- ─────────────────────────────────────────────────────────────
SELECT
    CASE
        WHEN temperature < 40  THEN 'Cold (<40°F)'
        WHEN temperature < 60  THEN 'Cool (40-60°F)'
        WHEN temperature < 80  THEN 'Warm (60-80°F)'
        ELSE 'Hot (>80°F)'
    END                                     AS temp_band,
    COUNT(*)                                AS weeks,
    ROUND(AVG(weekly_sales), 2)             AS avg_sales,
    ROUND(MIN(weekly_sales), 2)             AS min_sales,
    ROUND(MAX(weekly_sales), 2)             AS max_sales
FROM walmart_sales
GROUP BY temp_band
ORDER BY avg_sales DESC;

-- ─────────────────────────────────────────────────────────────
-- Q9: Quarterly Sales Comparison Across Years
-- ─────────────────────────────────────────────────────────────
SELECT
    year,
    quarter,
    ROUND(SUM(weekly_sales), 2)             AS total_sales,
    ROUND(AVG(weekly_sales), 2)             AS avg_sales,
    ROUND(AVG(cpi), 2)                      AS avg_cpi,
    ROUND(AVG(unemployment), 2)             AS avg_unemp
FROM walmart_sales
GROUP BY year, quarter
ORDER BY year, quarter;

-- ─────────────────────────────────────────────────────────────
-- Q10: Store Sales Consistency (Coefficient of Variation)
-- ─────────────────────────────────────────────────────────────
SELECT
    store,
    ROUND(AVG(weekly_sales), 2)             AS avg_sales,
    ROUND(STDDEV(weekly_sales), 2)          AS std_dev,
    ROUND(STDDEV(weekly_sales) / AVG(weekly_sales) * 100, 2) AS cv_pct,
    CASE
        WHEN STDDEV(weekly_sales) / AVG(weekly_sales) < 0.15 THEN 'Very Consistent'
        WHEN STDDEV(weekly_sales) / AVG(weekly_sales) < 0.25 THEN 'Consistent'
        ELSE 'Volatile'
    END                                     AS consistency_rating
FROM walmart_sales
GROUP BY store
ORDER BY cv_pct ASC;
