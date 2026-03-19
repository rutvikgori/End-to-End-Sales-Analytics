-- ============================================================
-- Walmart Sales Analytics – Database Schema
-- ============================================================
-- Creates tables to store the Walmart weekly sales data
-- with economic indicators for analytical queries.
-- ============================================================

-- ── Fact Table: Weekly Store Sales ──────────────────────────
CREATE TABLE IF NOT EXISTS walmart_sales (
    id              INT AUTO_INCREMENT PRIMARY KEY,
    store           INT           NOT NULL,
    sale_date       DATE          NOT NULL,
    weekly_sales    DECIMAL(12,2) NOT NULL,
    holiday_flag    TINYINT       NOT NULL DEFAULT 0,  -- 1 = Holiday, 0 = Regular
    temperature     DECIMAL(5,2),
    fuel_price      DECIMAL(5,3),
    cpi             DECIMAL(10,7),
    unemployment    DECIMAL(5,3),
    -- Calculated columns
    year            INT,
    month           INT,
    quarter         INT,
    season          VARCHAR(10),
    holiday_name    VARCHAR(20),
    sales_tier      VARCHAR(10),

    INDEX idx_store       (store),
    INDEX idx_date        (sale_date),
    INDEX idx_year        (year),
    INDEX idx_holiday     (holiday_flag),
    INDEX idx_store_date  (store, sale_date)
);

-- ── Dimension: Store Lookup ─────────────────────────────────
-- (Extend with real store metadata if available)
CREATE TABLE IF NOT EXISTS dim_store (
    store_id        INT PRIMARY KEY,
    store_name      VARCHAR(50),
    region          VARCHAR(30),
    store_type      CHAR(1),         -- A, B, C
    store_size      INT              -- sq ft
);

-- ── Dimension: Date ─────────────────────────────────────────
CREATE TABLE IF NOT EXISTS dim_date (
    date_key        DATE PRIMARY KEY,
    year            INT,
    month           INT,
    month_name      VARCHAR(15),
    quarter         INT,
    week_number     INT,
    day_of_year     INT,
    season          VARCHAR(10),
    is_holiday      TINYINT DEFAULT 0
);
