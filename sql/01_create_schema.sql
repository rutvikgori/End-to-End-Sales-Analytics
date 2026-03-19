-- ============================================================
-- SALES ANALYTICS DATABASE – SCHEMA CREATION
-- Author : Data Analytics Team
-- Created: 2026-03-12
-- Engine : Microsoft SQL Server / MySQL / PostgreSQL
-- ============================================================

-- ===================  DATABASE  ============================
CREATE DATABASE IF NOT EXISTS sales_analytics;
USE sales_analytics;

-- ===================  DIMENSION TABLES  ====================

-- -------- dim_customers --------
CREATE TABLE dim_customers (
    customer_code   VARCHAR(20)  PRIMARY KEY,
    customer_name   VARCHAR(120) NOT NULL,
    customer_type   VARCHAR(30)  NOT NULL,        -- 'B2B','B2C','Enterprise','Wholesale'
    region          VARCHAR(50)  NOT NULL,
    signup_date     DATE         NOT NULL
);

-- -------- dim_products --------
CREATE TABLE dim_products (
    product_code    VARCHAR(20)  PRIMARY KEY,
    product_name    VARCHAR(150) NOT NULL,
    category        VARCHAR(60)  NOT NULL,
    cost_price      DECIMAL(12,2) NOT NULL,
    selling_price   DECIMAL(12,2) NOT NULL
);

-- -------- dim_markets --------
CREATE TABLE dim_markets (
    market_code     VARCHAR(20)  PRIMARY KEY,
    market_name     VARCHAR(100) NOT NULL,
    country         VARCHAR(80)  NOT NULL
);

-- -------- dim_date --------
CREATE TABLE dim_date (
    date_key        DATE         PRIMARY KEY,
    year            INT          NOT NULL,
    month           INT          NOT NULL,
    month_name      VARCHAR(15)  NOT NULL,
    quarter         VARCHAR(5)   NOT NULL,
    day_of_week     VARCHAR(15)  NOT NULL,
    is_weekend      TINYINT      NOT NULL DEFAULT 0
);

-- ===================  FACT TABLE  ==========================

CREATE TABLE fact_transactions (
    order_id        VARCHAR(25)  PRIMARY KEY,
    product_code    VARCHAR(20)  NOT NULL,
    customer_code   VARCHAR(20)  NOT NULL,
    market_code     VARCHAR(20)  NOT NULL,
    order_date      DATE         NOT NULL,
    sales_qty       INT          NOT NULL,
    sales_amount    DECIMAL(14,2) NOT NULL,
    cost_amount     DECIMAL(14,2) NOT NULL,
    profit          DECIMAL(14,2) NOT NULL,
    currency        VARCHAR(5)   NOT NULL DEFAULT 'USD',

    CONSTRAINT fk_product  FOREIGN KEY (product_code)  REFERENCES dim_products(product_code),
    CONSTRAINT fk_customer FOREIGN KEY (customer_code) REFERENCES dim_customers(customer_code),
    CONSTRAINT fk_market   FOREIGN KEY (market_code)   REFERENCES dim_markets(market_code),
    CONSTRAINT fk_date     FOREIGN KEY (order_date)     REFERENCES dim_date(date_key)
);

-- ===================  INDEXES  =============================

CREATE INDEX idx_txn_order_date   ON fact_transactions(order_date);
CREATE INDEX idx_txn_product      ON fact_transactions(product_code);
CREATE INDEX idx_txn_customer     ON fact_transactions(customer_code);
CREATE INDEX idx_txn_market       ON fact_transactions(market_code);
CREATE INDEX idx_customer_region  ON dim_customers(region);
CREATE INDEX idx_product_category ON dim_products(category);

-- ============================================================
-- NOTE: Sample data is generated via Python (generate_data.py)
-- and exported to CSV files in the data/ directory.
-- Use LOAD DATA INFILE or BULK INSERT to populate these tables.
-- ============================================================
