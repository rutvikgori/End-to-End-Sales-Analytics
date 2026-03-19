# 🔧 Power BI Desktop – Complete Setup Guide

> This guide walks you through building the Sales Analytics Dashboard
> from scratch using the generated CSV data in `d:\powerbi-sales\data\`.

---

## STEP 1 – Import Data

1. Open **Power BI Desktop** (you should see the home screen).
2. Click **"Get data from other sources"** (the ⊕ button on the right).
3. In the "Get Data" dialog, select **Text/CSV** → click **Connect**.
4. Navigate to `d:\powerbi-sales\data\` and select **`customers.csv`** → click **Open**.
5. In the preview window, verify the data looks correct → click **Load**.
6. **Repeat steps 2–5** for each remaining file:
   - `products.csv`
   - `markets.csv`
   - `date_dim.csv`
   - `transactions.csv`

> 💡 After loading all 5 files, you should see them listed in the **Fields** pane on the right side.

---

## STEP 2 – Rename Tables (Power Query Editor)

1. Go to **Home → Transform Data** to open Power Query Editor.
2. In the left **Queries** pane, right-click each query and rename:

   | Original Name | Rename To |
   |---------------|-----------|
   | customers | dim_customers |
   | products | dim_products |
   | markets | dim_markets |
   | date_dim | dim_date |
   | transactions | fact_transactions |

3. Click **Close & Apply** (top-left).

---

## STEP 3 – Set Column Data Types

Back in Power Query Editor (**Home → Transform Data**), verify/set these types:

### dim_customers
| Column | Type |
|--------|------|
| customer_code | Text |
| customer_name | Text |
| customer_type | Text |
| region | Text |
| signup_date | Date |

### dim_products
| Column | Type |
|--------|------|
| product_code | Text |
| product_name | Text |
| category | Text |
| cost_price | Decimal Number |
| selling_price | Decimal Number |

### dim_markets
| Column | Type |
|--------|------|
| market_code | Text |
| market_name | Text |
| country | Text |

### dim_date
| Column | Type |
|--------|------|
| date | Date |
| year | Whole Number |
| month | Whole Number |
| month_name | Text |
| quarter | Text |
| day_of_week | Text |
| is_weekend | Whole Number |

### fact_transactions
| Column | Type |
|--------|------|
| order_id | Text |
| product_code | Text |
| customer_code | Text |
| market_code | Text |
| order_date | Date |
| sales_qty | Whole Number |
| sales_amount | Decimal Number |
| cost_amount | Decimal Number |
| profit | Decimal Number |
| currency | Text |

Click **Close & Apply** when done.

---

## STEP 4 – Create Relationships (Data Model)

1. Click the **Model view** icon (3rd icon on the left sidebar — looks like a diagram).
2. You will see all 5 tables. Drag to create these relationships:

   | Drag FROM | Column | Drop ON | Column | Type |
   |-----------|--------|---------|--------|------|
   | fact_transactions | product_code | dim_products | product_code | Many to One (*:1) |
   | fact_transactions | customer_code | dim_customers | customer_code | Many to One (*:1) |
   | fact_transactions | market_code | dim_markets | market_code | Many to One (*:1) |
   | fact_transactions | order_date | dim_date | date | Many to One (*:1) |

   **How to create each relationship:**
   - Click and hold the column name in the fact table
   - Drag it to the matching column in the dimension table
   - Release — a line connecting them will appear
   - Double-click the line to verify: Cardinality = **Many to One**, Cross-filter = **Single**

3. Your model should now look like a **star shape** with `fact_transactions` in the centre.

---

## STEP 5 – Mark Date Table

1. In Model View, click on the **dim_date** table.
2. Go to **Table tools** tab (top ribbon).
3. Click **Mark as date table** → select the **date** column.
4. Click **OK**.

> This enables all the time-intelligence DAX functions (YTD, QTD, SAMEPERIODLASTYEAR, etc.)

---

## STEP 6 – Create DAX Measures

1. Switch to **Report view** (1st icon on the left sidebar).
2. In the **Fields** pane, right-click **fact_transactions** → **New measure**.
3. Enter each measure one at a time in the formula bar at the top. After typing, press **Enter** to save.

### Core KPIs

```
Total Revenue = SUM( fact_transactions[sales_amount] )
```
```
Total Sales Quantity = SUM( fact_transactions[sales_qty] )
```
```
Total Orders = DISTINCTCOUNT( fact_transactions[order_id] )
```
```
Total Customers = DISTINCTCOUNT( fact_transactions[customer_code] )
```
```
Total Profit = SUM( fact_transactions[profit] )
```
```
Total Cost = SUM( fact_transactions[cost_amount] )
```

### Calculated Ratios

```
Average Order Value = DIVIDE( [Total Revenue], [Total Orders], 0 )
```
```
Profit Margin % = DIVIDE( [Total Profit], [Total Revenue], 0 ) * 100
```

### Time Intelligence

```
Revenue Previous Year = CALCULATE( [Total Revenue], SAMEPERIODLASTYEAR( dim_date[date] ) )
```
```
Revenue YoY Growth % = VAR _current = [Total Revenue] VAR _previous = [Revenue Previous Year] RETURN DIVIDE( _current - _previous, _previous, 0 ) * 100
```
```
Revenue YTD = TOTALYTD( [Total Revenue], dim_date[date] )
```

### Rankings

```
Product Revenue Rank = RANKX( ALL( dim_products[product_name] ), [Total Revenue], , DESC, DENSE )
```
```
Customer Revenue Rank = RANKX( ALL( dim_customers[customer_name] ), [Total Revenue], , DESC, DENSE )
```

> 💡 You should now see all measures listed under fact_transactions in the Fields pane with a calculator icon (🔢).

---

## STEP 7 – Build PAGE 1: Executive Overview

### 7a. Add KPI Cards (top row)

1. Click on an empty area of the canvas.
2. From **Visualisations** pane, click **Card** visual (single number card).
3. Drag **Total Revenue** into the card's **Fields** well.
4. Resize and position it in the top-left.
5. In **Format visual** (paint roller icon):
   - **Callout value** → Font size: 28, Color: white (if using dark theme)
   - **Category label** → On, text: "Total Revenue"
6. **Repeat** for 3 more cards across the top:
   - Total Sales Quantity
   - Total Customers
   - Average Order Value

### 7b. Revenue Trend Line Chart (middle-left, 60% width)

1. Click empty area → select **Line Chart** from Visualisations.
2. Configure:
   - **X-axis**: dim_date → date (set to Month hierarchy)
   - **Y-axis**: Total Revenue
   - **Legend**: dim_date → year
3. Format:
   - Title: "Monthly Revenue Trend"
   - Data colors: use distinct colors per year

### 7c. Revenue by Category Donut (middle-right, 40% width)

1. Select **Donut Chart**.
2. Configure:
   - **Legend**: dim_products → category
   - **Values**: Total Revenue
3. Title: "Revenue by Product Category"

### 7d. Revenue by Market Bar Chart (bottom-left, 50%)

1. Select **Clustered Bar Chart**.
2. Configure:
   - **Y-axis**: dim_markets → market_name
   - **X-axis**: Total Revenue
3. Use **Top N filter**: In Filters pane → drag market_name → set Top N = 8 by Total Revenue
4. Title: "Top 8 Markets by Revenue"

### 7e. Quarterly Revenue Matrix (bottom-right, 50%)

1. Select **Matrix** visual.
2. Configure:
   - **Rows**: dim_date → quarter
   - **Columns**: dim_date → year
   - **Values**: Total Revenue
3. Enable conditional formatting: right-click value → **Conditional formatting → Background color** → Color scale

### 7f. Add Slicers

1. Select **Slicer** visual.
2. Drag **dim_date → year** into it. Set display as **Dropdown**.
3. Add another slicer for **dim_date → quarter** as **Buttons** (Tile style).
4. Position slicers at the top-right of the page.

---

## STEP 8 – Build PAGE 2: Product Performance

1. At the bottom of the canvas, click the **+** icon to add a new page.
2. Right-click the tab → **Rename** → "Product Performance".

### Charts to add:

| Visual | Config |
|--------|--------|
| **Horizontal Bar** – Top 10 Products | Y: product_name, X: Total Revenue. Apply Top N filter = 10. |
| **Clustered Column** – Category Comparison | X: category, Y: Total Revenue + Total Profit (two values) |
| **Scatter Plot** – Qty vs Revenue | X: Total Sales Quantity, Y: Total Revenue, Size: Profit Margin %, Color: category |
| **Cards** | Total Sales Quantity, Profit Margin % |

---

## STEP 9 – Build PAGE 3: Customer Insights

1. Add new page → rename to "Customer Insights".

### Charts to add:

| Visual | Config |
|--------|--------|
| **Horizontal Bar** – Top 15 Customers | Y: customer_name, X: Total Revenue. Top N = 15. |
| **Donut** – Revenue by Segment | Legend: customer_type, Values: Total Revenue |
| **Filled Map** – Geographic Distribution | Location: region, Size: Total Revenue |
| **Table** – Customer Detail | Columns: customer_name, customer_type, region, Total Revenue, Total Orders, Average Order Value |

---

## STEP 10 – Build PAGE 4: Market Analysis

1. Add new page → rename to "Market Analysis".

### Charts to add:

| Visual | Config |
|--------|--------|
| **Map** – Revenue by Country | Location: country (from dim_markets), Size: Total Revenue |
| **Clustered Bar** – Margin by Market | Y: market_name, X: Profit Margin %. Add conditional colour (Format → Data colors → fx → Rules: <30 = red, 30-50 = yellow, >50 = green) |
| **Stacked Area** – Revenue Trend by Market | X: dim_date → date (Month), Y: Total Revenue, Legend: market_name (Top 5 filter) |
| **Table** – Underperforming Markets | market_name, country, Total Revenue, Profit Margin %, Revenue YoY Growth %. Filter: Profit Margin % < 40 |

---

## STEP 11 – Apply Theme & Formatting

### Dark Theme
1. Go to **View** tab → **Themes** → **Browse for themes**.
2. Or customize manually:
   - **Page background**: `#0F172A` (dark navy)
   - **Card backgrounds**: `#1E293B` with rounded corners
   - **Text color**: `#F8FAFC` (near white)
   - **Accent color**: `#3B82F6` (blue)

### Page Navigation
1. Go to **Insert** → **Buttons** → **Navigator** → **Page navigator**.
2. This adds clickable page tabs at the top.

### Title Bar
1. **Insert → Text box** at the top of each page.
2. Type the page title (e.g., "Executive Overview") and format with large bold font.

---

## STEP 12 – Save & Publish

1. **File → Save As** → save to `d:\powerbi-sales\` as `Sales_Analytics_Dashboard.pbix`.
2. (Optional) **File → Export → Export to PDF** for a static version.
3. (Optional) **Home → Publish** to upload to Power BI Service for sharing.

---

## 🎉 You're Done!

Your dashboard should now have:
- ✅ 4 pages with 15+ visuals
- ✅ 13+ DAX measures with time intelligence
- ✅ Star-schema data model with 4 relationships
- ✅ Interactive slicers and cross-filtering
- ✅ Professional dark theme
