# DAX Measures – Sales Analytics Dashboard

> All measures are created in the `fact_transactions` table context inside Power BI Desktop.

---

## Core KPIs

```dax
Total Revenue =
SUM( fact_transactions[sales_amount] )
```

```dax
Total Sales Quantity =
SUM( fact_transactions[sales_qty] )
```

```dax
Total Orders =
DISTINCTCOUNT( fact_transactions[order_id] )
```

```dax
Total Customers =
DISTINCTCOUNT( fact_transactions[customer_code] )
```

```dax
Total Profit =
SUM( fact_transactions[profit] )
```

```dax
Total Cost =
SUM( fact_transactions[cost_amount] )
```

---

## Calculated Ratios

```dax
Average Order Value =
DIVIDE(
    [Total Revenue],
    [Total Orders],
    0
)
```

```dax
Profit Margin % =
DIVIDE(
    [Total Profit],
    [Total Revenue],
    0
) * 100
```

```dax
Average Selling Price =
DIVIDE(
    [Total Revenue],
    [Total Sales Quantity],
    0
)
```

---

## Time Intelligence

```dax
Revenue Previous Month =
CALCULATE(
    [Total Revenue],
    DATEADD( dim_date[date_key], -1, MONTH )
)
```

```dax
Revenue MoM Growth % =
VAR _current  = [Total Revenue]
VAR _previous = [Revenue Previous Month]
RETURN
DIVIDE( _current - _previous, _previous, 0 ) * 100
```

```dax
Revenue Previous Year =
CALCULATE(
    [Total Revenue],
    SAMEPERIODLASTYEAR( dim_date[date_key] )
)
```

```dax
Revenue YoY Growth % =
VAR _current  = [Total Revenue]
VAR _previous = [Revenue Previous Year]
RETURN
DIVIDE( _current - _previous, _previous, 0 ) * 100
```

```dax
Revenue YTD =
TOTALYTD(
    [Total Revenue],
    dim_date[date_key]
)
```

```dax
Revenue QTD =
TOTALQTD(
    [Total Revenue],
    dim_date[date_key]
)
```

---

## Ranking & Segmentation

```dax
Product Revenue Rank =
RANKX(
    ALL( dim_products[product_name] ),
    [Total Revenue], , DESC, DENSE
)
```

```dax
Customer Revenue Rank =
RANKX(
    ALL( dim_customers[customer_name] ),
    [Total Revenue], , DESC, DENSE
)
```

```dax
Market Revenue Rank =
RANKX(
    ALL( dim_markets[market_name] ),
    [Total Revenue], , DESC, DENSE
)
```

---

## Conditional Formatting Helpers

```dax
Margin Color =
IF(
    [Profit Margin %] >= 50, "#22C55E",
    IF( [Profit Margin %] >= 30, "#F59E0B", "#EF4444" )
)
```

```dax
Growth Indicator =
IF(
    [Revenue YoY Growth %] > 0, "▲",
    IF( [Revenue YoY Growth %] < 0, "▼", "–" )
)
```
