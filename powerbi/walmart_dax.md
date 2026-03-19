# Walmart Sales Analytics – DAX Measures

> Copy-paste each formula into Power BI: **Report View → New Measure**.

---

## 1 · Core KPIs

```dax
Total Sales = SUM(Walmart_Sales[Weekly_Sales])
```

```dax
Average Weekly Sales = AVERAGE(Walmart_Sales[Weekly_Sales])
```

```dax
Total Weeks = COUNTROWS(Walmart_Sales)
```

```dax
Total Stores = DISTINCTCOUNT(Walmart_Sales[Store])
```

```dax
Peak Weekly Sales = MAX(Walmart_Sales[Weekly_Sales])
```

---

## 2 · Holiday Analysis

```dax
Holiday Sales = CALCULATE([Total Sales], Walmart_Sales[Holiday_Flag] = 1)
```

```dax
Non-Holiday Sales = CALCULATE([Total Sales], Walmart_Sales[Holiday_Flag] = 0)
```

```dax
Holiday Avg Sales = CALCULATE([Average Weekly Sales], Walmart_Sales[Holiday_Flag] = 1)
```

```dax
Non-Holiday Avg Sales = CALCULATE([Average Weekly Sales], Walmart_Sales[Holiday_Flag] = 0)
```

```dax
Holiday Sales Lift % =
VAR HolidayAvg = [Holiday Avg Sales]
VAR RegularAvg = [Non-Holiday Avg Sales]
RETURN
    DIVIDE(HolidayAvg - RegularAvg, RegularAvg, 0) * 100
```

---

## 3 · Time Intelligence

```dax
Sales YTD = TOTALYTD([Total Sales], Walmart_Sales[Date])
```

```dax
Sales Previous Year =
CALCULATE(
    [Total Sales],
    SAMEPERIODLASTYEAR(Walmart_Sales[Date])
)
```

```dax
YoY Growth % =
VAR CurrentSales = [Total Sales]
VAR PrevSales = [Sales Previous Year]
RETURN
    DIVIDE(CurrentSales - PrevSales, PrevSales, 0) * 100
```

```dax
Sales MoM Change % =
VAR CurrentMonth = [Total Sales]
VAR PrevMonth = CALCULATE([Total Sales], DATEADD(Walmart_Sales[Date], -1, MONTH))
RETURN
    DIVIDE(CurrentMonth - PrevMonth, PrevMonth, 0) * 100
```

---

## 4 · Economic Indicators

```dax
Avg Temperature = AVERAGE(Walmart_Sales[Temperature])
```

```dax
Avg Fuel Price = AVERAGE(Walmart_Sales[Fuel_Price])
```

```dax
Avg CPI = AVERAGE(Walmart_Sales[CPI])
```

```dax
Avg Unemployment = AVERAGE(Walmart_Sales[Unemployment])
```

---

## 5 · Store Rankings

```dax
Store Rank by Sales =
RANKX(
    ALL(Walmart_Sales[Store]),
    [Total Sales],
    ,
    DESC,
    Dense
)
```

```dax
Sales Contribution % =
DIVIDE(
    [Total Sales],
    CALCULATE([Total Sales], ALL(Walmart_Sales[Store])),
    0
) * 100
```

---

## 6 · Conditional Formatting Helpers

```dax
YoY Color =
IF([YoY Growth %] > 0, "#4CAF50", "#E91E63")
```

```dax
Holiday Flag Label =
IF(SELECTEDVALUE(Walmart_Sales[Holiday_Flag]) = 1, "Holiday 🎉", "Regular")
```
