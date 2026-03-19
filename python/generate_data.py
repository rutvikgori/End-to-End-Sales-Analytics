"""
==========================================================
SYNTHETIC SALES DATA GENERATOR
==========================================================
Generates 120,000+ realistic retail transactions with
supporting dimension tables for a Sales Analytics project.

Output: CSV files in ../data/
==========================================================
"""

import os
import random
import numpy as np
import pandas as pd
from datetime import datetime, timedelta

# ── reproducibility ──────────────────────────────────────
random.seed(42)
np.random.seed(42)

# ── paths ────────────────────────────────────────────────
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_DIR = os.path.join(BASE_DIR, "data")
os.makedirs(DATA_DIR, exist_ok=True)


# =========================================================
# 1.  DIM_MARKETS
# =========================================================
markets_data = [
    ("MKT001", "New York Metro",       "United States"),
    ("MKT002", "Los Angeles Basin",    "United States"),
    ("MKT003", "Chicago Midwest",      "United States"),
    ("MKT004", "London Greater",       "United Kingdom"),
    ("MKT005", "Paris Île-de-France",  "France"),
    ("MKT006", "Frankfurt Rhine",      "Germany"),
    ("MKT007", "Mumbai Western",       "India"),
    ("MKT008", "Delhi NCR",            "India"),
    ("MKT009", "Tokyo Kanto",          "Japan"),
    ("MKT010", "Sydney Metro",         "Australia"),
    ("MKT011", "Toronto GTA",          "Canada"),
    ("MKT012", "São Paulo Metro",      "Brazil"),
    ("MKT013", "Dubai Emirates",       "UAE"),
    ("MKT014", "Singapore Central",    "Singapore"),
    ("MKT015", "Lagos Metro",          "Nigeria"),
]
df_markets = pd.DataFrame(markets_data, columns=["market_code", "market_name", "country"])

MARKET_REGION = {
    "United States": "North America",
    "Canada":        "North America",
    "United Kingdom":"Europe",
    "France":        "Europe",
    "Germany":       "Europe",
    "India":         "Asia-Pacific",
    "Japan":         "Asia-Pacific",
    "Australia":     "Asia-Pacific",
    "Singapore":     "Asia-Pacific",
    "Brazil":        "South America",
    "UAE":           "Middle East & Africa",
    "Nigeria":       "Middle East & Africa",
}


# =========================================================
# 2.  DIM_PRODUCTS   (80 products, 8 categories)
# =========================================================
categories = {
    "Electronics":      [("Wireless Earbuds",29,59), ("Bluetooth Speaker",35,79),
                         ("USB-C Hub",18,45), ("Portable Charger",12,29),
                         ("Smart Watch Band",8,19), ("Webcam HD",22,49),
                         ("LED Desk Lamp",15,35), ("Keyboard Mechanical",40,89),
                         ("Mouse Ergonomic",14,32), ("Monitor Riser",20,45)],
    "Apparel":          [("Cotton T-Shirt",5,19), ("Denim Jeans",18,49),
                         ("Running Shoes",25,69), ("Winter Jacket",30,89),
                         ("Baseball Cap",4,15), ("Silk Scarf",10,35),
                         ("Linen Shorts",8,29), ("Polo Shirt",7,25),
                         ("Yoga Pants",12,39), ("Leather Belt",9,28)],
    "Home & Kitchen":   [("Stainless Water Bottle",6,18), ("Cutting Board Bamboo",8,22),
                         ("Non-Stick Pan",12,34), ("Coffee Maker",35,79),
                         ("Blender Pro",28,65), ("Knife Set Chef",20,55),
                         ("Toaster 4-Slice",18,42), ("Spice Rack Rotating",10,28),
                         ("Silicone Spatula Set",4,12), ("Cast Iron Skillet",15,40)],
    "Sports & Outdoors":[("Yoga Mat Premium",10,29), ("Resistance Bands",5,15),
                         ("Camping Tent 2P",40,99), ("Hiking Backpack 40L",25,69),
                         ("Fitness Tracker",18,45), ("Jump Rope Speed",3,10),
                         ("Foam Roller",7,19), ("Water Bottle Sport",4,12),
                         ("Cycling Gloves",6,18), ("Swim Goggles",5,14)],
    "Beauty & Health":  [("Vitamin C Serum",8,24), ("Sunscreen SPF50",6,18),
                         ("Hair Dryer Ionic",20,52), ("Electric Toothbrush",15,39),
                         ("Face Moisturizer",9,28), ("Lip Balm Organic",2,7),
                         ("Shampoo Argan",5,16), ("Body Lotion Aloe",4,13),
                         ("Nail Polish Set",6,15), ("Massage Gun Mini",25,59)],
    "Books & Media":    [("Best Seller Novel",3,14), ("Cookbook Healthy",5,22),
                         ("Business Strategy",4,18), ("Sci-Fi Anthology",3,15),
                         ("Art History Guide",6,25), ("Children Picture Book",2,10),
                         ("Language Workbook",4,16), ("Travel Photography",8,30),
                         ("Self-Help Journal",3,12), ("Graphic Novel",5,20)],
    "Office Supplies":  [("Notebook Premium A5",2,8), ("Ballpoint Pen Set",3,10),
                         ("Desk Organizer",7,22), ("Whiteboard Magnetic",12,35),
                         ("Sticky Notes Pack",1,4), ("File Folders 50pk",4,12),
                         ("Stapler Heavy Duty",5,14), ("Tape Dispenser",2,6),
                         ("Paper Shredder Mini",18,45), ("Label Maker",15,38)],
    "Toys & Games":     [("Board Game Classic",8,25), ("Puzzle 1000pc",5,18),
                         ("Building Blocks Set",12,35), ("Remote Control Car",15,40),
                         ("Card Game Strategy",4,14), ("Plush Toy Bear",6,19),
                         ("Educational Globe",10,30), ("Art Supply Kit",7,22),
                         ("Science Experiment Set",9,28), ("Outdoor Kite Large",5,16)],
}

products_rows = []
pcode = 1
for cat, items in categories.items():
    for name, cost, sell in items:
        products_rows.append((f"PRD{pcode:04d}", name, cat, round(cost, 2), round(sell, 2)))
        pcode += 1

df_products = pd.DataFrame(products_rows,
                           columns=["product_code","product_name","category","cost_price","selling_price"])


# =========================================================
# 3.  DIM_CUSTOMERS   (500 customers)
# =========================================================
FIRST_NAMES = [
    "James","Mary","Robert","Patricia","John","Jennifer","Michael","Linda",
    "David","Elizabeth","William","Barbara","Richard","Susan","Joseph","Jessica",
    "Thomas","Sarah","Christopher","Karen","Charles","Lisa","Daniel","Nancy",
    "Arun","Priya","Wei","Mei","Ahmed","Fatima","Carlos","Sofia","Yuki","Hana",
    "Oliver","Charlotte","Liam","Emma","Noah","Ava","Ethan","Mia","Lucas","Zoe",
]
LAST_NAMES = [
    "Smith","Johnson","Williams","Brown","Jones","Garcia","Miller","Davis",
    "Rodriguez","Martinez","Hernandez","Lopez","Wilson","Anderson","Thomas",
    "Taylor","Moore","Jackson","Martin","Lee","Patel","Kumar","Singh","Chen",
    "Wang","Kim","Park","Tanaka","Suzuki","Müller","Schmidt","Silva","Santos",
]
CUSTOMER_TYPES = ["B2C", "B2B", "Enterprise", "Wholesale"]
CUSTOMER_TYPE_WEIGHTS = [0.55, 0.25, 0.12, 0.08]
REGIONS = list(set(MARKET_REGION.values()))

customers_rows = []
for i in range(1, 501):
    first = random.choice(FIRST_NAMES)
    last  = random.choice(LAST_NAMES)
    ctype = random.choices(CUSTOMER_TYPES, weights=CUSTOMER_TYPE_WEIGHTS, k=1)[0]
    region = random.choice(REGIONS)
    signup = datetime(2020, 1, 1) + timedelta(days=random.randint(0, 1460))
    customers_rows.append((
        f"CUS{i:04d}",
        f"{first} {last}",
        ctype,
        region,
        signup.strftime("%Y-%m-%d"),
    ))

df_customers = pd.DataFrame(customers_rows,
                             columns=["customer_code","customer_name","customer_type","region","signup_date"])


# =========================================================
# 4.  DIM_DATE   (2022-01-01 → 2025-12-31)
# =========================================================
date_range = pd.date_range(start="2022-01-01", end="2025-12-31", freq="D")
df_date = pd.DataFrame({
    "date":        date_range.strftime("%Y-%m-%d"),
    "year":        date_range.year,
    "month":       date_range.month,
    "month_name":  date_range.strftime("%B"),
    "quarter":     "Q" + date_range.quarter.astype(str),
    "day_of_week": date_range.strftime("%A"),
    "is_weekend":  (date_range.weekday >= 5).astype(int),
})


# =========================================================
# 5.  FACT_TRANSACTIONS   (120,000+ rows)
# =========================================================
NUM_TRANSACTIONS = 125_000
CURRENCIES_BY_COUNTRY = {
    "United States":"USD","Canada":"CAD","United Kingdom":"GBP",
    "France":"EUR","Germany":"EUR","India":"INR","Japan":"JPY",
    "Australia":"AUD","Brazil":"BRL","UAE":"AED","Singapore":"SGD",
    "Nigeria":"NGN",
}

# seasonal multiplier: higher sales in Q4 (holidays) and Q2 (summer)
def seasonal_weight(month):
    weights = {1:0.7, 2:0.7, 3:0.85, 4:0.9, 5:1.0, 6:1.05,
               7:0.95, 8:0.9, 9:0.95, 10:1.1, 11:1.3, 12:1.5}
    return weights.get(month, 1.0)

# year-over-year growth
YEAR_GROWTH = {2022: 1.0, 2023: 1.12, 2024: 1.28, 2025: 1.45}

product_codes = df_products["product_code"].tolist()
product_info  = df_products.set_index("product_code")[["cost_price","selling_price"]].to_dict("index")
customer_codes = df_customers["customer_code"].tolist()
market_codes   = df_markets["market_code"].tolist()
market_country = df_markets.set_index("market_code")["country"].to_dict()

# B2B / Enterprise customers order larger quantities
customer_type_map = df_customers.set_index("customer_code")["customer_type"].to_dict()
QTY_RANGES = {"B2C":(1,5), "B2B":(3,20), "Enterprise":(10,50), "Wholesale":(20,100)}

transactions = []
all_dates = date_range.tolist()

print("Generating transactions...")
for i in range(NUM_TRANSACTIONS):
    # pick a date weighted by seasonality & growth
    dt = random.choice(all_dates)
    accept_prob = seasonal_weight(dt.month) * YEAR_GROWTH.get(dt.year, 1.0) / 2.5
    while random.random() > accept_prob:
        dt = random.choice(all_dates)
        accept_prob = seasonal_weight(dt.month) * YEAR_GROWTH.get(dt.year, 1.0) / 2.5

    pcode  = random.choice(product_codes)
    ccode  = random.choice(customer_codes)
    mcode  = random.choice(market_codes)
    ctype  = customer_type_map[ccode]
    lo, hi = QTY_RANGES[ctype]
    qty    = random.randint(lo, hi)

    info   = product_info[pcode]
    sell_p = info["selling_price"]
    cost_p = info["cost_price"]

    # slight random price variation ±5 %
    variation   = random.uniform(0.95, 1.05)
    unit_sell   = round(sell_p * variation, 2)
    sales_amt   = round(unit_sell * qty, 2)
    cost_amt    = round(cost_p * qty, 2)
    profit      = round(sales_amt - cost_amt, 2)
    currency    = CURRENCIES_BY_COUNTRY.get(market_country[mcode], "USD")

    transactions.append((
        f"ORD-{i+1:06d}",
        pcode, ccode, mcode,
        dt.strftime("%Y-%m-%d"),
        qty, sales_amt, cost_amt, profit, currency,
    ))

df_transactions = pd.DataFrame(transactions, columns=[
    "order_id","product_code","customer_code","market_code",
    "order_date","sales_qty","sales_amount","cost_amount","profit","currency",
])

# =========================================================
# 6.  INJECT SOME MISSING / DIRTY DATA (for EDA cleaning)
# =========================================================
# ~0.5 % of sales_amount set to NaN
mask_amt = np.random.random(len(df_transactions)) < 0.005
df_transactions.loc[mask_amt, "sales_amount"] = np.nan

# ~0.3 % of sales_qty set to 0
mask_qty = np.random.random(len(df_transactions)) < 0.003
df_transactions.loc[mask_qty, "sales_qty"] = 0

# a few duplicate order_ids (~0.1 %)
dup_idx = np.random.choice(df_transactions.index, size=120, replace=False)
dup_rows = df_transactions.loc[dup_idx].copy()
dup_rows["order_id"] = dup_rows["order_id"].apply(lambda x: x + "-DUP")
df_transactions = pd.concat([df_transactions, dup_rows], ignore_index=True)

print(f"Total transactions generated: {len(df_transactions):,}")


# =========================================================
# 7.  SAVE TO CSV
# =========================================================
df_markets.to_csv(os.path.join(DATA_DIR, "markets.csv"), index=False)
df_products.to_csv(os.path.join(DATA_DIR, "products.csv"), index=False)
df_customers.to_csv(os.path.join(DATA_DIR, "customers.csv"), index=False)
df_date.to_csv(os.path.join(DATA_DIR, "date_dim.csv"), index=False)
df_transactions.to_csv(os.path.join(DATA_DIR, "transactions.csv"), index=False)

print(f"\n✅  Data saved to {DATA_DIR}")
print(f"    markets.csv      : {len(df_markets):>8,} rows")
print(f"    products.csv     : {len(df_products):>8,} rows")
print(f"    customers.csv    : {len(df_customers):>8,} rows")
print(f"    date_dim.csv     : {len(df_date):>8,} rows")
print(f"    transactions.csv : {len(df_transactions):>8,} rows")
