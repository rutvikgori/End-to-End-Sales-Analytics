# Power BI Dashboard Design – Sales Analytics

> **Theme**: Dark corporate blue (`#0F172A` background, `#F8FAFC` text, accent `#3B82F6`).
> Font: Segoe UI / DIN.  All pages include a top navigation bar with logo +
> page title + date slicer.

---

## PAGE 1 – Executive Overview

### Top Row: KPI Cards (4 cards, equal width)

| Card | Measure | Format | Icon |
|------|---------|--------|------|
| Total Revenue | `[Total Revenue]` | $##.##M | 💰 |
| Total Sales Qty | `[Total Sales Quantity]` | ##,###K | 📦 |
| Total Customers | `[Total Customers]` | ### | 👥 |
| Avg Order Value | `[Average Order Value]` | $###.## | 🧾 |

Each card shows **YoY Growth %** as a subtitle with ▲/▼ indicator.

### Middle Row (60/40 split)

| Left 60% | Right 40% |
|-----------|-----------|
| **Line Chart** – Monthly Revenue Trend | **Donut Chart** – Revenue by Product Category |
| X: `dim_date[month_name]` | Legend: `dim_products[category]` |
| Y: `[Total Revenue]` | Values: `[Total Revenue]` |
| Legend: `dim_date[year]` (multi-line) | Show top 5, group rest as "Other" |

### Bottom Row (50/50 split)

| Left 50% | Right 50% |
|-----------|-----------|
| **Clustered Bar** – Revenue by Market (top 8) | **Matrix** – Quarterly Revenue by Year |
| Y: `dim_markets[market_name]` | Rows: `dim_date[quarter]` |
| X: `[Total Revenue]` | Columns: `dim_date[year]` |
| Data bars enabled | Values: `[Total Revenue]` with conditional colour |

### Slicers
- **Year** (dropdown, multi-select)
- **Quarter** (button slicer)
- **Category** (dropdown)

---

## PAGE 2 – Product Performance

### Top Row: KPI Cards

| Card | Measure |
|------|---------|
| Total Products Sold | `[Total Sales Quantity]` |
| Top Product | `TOPN( 1, … )` text card |
| Avg Margin % | `[Profit Margin %]` |

### Charts

| Position | Visual | Configuration |
|----------|--------|---------------|
| Left half | **Horizontal Bar** – Top 10 Products by Revenue | Y: `product_name`, X: `[Total Revenue]`, sorted desc |
| Right top | **Stacked Column** – Category Comparison | X: `category`, Y: `[Total Revenue]` vs `[Total Profit]` |
| Right bottom | **Scatter Plot** – Quantity vs Revenue by Product | X: `[Total Sales Quantity]`, Y: `[Total Revenue]`, Size: `[Profit Margin %]`, Colour: `category` |

### Slicers
- Category (chip/button slicer)
- Year

---

## PAGE 3 – Customer Insights

### Top Row: KPI Cards

| Card | Measure |
|------|---------|
| Unique Customers | `[Total Customers]` |
| Avg Customer Lifetime Value | custom DAX |
| Customer Retention Rate | custom DAX |

### Charts

| Position | Visual | Configuration |
|----------|--------|---------------|
| Left half top | **Horizontal Bar** – Top 15 Customers by Revenue | Y: `customer_name`, X: `[Total Revenue]` |
| Left half bottom | **Pie/Donut** – Revenue by Customer Segment | Legend: `customer_type`, Values: `[Total Revenue]` |
| Right half | **Filled Map** – Customer Geographic Distribution | Location: `region`, Size: `[Total Revenue]`, Colour: `[Total Customers]` |

### Table (bottom full-width)
Customer detail table with drill-through:
`customer_name`, `customer_type`, `region`, `[Total Revenue]`, `[Total Orders]`, `[Avg Order Value]`

### Slicers
- Customer Type (button)
- Region (dropdown)

---

## PAGE 4 – Market Analysis

### Top Row: KPI Cards

| Card | Measure |
|------|---------|
| Markets Served | `DISTINCTCOUNT(dim_markets[market_code])` |
| Top Market | text card |
| Overall Margin % | `[Profit Margin %]` |

### Charts

| Position | Visual | Configuration |
|----------|--------|---------------|
| Top left | **Map** – Revenue by Country | Location: `country`, Bubble size: `[Total Revenue]` |
| Top right | **Clustered Bar** – Profit Margin % by Market | Y: `market_name`, X: `[Profit Margin %]`, conditional colour (red < 30%, yellow 30-50%, green > 50%) |
| Bottom left | **Stacked Area** – Revenue Trend by Market (top 5) | X: `month_year`, Y: `[Total Revenue]`, Legend: `market_name` |
| Bottom right | **Table** – Underperforming Markets | Columns: `market_name`, `country`, `[Total Revenue]`, `[Profit Margin %]`, `[Revenue YoY Growth %]` filtered margin < 40% |

### Slicers
- Country (dropdown)
- Year (slider)

---

## Design Notes

- Use **bookmarks** for KPI drill-through.
- Apply **row-level security (RLS)** by region for demonstration.
- Enable **Q&A visual** on the Executive Overview page.
- Use **custom tooltips** on all bar charts showing margin, qty, and trend sparkline.
- Export to PDF layout: Letter, landscape.
