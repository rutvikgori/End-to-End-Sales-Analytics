# 📊 Walmart Sales Analytics Dashboard

> **Automated Power BI Dashboard** — Client updates Excel, dashboard refreshes automatically.

---

## 🎯 Project Overview

An advanced, end-to-end analytics project using **real Walmart weekly sales data** (45 stores, 2010–2012). The dashboard enables real-time decision-making by auto-refreshing when the source data is updated.

**Business Questions Answered:**
- Which stores generate the highest revenue?
- How do holidays impact sales (Super Bowl, Thanksgiving, Christmas)?
- What seasonal trends affect store performance?
- How do economic indicators (CPI, unemployment, fuel prices) correlate with sales?
- What is the year-over-year growth pattern?

---

## 🛠️ Tech Stack

| Tool | Purpose |
|------|---------|
| **Python** (pandas, matplotlib) | Data cleaning, EDA, preprocessing |
| **SQL** | Schema design, analytical queries |
| **Power BI** | Interactive dashboard, DAX measures |
| **Excel** | Data source (auto-refresh compatible) |

---

## 📁 Project Structure

```
powerbi-sales/
├── data/
│   ├── Walmart_Sales.csv           ← Raw dataset (6,435 rows)
│   ├── walmart_clean.xlsx          ← Cleaned data (Python output)
│   └── walmart_store_summary.xlsx  ← Store performance summary
├── python/
│   └── walmart_analysis.py         ← Data cleaning & EDA script
├── sql/
│   ├── walmart_schema.sql          ← Database schema
│   └── walmart_queries.sql         ← 10 analytical queries
├── powerbi/
│   ├── walmart_dax.md              ← 20+ DAX measures
│   ├── walmart_data_model.md       ← Data model documentation
│   ├── walmart_dashboard_design.md ← 4-page dashboard blueprint
│   └── WALMART_SETUP_GUIDE.md      ← Step-by-step Power BI guide
├── output/walmart/                 ← EDA charts (6 visualizations)
├── Walmart_Sales_Dashboard.pbix    ← Completed Power BI file
└── README.md                       ← This file
```

---

## 🚀 Quick Start

### 1. Generate Clean Data
```bash
pip install pandas matplotlib openpyxl
python python/walmart_analysis.py
```
This outputs `walmart_clean.xlsx` and 6 EDA charts.

### 2. Build the Dashboard
Follow **`powerbi/WALMART_SETUP_GUIDE.md`** for click-by-click instructions:
1. Import `walmart_clean.xlsx` into Power BI
2. Mark the Date table
3. Create 20+ DAX measures
4. Build 4 dashboard pages
5. Enable auto-refresh

### 3. Enable Auto-Refresh
- **Local:** Click Refresh in Power BI Desktop
- **Cloud:** Upload Excel to OneDrive → Publish → Schedule refresh

---

## 📈 Dashboard Pages

| Page | Focus | Key Visuals |
|------|-------|-------------|
| **Executive Overview** | High-level KPIs | Total Sales, Sales Trend, Seasonal Donut, YoY Column |
| **Store Performance** | Store-level analysis | Top 10 Stores, Sales Heatmap, Contribution % |
| **Holiday & Seasonal** | Holiday impact | Holiday Lift %, Holiday vs Regular, Monthly Heatmap |
| **Economic Impact** | External factors | Temp vs Sales Scatter, CPI Trend, Unemployment Analysis |

---

## 📊 Sample Insights

- **45 stores** tracked across **143 weeks** (Feb 2010 – Oct 2012)
- **Holiday weeks** show ~7-10% higher sales than regular weeks
- **Thanksgiving** is the highest-performing holiday period
- **Store 20** consistently ranks #1 in total revenue
- **Winter season** drives peak sales due to holiday spending
- **Higher temperatures** don't significantly boost or reduce sales
- **CPI rising trend** from 2010 to 2012 without proportional sales growth

---

## 🧑‍💼 Resume Description

> Built an automated sales analytics dashboard using Python, SQL, and Power BI on real Walmart data (45 stores, 6,435 weekly records). Designed a 4-page interactive dashboard with 20+ DAX measures covering time intelligence, holiday impact analysis, and economic correlations. Implemented auto-refresh capability enabling real-time KPI monitoring when source data is updated.

---

## 📚 Dataset Source

Walmart Weekly Sales dataset — publicly available on Kaggle.

| Column | Description |
|--------|-------------|
| Store | Store number (1–45) |
| Date | Weekly date |
| Weekly_Sales | Revenue for that week |
| Holiday_Flag | 1 = Holiday week |
| Temperature | Regional temperature (°F) |
| Fuel_Price | Regional fuel cost |
| CPI | Consumer Price Index |
| Unemployment | Regional unemployment rate |
