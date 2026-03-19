"""
==========================================================
SALES ANALYTICS – EXPLORATORY DATA ANALYSIS (EDA)
==========================================================
Loads generated CSV data, cleans it, performs analysis,
and produces publication-quality visualisations.

Output: PNG charts saved to ../output/
==========================================================
"""

import os
import warnings
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.ticker as mticker
import seaborn as sns

warnings.filterwarnings("ignore")

# ── styling ──────────────────────────────────────────────
sns.set_theme(style="whitegrid", font_scale=1.1)
plt.rcParams.update({
    "figure.dpi": 150,
    "savefig.bbox": "tight",
    "axes.titleweight": "bold",
    "axes.labelweight": "bold",
})
PALETTE = sns.color_palette("Set2", 10)

# ── paths ────────────────────────────────────────────────
BASE_DIR   = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_DIR   = os.path.join(BASE_DIR, "data")
OUTPUT_DIR = os.path.join(BASE_DIR, "output")
os.makedirs(OUTPUT_DIR, exist_ok=True)

# =========================================================
# 1.  LOAD DATA
# =========================================================
print("Loading data …")
transactions = pd.read_csv(os.path.join(DATA_DIR, "transactions.csv"))
customers    = pd.read_csv(os.path.join(DATA_DIR, "customers.csv"))
products     = pd.read_csv(os.path.join(DATA_DIR, "products.csv"))
markets      = pd.read_csv(os.path.join(DATA_DIR, "markets.csv"))
date_dim     = pd.read_csv(os.path.join(DATA_DIR, "date_dim.csv"))

print(f"  Raw transactions : {len(transactions):,}")
print(f"  Customers        : {len(customers):,}")
print(f"  Products         : {len(products):,}")
print(f"  Markets          : {len(markets):,}")
print(f"  Date dimension   : {len(date_dim):,}")

# =========================================================
# 2.  DATA CLEANING
# =========================================================
print("\n── Data Cleaning ─────────────────────────────")

# 2a. Duplicates
dup_count = transactions.duplicated(subset=["order_id"], keep="first").sum()
print(f"  Duplicate order_ids found : {dup_count}")
transactions = transactions.drop_duplicates(subset=["order_id"], keep="first").reset_index(drop=True)
print(f"  After dedup               : {len(transactions):,}")

# 2b. Missing values
print(f"\n  Missing values per column:\n{transactions.isnull().sum().to_string()}")

# Fill missing sales_amount using selling_price × sales_qty
txn = transactions.merge(products[["product_code", "selling_price"]], on="product_code", how="left")
mask_null_amt = txn["sales_amount"].isnull()
txn.loc[mask_null_amt, "sales_amount"] = txn.loc[mask_null_amt, "selling_price"] * txn.loc[mask_null_amt, "sales_qty"]
# Recalculate profit if cost_amount present
txn.loc[mask_null_amt, "profit"] = txn.loc[mask_null_amt, "sales_amount"] - txn.loc[mask_null_amt, "cost_amount"]
print(f"\n  Imputed {mask_null_amt.sum()} missing sales_amount values")

# 2c. Zero-quantity rows → remove
zero_qty = txn["sales_qty"] == 0
print(f"  Zero-quantity rows removed: {zero_qty.sum()}")
txn = txn[~zero_qty].reset_index(drop=True)

# 2d. Parse dates
txn["order_date"] = pd.to_datetime(txn["order_date"])
txn["year"]  = txn["order_date"].dt.year
txn["month"] = txn["order_date"].dt.month
txn["quarter"] = "Q" + txn["order_date"].dt.quarter.astype(str)

# 2e. Merge dimension columns for analysis
txn = txn.merge(customers[["customer_code","customer_name","customer_type","region"]], on="customer_code", how="left")
txn = txn.merge(products[["product_code","product_name","category","cost_price"]], on="product_code", how="left")
txn = txn.merge(markets[["market_code","market_name","country"]], on="market_code", how="left")

# Drop helper column
txn.drop(columns=["selling_price"], inplace=True, errors="ignore")

print(f"\n✅  Clean dataset ready: {len(txn):,} rows × {txn.shape[1]} columns")


# =========================================================
# 3.  SUMMARY STATISTICS
# =========================================================
print("\n── Summary Statistics ─────────────────────────")
total_revenue   = txn["sales_amount"].sum()
total_qty       = txn["sales_qty"].sum()
total_orders    = txn["order_id"].nunique()
total_customers = txn["customer_code"].nunique()
avg_order_value = total_revenue / total_orders
total_profit    = txn["profit"].sum()
overall_margin  = total_profit / total_revenue * 100

print(f"  Total Revenue       : $ {total_revenue:>14,.2f}")
print(f"  Total Quantity Sold :   {total_qty:>14,}")
print(f"  Total Orders        :   {total_orders:>14,}")
print(f"  Unique Customers    :   {total_customers:>14,}")
print(f"  Avg Order Value     : $ {avg_order_value:>14,.2f}")
print(f"  Total Profit        : $ {total_profit:>14,.2f}")
print(f"  Overall Margin      :   {overall_margin:>13.2f} %")


# =========================================================
# 4.  VISUALIZATIONS
# =========================================================
print("\n── Generating Visualisations ──────────────────")


# -- 4a. Monthly Revenue Trend Line ----------------------------
monthly = txn.groupby(txn["order_date"].dt.to_period("M")).agg(
    revenue=("sales_amount","sum"),
    orders=("order_id","nunique"),
).reset_index()
monthly["order_date"] = monthly["order_date"].dt.to_timestamp()

fig, ax = plt.subplots(figsize=(14, 5))
ax.plot(monthly["order_date"], monthly["revenue"], color="#2563EB", linewidth=2.2, marker="o", markersize=3)
ax.fill_between(monthly["order_date"], monthly["revenue"], alpha=0.08, color="#2563EB")
ax.set_title("Monthly Revenue Trend (2022 – 2025)")
ax.set_xlabel("Month")
ax.set_ylabel("Revenue ($)")
ax.yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f"${x/1e6:.1f}M"))
ax.tick_params(axis="x", rotation=45)
fig.tight_layout()
fig.savefig(os.path.join(OUTPUT_DIR, "01_monthly_revenue_trend.png"))
plt.close(fig)
print("  ✔ 01_monthly_revenue_trend.png")


# -- 4b. Revenue by Product Category (bar) --------------------
cat_rev = txn.groupby("category")["sales_amount"].sum().sort_values(ascending=True)
fig, ax = plt.subplots(figsize=(10, 6))
bars = ax.barh(cat_rev.index, cat_rev.values, color=PALETTE[:len(cat_rev)], edgecolor="white")
ax.set_title("Revenue by Product Category")
ax.set_xlabel("Revenue ($)")
ax.xaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f"${x/1e6:.1f}M"))
for bar in bars:
    w = bar.get_width()
    ax.text(w + cat_rev.max()*0.01, bar.get_y()+bar.get_height()/2,
            f"${w/1e6:.2f}M", va="center", fontsize=9)
fig.tight_layout()
fig.savefig(os.path.join(OUTPUT_DIR, "02_revenue_by_category.png"))
plt.close(fig)
print("  ✔ 02_revenue_by_category.png")


# -- 4c. Region Revenue Comparison (bar) ----------------------
reg_rev = txn.groupby("region")["sales_amount"].sum().sort_values(ascending=True)
fig, ax = plt.subplots(figsize=(10, 5))
ax.barh(reg_rev.index, reg_rev.values, color=sns.color_palette("viridis", len(reg_rev)), edgecolor="white")
ax.set_title("Revenue by Region")
ax.set_xlabel("Revenue ($)")
ax.xaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f"${x/1e6:.1f}M"))
fig.tight_layout()
fig.savefig(os.path.join(OUTPUT_DIR, "03_revenue_by_region.png"))
plt.close(fig)
print("  ✔ 03_revenue_by_region.png")


# -- 4d. Sales Distribution Histogram -------------------------
fig, ax = plt.subplots(figsize=(10, 5))
ax.hist(txn["sales_amount"].dropna(), bins=80, color="#6366F1", edgecolor="white", alpha=0.85)
ax.set_title("Sales Amount Distribution")
ax.set_xlabel("Sales Amount ($)")
ax.set_ylabel("Frequency")
ax.axvline(txn["sales_amount"].median(), color="red", linestyle="--", label=f"Median ${txn['sales_amount'].median():,.0f}")
ax.legend()
fig.tight_layout()
fig.savefig(os.path.join(OUTPUT_DIR, "04_sales_distribution.png"))
plt.close(fig)
print("  ✔ 04_sales_distribution.png")


# -- 4e. Top 10 Products by Revenue ---------------------------
top_prod = txn.groupby("product_name")["sales_amount"].sum().nlargest(10).sort_values()
fig, ax = plt.subplots(figsize=(10, 6))
ax.barh(top_prod.index, top_prod.values, color=sns.color_palette("rocket_r", 10), edgecolor="white")
ax.set_title("Top 10 Products by Revenue")
ax.set_xlabel("Revenue ($)")
ax.xaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f"${x/1e6:.1f}M"))
fig.tight_layout()
fig.savefig(os.path.join(OUTPUT_DIR, "05_top10_products.png"))
plt.close(fig)
print("  ✔ 05_top10_products.png")


# -- 4f. Top 10 Customers by Revenue --------------------------
top_cust = txn.groupby("customer_name")["sales_amount"].sum().nlargest(10).sort_values()
fig, ax = plt.subplots(figsize=(10, 6))
ax.barh(top_cust.index, top_cust.values, color=sns.color_palette("mako_r", 10), edgecolor="white")
ax.set_title("Top 10 Customers by Revenue")
ax.set_xlabel("Revenue ($)")
ax.xaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f"${x/1e6:.1f}M"))
fig.tight_layout()
fig.savefig(os.path.join(OUTPUT_DIR, "06_top10_customers.png"))
plt.close(fig)
print("  ✔ 06_top10_customers.png")


# -- 4g. Profit Margin by Category ----------------------------
cat_margin = txn.groupby("category").agg(
    revenue=("sales_amount","sum"),
    profit=("profit","sum"),
).reset_index()
cat_margin["margin_pct"] = (cat_margin["profit"] / cat_margin["revenue"] * 100).round(2)
cat_margin = cat_margin.sort_values("margin_pct")

fig, ax = plt.subplots(figsize=(10, 6))
colors = ["#EF4444" if m < 40 else "#22C55E" for m in cat_margin["margin_pct"]]
ax.barh(cat_margin["category"], cat_margin["margin_pct"], color=colors, edgecolor="white")
ax.set_title("Profit Margin % by Product Category")
ax.set_xlabel("Margin %")
for i, (_, row) in enumerate(cat_margin.iterrows()):
    ax.text(row["margin_pct"]+0.5, i, f"{row['margin_pct']:.1f}%", va="center", fontsize=9)
fig.tight_layout()
fig.savefig(os.path.join(OUTPUT_DIR, "07_margin_by_category.png"))
plt.close(fig)
print("  ✔ 07_margin_by_category.png")


# -- 4h. Revenue by Customer Segment --------------------------
seg = txn.groupby("customer_type")["sales_amount"].sum()
fig, ax = plt.subplots(figsize=(7, 7))
wedges, texts, autotexts = ax.pie(
    seg.values, labels=seg.index, autopct="%1.1f%%",
    colors=sns.color_palette("pastel"), startangle=140,
    textprops={"fontsize": 11},
)
ax.set_title("Revenue Share by Customer Segment")
fig.tight_layout()
fig.savefig(os.path.join(OUTPUT_DIR, "08_revenue_by_segment.png"))
plt.close(fig)
print("  ✔ 08_revenue_by_segment.png")


# -- 4i. Yearly Revenue Growth --------------------------------
yearly = txn.groupby("year")["sales_amount"].sum().reset_index()
yearly["growth_pct"] = yearly["sales_amount"].pct_change() * 100

fig, ax1 = plt.subplots(figsize=(9, 5))
ax1.bar(yearly["year"].astype(str), yearly["sales_amount"], color="#3B82F6", edgecolor="white", label="Revenue")
ax1.set_ylabel("Revenue ($)")
ax1.yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f"${x/1e6:.1f}M"))
ax2 = ax1.twinx()
ax2.plot(yearly["year"].astype(str), yearly["growth_pct"], color="#F97316", marker="D", linewidth=2, label="YoY Growth %")
ax2.set_ylabel("Growth %")
ax2.yaxis.set_major_formatter(mticker.PercentFormatter())
ax1.set_title("Annual Revenue & Year-over-Year Growth")
lines1, labels1 = ax1.get_legend_handles_labels()
lines2, labels2 = ax2.get_legend_handles_labels()
ax1.legend(lines1+lines2, labels1+labels2, loc="upper left")
fig.tight_layout()
fig.savefig(os.path.join(OUTPUT_DIR, "09_yearly_growth.png"))
plt.close(fig)
print("  ✔ 09_yearly_growth.png")


# -- 4j. Revenue Heatmap (Month × Year) -----------------------
pivot = txn.pivot_table(values="sales_amount", index="month", columns="year", aggfunc="sum")
fig, ax = plt.subplots(figsize=(9, 7))
sns.heatmap(pivot, annot=True, fmt=",.0f", cmap="YlOrRd", linewidths=0.5, ax=ax)
ax.set_title("Revenue Heatmap: Month × Year")
ax.set_ylabel("Month")
ax.set_xlabel("Year")
fig.tight_layout()
fig.savefig(os.path.join(OUTPUT_DIR, "10_revenue_heatmap.png"))
plt.close(fig)
print("  ✔ 10_revenue_heatmap.png")


# =========================================================
# 5.  CUSTOMER SEGMENTATION (RFM-lite)
# =========================================================
print("\n── Customer Segmentation (RFM-lite) ──────────")
ref_date = txn["order_date"].max() + pd.Timedelta(days=1)

rfm = txn.groupby("customer_code").agg(
    recency   = ("order_date", lambda x: (ref_date - x.max()).days),
    frequency = ("order_id",   "nunique"),
    monetary  = ("sales_amount","sum"),
).reset_index()

for col in ["recency","frequency","monetary"]:
    rfm[f"{col}_score"] = pd.qcut(
        rfm[col].rank(method="first"),
        q=4, labels=[4,3,2,1] if col=="recency" else [1,2,3,4],
    ).astype(int)

rfm["rfm_total"] = rfm["recency_score"] + rfm["frequency_score"] + rfm["monetary_score"]

def segment(score):
    if score >= 10: return "Champion"
    if score >= 8:  return "Loyal"
    if score >= 6:  return "Potential"
    if score >= 4:  return "At Risk"
    return "Lost"

rfm["segment"] = rfm["rfm_total"].apply(segment)

print(rfm["segment"].value_counts().to_string())
rfm.to_csv(os.path.join(OUTPUT_DIR, "customer_segments.csv"), index=False)
print("  ✔ customer_segments.csv saved")


# =========================================================
# 6.  KEY INSIGHTS SUMMARY
# =========================================================
print("\n" + "="*60)
print("  KEY BUSINESS INSIGHTS")
print("="*60)
print(f"""
  1. Total Revenue        : ${total_revenue:,.2f}
  2. Total Profit         : ${total_profit:,.2f}  ({overall_margin:.1f}% margin)
  3. Top Category         : {txn.groupby('category')['sales_amount'].sum().idxmax()}
  4. Top Market           : {txn.groupby('market_name')['sales_amount'].sum().idxmax()}
  5. Top Customer Segment : {txn.groupby('customer_type')['sales_amount'].sum().idxmax()}
  6. Best Month (overall) : {txn.groupby('month')['sales_amount'].sum().idxmax()} ({['','Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec'][txn.groupby('month')['sales_amount'].sum().idxmax()]})
  7. YoY Growth 2024→2025 : {yearly[yearly['year']==2025]['growth_pct'].values[0]:.1f}%
  8. Champion Customers   : {(rfm['segment']=='Champion').sum()} / {len(rfm)}
""")

print("✅  All analysis complete. Charts saved to:", OUTPUT_DIR)
