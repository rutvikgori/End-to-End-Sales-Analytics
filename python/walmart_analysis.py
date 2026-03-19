"""
Walmart Sales Analytics – Data Preprocessing & EDA
===================================================
Cleans Walmart_Sales.csv, adds calculated columns, generates
EDA charts, and exports walmart_clean.xlsx for Power BI.
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.ticker as mticker
import os

# ── Paths ────────────────────────────────────────────────────
DATA_DIR = os.path.join(os.path.dirname(os.path.dirname(__file__)), "data")
OUTPUT_DIR = os.path.join(os.path.dirname(os.path.dirname(__file__)), "output", "walmart")
os.makedirs(OUTPUT_DIR, exist_ok=True)

INPUT_FILE = os.path.join(DATA_DIR, "Walmart_Sales.csv")
OUTPUT_FILE = os.path.join(DATA_DIR, "walmart_clean.xlsx")

# ── 1. Load & Clean ─────────────────────────────────────────
print("Loading Walmart_Sales.csv ...")
df = pd.read_csv(INPUT_FILE)
print(f"  Rows: {len(df):,}  |  Columns: {list(df.columns)}")

# Fix date format (DD-MM-YYYY → datetime)
df["Date"] = pd.to_datetime(df["Date"], format="%d-%m-%Y")
df.sort_values(["Store", "Date"], inplace=True)
df.reset_index(drop=True, inplace=True)

# ── 2. Add Calculated Columns ───────────────────────────────
df["Year"]        = df["Date"].dt.year
df["Month"]       = df["Date"].dt.month
df["Month_Name"]  = df["Date"].dt.strftime("%B")
df["Quarter"]     = df["Date"].dt.quarter
df["Week_Number"] = df["Date"].dt.isocalendar().week.astype(int)
df["Day_of_Year"] = df["Date"].dt.dayofyear

# Season
def get_season(month):
    if month in [12, 1, 2]:   return "Winter"
    if month in [3, 4, 5]:    return "Spring"
    if month in [6, 7, 8]:    return "Summer"
    return "Fall"

df["Season"] = df["Month"].apply(get_season)

# Holiday name
HOLIDAY_WEEKS = {
    "Super Bowl":    [(2, 12), (2, 10), (2, 11)],   # Feb
    "Labor Day":     [(9, 10), (9, 9), (9, 7)],      # Sep
    "Thanksgiving":  [(11, 26), (11, 25), (11, 23)],  # Nov
    "Christmas":     [(12, 31), (12, 30), (12, 28)],  # Dec
}

def get_holiday_name(row):
    if row["Holiday_Flag"] == 0:
        return "Regular"
    m, d = row["Date"].month, row["Date"].day
    if m == 2:   return "Super Bowl"
    if m == 9:   return "Labor Day"
    if m == 11:  return "Thanksgiving"
    if m == 12:  return "Christmas"
    return "Other Holiday"

df["Holiday_Name"] = df.apply(get_holiday_name, axis=1)

# Sales tier (per-store performance buckets)
q33 = df["Weekly_Sales"].quantile(0.33)
q66 = df["Weekly_Sales"].quantile(0.66)
df["Sales_Tier"] = pd.cut(
    df["Weekly_Sales"],
    bins=[-np.inf, q33, q66, np.inf],
    labels=["Low", "Medium", "High"]
)

# Temperature band
df["Temp_Band"] = pd.cut(
    df["Temperature"],
    bins=[0, 40, 60, 80, 120],
    labels=["Cold (<40°F)", "Cool (40-60°F)", "Warm (60-80°F)", "Hot (>80°F)"]
)

# Unemployment category
unemp_med = df["Unemployment"].median()
df["Unemployment_Level"] = np.where(
    df["Unemployment"] > unemp_med, "High Unemployment", "Low Unemployment"
)

# ── 3. Summary Statistics ────────────────────────────────────
print("\n── Dataset Summary ──")
print(f"  Date Range  : {df['Date'].min().date()} → {df['Date'].max().date()}")
print(f"  Stores      : {df['Store'].nunique()}")
print(f"  Total Sales : ${df['Weekly_Sales'].sum():,.0f}")
print(f"  Avg Weekly  : ${df['Weekly_Sales'].mean():,.0f}")
print(f"  Holiday Wks : {df['Holiday_Flag'].sum()}")

# ── 4. Store Performance Summary ─────────────────────────────
store_summary = df.groupby("Store").agg(
    Total_Sales=("Weekly_Sales", "sum"),
    Avg_Weekly_Sales=("Weekly_Sales", "mean"),
    Max_Weekly_Sales=("Weekly_Sales", "max"),
    Min_Weekly_Sales=("Weekly_Sales", "min"),
    Std_Dev=("Weekly_Sales", "std"),
    Avg_Temperature=("Temperature", "mean"),
    Avg_CPI=("CPI", "mean"),
    Avg_Unemployment=("Unemployment", "mean"),
).reset_index()
store_summary["CV"] = store_summary["Std_Dev"] / store_summary["Avg_Weekly_Sales"]
store_summary.sort_values("Total_Sales", ascending=False, inplace=True)

# ── 5. Generate EDA Charts ───────────────────────────────────
plt.style.use("seaborn-v0_8-darkgrid")
FIG_SIZE = (12, 6)
COLORS = ["#2196F3", "#FF9800", "#4CAF50", "#E91E63", "#9C27B0"]

# Chart 1: Top 10 Stores by Total Sales
fig, ax = plt.subplots(figsize=FIG_SIZE)
top10 = store_summary.head(10)
bars = ax.barh(top10["Store"].astype(str), top10["Total_Sales"], color=COLORS[0], edgecolor="white")
ax.set_xlabel("Total Sales ($)")
ax.set_ylabel("Store Number")
ax.set_title("Top 10 Walmart Stores by Total Sales (2010–2012)", fontsize=14, fontweight="bold")
ax.xaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f"${x/1e6:.0f}M"))
ax.invert_yaxis()
plt.tight_layout()
plt.savefig(os.path.join(OUTPUT_DIR, "01_top_stores.png"), dpi=150)
plt.close()
print("  ✓ 01_top_stores.png")

# Chart 2: Monthly Sales Trend (aggregated)
monthly = df.groupby(["Year", "Month"])["Weekly_Sales"].sum().reset_index()
monthly["Period"] = monthly["Year"].astype(str) + "-" + monthly["Month"].astype(str).str.zfill(2)
fig, ax = plt.subplots(figsize=FIG_SIZE)
ax.plot(monthly["Period"], monthly["Weekly_Sales"], color=COLORS[0], linewidth=2, marker="o", markersize=4)
ax.set_title("Monthly Sales Trend Across All Stores", fontsize=14, fontweight="bold")
ax.set_ylabel("Total Weekly Sales ($)")
ax.yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f"${x/1e6:.0f}M"))
ax.tick_params(axis="x", rotation=45)
plt.tight_layout()
plt.savefig(os.path.join(OUTPUT_DIR, "02_monthly_trend.png"), dpi=150)
plt.close()
print("  ✓ 02_monthly_trend.png")

# Chart 3: Holiday vs Non-Holiday Sales
holiday_comp = df.groupby("Holiday_Name")["Weekly_Sales"].mean().sort_values(ascending=False)
fig, ax = plt.subplots(figsize=(10, 6))
holiday_comp.plot(kind="bar", ax=ax, color=[COLORS[3] if n != "Regular" else COLORS[0] for n in holiday_comp.index], edgecolor="white")
ax.set_title("Average Weekly Sales: Holiday vs Regular Weeks", fontsize=14, fontweight="bold")
ax.set_ylabel("Avg Weekly Sales ($)")
ax.yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f"${x:,.0f}"))
ax.tick_params(axis="x", rotation=30)
plt.tight_layout()
plt.savefig(os.path.join(OUTPUT_DIR, "03_holiday_impact.png"), dpi=150)
plt.close()
print("  ✓ 03_holiday_impact.png")

# Chart 4: Seasonal Sales Distribution
fig, ax = plt.subplots(figsize=(10, 6))
season_order = ["Winter", "Spring", "Summer", "Fall"]
season_data = [df[df["Season"] == s]["Weekly_Sales"] for s in season_order]
bp = ax.boxplot(season_data, labels=season_order, patch_artist=True)
for patch, color in zip(bp["boxes"], COLORS[:4]):
    patch.set_facecolor(color)
    patch.set_alpha(0.7)
ax.set_title("Sales Distribution by Season", fontsize=14, fontweight="bold")
ax.set_ylabel("Weekly Sales ($)")
ax.yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f"${x/1e6:.1f}M"))
plt.tight_layout()
plt.savefig(os.path.join(OUTPUT_DIR, "04_seasonal_distribution.png"), dpi=150)
plt.close()
print("  ✓ 04_seasonal_distribution.png")

# Chart 5: Temperature vs Sales Scatter
fig, ax = plt.subplots(figsize=FIG_SIZE)
scatter = ax.scatter(df["Temperature"], df["Weekly_Sales"], c=df["Store"], cmap="viridis", alpha=0.3, s=10)
ax.set_xlabel("Temperature (°F)")
ax.set_ylabel("Weekly Sales ($)")
ax.set_title("Temperature vs Weekly Sales (All Stores)", fontsize=14, fontweight="bold")
ax.yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f"${x/1e6:.1f}M"))
plt.colorbar(scatter, label="Store Number")
plt.tight_layout()
plt.savefig(os.path.join(OUTPUT_DIR, "05_temp_vs_sales.png"), dpi=150)
plt.close()
print("  ✓ 05_temp_vs_sales.png")

# Chart 6: YoY Growth by Store (2010 vs 2011 vs 2012)
yearly = df.groupby(["Store", "Year"])["Weekly_Sales"].sum().unstack(fill_value=0)
fig, ax = plt.subplots(figsize=(14, 6))
yearly.plot(kind="bar", ax=ax, width=0.8, color=COLORS[:3], edgecolor="white")
ax.set_title("Year-over-Year Sales by Store", fontsize=14, fontweight="bold")
ax.set_xlabel("Store Number")
ax.set_ylabel("Total Sales ($)")
ax.yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f"${x/1e6:.0f}M"))
ax.legend(title="Year")
ax.tick_params(axis="x", rotation=0)
plt.tight_layout()
plt.savefig(os.path.join(OUTPUT_DIR, "06_yoy_by_store.png"), dpi=150)
plt.close()
print("  ✓ 06_yoy_by_store.png")

# ── 6. Export Clean Data ─────────────────────────────────────
print(f"\nExporting cleaned data to {OUTPUT_FILE} ...")
df.to_excel(OUTPUT_FILE, index=False, sheet_name="Walmart_Sales")
print(f"  ✓ walmart_clean.xlsx ({len(df):,} rows)")

# Also export store summary
STORE_FILE = os.path.join(DATA_DIR, "walmart_store_summary.xlsx")
store_summary.to_excel(STORE_FILE, index=False, sheet_name="Store_Summary")
print(f"  ✓ walmart_store_summary.xlsx ({len(store_summary)} stores)")

print("\n✅ All done! Open walmart_clean.xlsx in Power BI to build your dashboard.")
