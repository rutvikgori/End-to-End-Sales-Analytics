# Walmart Sales Analytics – Data Model

## Schema

Single-table model loaded directly from **walmart_clean.xlsx**.

```
┌─────────────────────────────────────┐
│         Walmart_Sales               │
│─────────────────────────────────────│
│  Store          (INT)               │
│  Date           (DATE)     ← Mark  │
│  Weekly_Sales   (DECIMAL)          │
│  Holiday_Flag   (INT)              │
│  Temperature    (DECIMAL)          │
│  Fuel_Price     (DECIMAL)          │
│  CPI            (DECIMAL)          │
│  Unemployment   (DECIMAL)          │
│  Year           (INT)              │
│  Month          (INT)              │
│  Month_Name     (TEXT)             │
│  Quarter        (INT)              │
│  Season         (TEXT)             │
│  Holiday_Name   (TEXT)             │
│  Sales_Tier     (TEXT)             │
│  Temp_Band      (TEXT)             │
│  Unemployment_Level (TEXT)         │
└─────────────────────────────────────┘
```

## Power BI Setup

1. **Get Data → Excel** → select `data/walmart_clean.xlsx`
2. Select `Walmart_Sales` sheet → **Load**
3. Go to **Model view** → click the `Date` column
4. In the Properties pane, set **Data type** = Date
5. Go to **Table tools** → **Mark as date table** → select `Date` column
6. Create all DAX measures from `walmart_dax.md`

## Column Descriptions

| Column | Role | Use In |
|--------|------|--------|
| Store | Store identifier (1–45) | Y-axis, filter |
| Date | Weekly date | X-axis, time intelligence |
| Weekly_Sales | Revenue per store per week | Values, KPIs |
| Holiday_Flag | 0/1 flag | Filter, segmentation |
| Temperature | °F at the store's region | Scatter plot X-axis |
| Fuel_Price | Regional fuel cost | Economic analysis |
| CPI | Consumer Price Index | Economic correlation |
| Unemployment | Regional unemployment % | Economic analysis |
| Year/Quarter/Month | Time dimensions | Slicer filters |
| Season | Winter/Spring/Summer/Fall | Category grouping |
| Holiday_Name | Super Bowl/Thanksgiving/etc. | Legend, filter |
| Sales_Tier | Low/Medium/High | Conditional color |
| Temp_Band | Cold/Cool/Warm/Hot | Grouping |
