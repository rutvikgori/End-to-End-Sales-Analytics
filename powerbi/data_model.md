# Data Model – Star Schema

## Overview

The data model follows a **star schema** design with one central fact table
(`fact_transactions`) surrounded by four dimension tables.

---

## Entity-Relationship Diagram

```
┌──────────────────┐
│   dim_customers  │
│──────────────────│
│ PK customer_code │───┐
│    customer_name │   │
│    customer_type │   │
│    region        │   │
│    signup_date   │   │
└──────────────────┘   │
                       │
┌──────────────────┐   │    ┌─────────────────────────┐
│   dim_products   │   │    │   fact_transactions      │
│──────────────────│   │    │─────────────────────────│
│ PK product_code  │───┼───>│ PK order_id             │
│    product_name  │   │    │ FK product_code          │
│    category      │   ├───>│ FK customer_code         │
│    cost_price    │   │    │ FK market_code           │
│    selling_price │   │    │ FK order_date             │
└──────────────────┘   │    │    sales_qty             │
                       │    │    sales_amount          │
┌──────────────────┐   │    │    cost_amount           │
│   dim_markets    │   │    │    profit                │
│──────────────────│   │    │    currency              │
│ PK market_code   │───┘    └─────────────────────────┘
│    market_name   │                  ▲
│    country       │                  │
└──────────────────┘        ┌─────────┘
                            │
                   ┌──────────────────┐
                   │    dim_date      │
                   │──────────────────│
                   │ PK date_key     │
                   │    year         │
                   │    month        │
                   │    month_name   │
                   │    quarter      │
                   │    day_of_week  │
                   │    is_weekend   │
                   └──────────────────┘
```

---

## Relationships (Power BI)

| From Table          | From Column     | To Table           | To Column       | Cardinality | Cross-Filter |
|---------------------|-----------------|--------------------|-----------------|-------------|--------------|
| fact_transactions   | product_code    | dim_products       | product_code    | Many → One  | Single       |
| fact_transactions   | customer_code   | dim_customers      | customer_code   | Many → One  | Single       |
| fact_transactions   | market_code     | dim_markets        | market_code     | Many → One  | Single       |
| fact_transactions   | order_date      | dim_date           | date_key        | Many → One  | Single       |

---

## Power BI Setup Instructions

1. **Get Data → Text/CSV** – import all five CSVs from `data/`.
2. Rename queries to match the table names above.
3. Set column data types in Power Query Editor.
4. Mark `dim_date` as the **Date Table** (`date_key` column).
5. Create the four relationships shown above.
6. Enter the DAX measures from `dax_measures.md`.
