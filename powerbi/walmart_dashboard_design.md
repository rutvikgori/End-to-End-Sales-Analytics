# Walmart Sales Analytics – Dashboard Design

## 4-Page Dashboard Blueprint

---

## Page 1: Executive Overview

| Visual | Type | Config |
|--------|------|--------|
| **Total Sales** | Card (123) | Measure: `Total Sales` |
| **Total Stores** | Card (123) | Measure: `Total Stores` |
| **Avg Weekly Sales** | Card (123) | Measure: `Average Weekly Sales` |
| **Peak Weekly Sales** | Card (123) | Measure: `Peak Weekly Sales` |
| **Weekly Sales Trend** | Line Chart | X: `Date`, Y: `Total Sales`, Legend: `Year` |
| **Sales by Season** | Donut Chart | Legend: `Season`, Values: `Total Sales` |
| **YoY Growth** | Clustered Column | X: `Year`, Y: `Total Sales` |
| **Slicer – Year** | Slicer | Field: `Year` |
| **Slicer – Season** | Slicer | Field: `Season` |

---

## Page 2: Store Performance

| Visual | Type | Config |
|--------|------|--------|
| **Top 10 Stores** | Horizontal Bar | Y: `Store`, X: `Total Sales`, Top N = 10 |
| **Store Sales Heatmap** | Matrix | Rows: `Store`, Columns: `Year`, Values: `Total Sales` |
| **Store Contribution %** | Donut Chart | Legend: `Store`, Values: `Sales Contribution %` |
| **Sales Tier Breakdown** | Stacked Bar | X: `Sales_Tier`, Y: `Total Weeks` |
| **Slicer – Store** | Slicer | Field: `Store` |

---

## Page 3: Holiday & Seasonal Analysis

| Visual | Type | Config |
|--------|------|--------|
| **Holiday Sales Lift %** | Card (123) | Measure: `Holiday Sales Lift %` |
| **Holiday vs Regular** | Clustered Column | X: `Holiday_Name`, Y: `Average Weekly Sales` |
| **Seasonal Box Plot** | Clustered Column | X: `Season`, Y: `Total Sales`, grouped by `Year` |
| **Holiday Sales by Store** | Horizontal Bar | Y: `Store`, X: `Holiday Sales` |
| **Monthly Sales Heatmap** | Matrix | Rows: `Month_Name`, Columns: `Year`, Values: `Total Sales` |
| **Slicer – Holiday** | Slicer | Field: `Holiday_Name` |

---

## Page 4: Economic Impact

| Visual | Type | Config |
|--------|------|--------|
| **Avg CPI** | Card (123) | Measure: `Avg CPI` |
| **Avg Unemployment** | Card (123) | Measure: `Avg Unemployment` |
| **Avg Fuel Price** | Card (123) | Measure: `Avg Fuel Price` |
| **Temperature vs Sales** | Scatter Plot | X: `Avg Temperature`, Y: `Total Sales`, Color: `Season` |
| **Unemployment vs Sales** | Scatter Plot | X: `Avg Unemployment`, Y: `Total Sales` |
| **CPI Trend** | Line Chart | X: `Date`, Y: `Avg CPI` |
| **Sales by Temp Band** | Bar Chart | X: `Temp_Band`, Y: `Total Sales` |
| **Fuel Price Impact** | Combo (Line + Column) | Column: `Total Sales`, Line: `Avg Fuel Price`, X: `Date` |
| **Slicer – Temp Band** | Slicer | Field: `Temp_Band` |

---

## Theme
- **Primary:** #2196F3 (Blue)
- **Accent:** #FF9800 (Orange), #4CAF50 (Green), #E91E63 (Pink)
- **Background:** #F5F5F5 (Light Grey)
- **Font:** Segoe UI
