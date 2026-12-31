# scripts/authoring/urbancart.py
"""UrbanCart: the fictional e-commerce dataset of the Power BI Fundamentals course (course "pbi").

Everything is generated from a fixed seed (no hand edits): `build()` returns the raw files learners clean in
module 2, the clean star schema they model in modules 3-6, and helpers that compute every graded answer the
same way Power BI does (exact integer VND sums, then rounding half away from zero).

UrbanCart is invented for this course: no real company, customer or product.
"""

from __future__ import annotations

import datetime as dt
from dataclasses import dataclass
from decimal import ROUND_HALF_UP, Decimal

import numpy as np
import pandas as pd

SEED = 20261216

CHANNELS = pd.DataFrame(
    {"channel_id": [1, 2, 3, 4], "channel_name": ["Website", "App", "Marketplace", "Social"]}
)

CITY_REGION = {
    "Ho Chi Minh City": "South",
    "Can Tho": "South",
    "Ha Noi": "North",
    "Hai Phong": "North",
    "Da Nang": "Central",
    "Hue": "Central",
    "Nha Trang": "Central",
}
CITY_WEIGHTS = {
    "Ho Chi Minh City": 0.32,
    "Ha Noi": 0.28,
    "Da Nang": 0.10,
    "Hai Phong": 0.08,
    "Can Tho": 0.08,
    "Hue": 0.07,
    "Nha Trang": 0.07,
}
# Raw spellings of a city in customers_raw.xlsx -> canonical name (shown in the statement of pbi-104).
CITY_VARIANTS = {
    "HCM": "Ho Chi Minh City",
    "TP HCM": "Ho Chi Minh City",
    "Ho Chi Minh": "Ho Chi Minh City",
    "Hanoi": "Ha Noi",
    "HN": "Ha Noi",
    "Danang": "Da Nang",
}

FAMILY = ["Nguyen", "Tran", "Le", "Pham", "Hoang", "Huynh", "Phan", "Vu", "Vo", "Dang", "Bui", "Do", "Ho", "Ngo", "Duong", "Ly"]
FAMILY_W = [0.30, 0.11, 0.09, 0.07, 0.05, 0.05, 0.04, 0.04, 0.04, 0.03, 0.03, 0.03, 0.03, 0.03, 0.03, 0.03]
MIDDLE_M = ["Van", "Minh", "Duc", "Quoc", "Thanh", "Huu", "Gia", "Anh"]
MIDDLE_F = ["Thi", "Ngoc", "Thu", "Minh", "Bao", "Thanh", "Khanh", "Phuong"]
GIVEN_M = ["An", "Binh", "Cuong", "Dung", "Hai", "Hieu", "Hoang", "Huy", "Khoa", "Long", "Nam", "Phuc", "Quan", "Son", "Tam", "Thang", "Trung", "Tuan", "Viet", "Vinh"]
GIVEN_F = ["Anh", "Chi", "Diep", "Giang", "Ha", "Hanh", "Hoa", "Huong", "Lan", "Linh", "Mai", "My", "Nga", "Nhi", "Oanh", "Phuong", "Quynh", "Thao", "Trang", "Vy"]

# (category, price range in VND, popularity weight, [(subcategory, [product names])])
CATALOG = [
    ("Electronics", (350_000, 18_000_000), 0.24, [
        ("Audio", ["Wireless Earbuds", "Bluetooth Speaker", "Over-Ear Headphones"]),
        ("Wearables", ["Smartwatch", "Fitness Band", "Smart Ring"]),
        ("Accessories", ["Power Bank 20000mAh", "USB-C Hub", "Fast Charger 65W"]),
        ("Computing", ["Mechanical Keyboard", "Wireless Mouse", "27-inch Monitor"]),
    ]),
    ("Home & Kitchen", (120_000, 6_500_000), 0.22, [
        ("Cookware", ["Non-stick Frying Pan", "Stainless Steel Pot Set", "Chef Knife"]),
        ("Appliances", ["Air Fryer", "Electric Kettle", "Rice Cooker"]),
        ("Storage", ["Glass Food Containers", "Bamboo Shelf", "Vacuum Storage Bags"]),
        ("Decor", ["LED Desk Lamp", "Scented Candle Set", "Linen Cushion Cover"]),
    ]),
    ("Fashion", (150_000, 2_800_000), 0.21, [
        ("Tops", ["Cotton T-Shirt", "Linen Shirt", "Hoodie"]),
        ("Bottoms", ["Slim Jeans", "Chino Pants", "Pleated Skirt"]),
        ("Footwear", ["Running Sneakers", "Leather Loafers", "Sandals"]),
        ("Bags", ["Canvas Tote Bag", "Laptop Backpack", "Crossbody Bag"]),
    ]),
    ("Beauty", (90_000, 1_600_000), 0.19, [
        ("Skincare", ["Vitamin C Serum", "Sunscreen SPF50", "Hydrating Toner"]),
        ("Makeup", ["Matte Lipstick", "Cushion Foundation", "Brow Pencil"]),
        ("Haircare", ["Argan Hair Oil", "Repair Shampoo", "Hair Dryer"]),
        ("Fragrance", ["Eau de Parfum 50ml", "Body Mist", "Travel Perfume Set"]),
    ]),
    ("Sports", (150_000, 9_000_000), 0.14, [
        ("Fitness", ["Yoga Mat", "Adjustable Dumbbells", "Resistance Bands"]),
        ("Outdoor", ["Camping Tent 2P", "Trekking Poles", "Insulated Bottle"]),
        ("Cycling", ["Bike Helmet", "Cycling Gloves", "Bike Light Set"]),
        ("Team Sports", ["Football", "Badminton Racket", "Basketball"]),
    ]),
]
PRICES = {
    "Wireless Earbuds": 1_290_000,
    "Bluetooth Speaker": 1_590_000,
    "Over-Ear Headphones": 2_490_000,
    "Smartwatch": 4_990_000,
    "Fitness Band": 890_000,
    "Smart Ring": 6_490_000,
    "Power Bank 20000mAh": 590_000,
    "USB-C Hub": 690_000,
    "Fast Charger 65W": 450_000,
    "Mechanical Keyboard": 1_890_000,
    "Wireless Mouse": 390_000,
    "27-inch Monitor": 5_990_000,
    "Non-stick Frying Pan": 420_000,
    "Stainless Steel Pot Set": 1_350_000,
    "Chef Knife": 560_000,
    "Air Fryer": 2_190_000,
    "Electric Kettle": 490_000,
    "Rice Cooker": 1_690_000,
    "Glass Food Containers": 320_000,
    "Bamboo Shelf": 780_000,
    "Vacuum Storage Bags": 180_000,
    "LED Desk Lamp": 450_000,
    "Scented Candle Set": 260_000,
    "Linen Cushion Cover": 150_000,
    "Cotton T-Shirt": 199_000,
    "Linen Shirt": 459_000,
    "Hoodie": 549_000,
    "Slim Jeans": 629_000,
    "Chino Pants": 499_000,
    "Pleated Skirt": 389_000,
    "Running Sneakers": 1_590_000,
    "Leather Loafers": 1_290_000,
    "Sandals": 349_000,
    "Canvas Tote Bag": 229_000,
    "Laptop Backpack": 790_000,
    "Crossbody Bag": 690_000,
    "Vitamin C Serum": 420_000,
    "Sunscreen SPF50": 290_000,
    "Hydrating Toner": 250_000,
    "Matte Lipstick": 220_000,
    "Cushion Foundation": 480_000,
    "Brow Pencil": 120_000,
    "Argan Hair Oil": 310_000,
    "Repair Shampoo": 190_000,
    "Hair Dryer": 890_000,
    "Eau de Parfum 50ml": 1_450_000,
    "Body Mist": 260_000,
    "Travel Perfume Set": 690_000,
    "Yoga Mat": 390_000,
    "Adjustable Dumbbells": 2_450_000,
    "Resistance Bands": 180_000,
    "Camping Tent 2P": 1_750_000,
    "Trekking Poles": 650_000,
    "Insulated Bottle": 290_000,
    "Bike Helmet": 890_000,
    "Cycling Gloves": 250_000,
    "Bike Light Set": 350_000,
    "Football": 420_000,
    "Badminton Racket": 1_150_000,
    "Basketball": 560_000,
}

BRANDS = ["Voltix", "Nordly", "Kaze", "Mira", "Orbis", "Lumo"]

# Monthly demand index (Tet dip in February, mid-year sale in June, 11.11 / 12.12 peaks).
MONTH_INDEX = {1: 1.0, 2: 0.78, 3: 0.95, 4: 0.95, 5: 1.0, 6: 1.18, 7: 0.98, 8: 1.0, 9: 1.03, 10: 1.08, 11: 1.62, 12: 1.48}
ORDERS_PER_YEAR = {2024: 5200, 2025: 6650}
CHANNEL_W = {2024: [0.35, 0.30, 0.25, 0.10], 2025: [0.28, 0.36, 0.26, 0.10],
             2026: [0.24, 0.41, 0.26, 0.09]}  # 2026: Intermediate Power BI only (urbancart2.py)
QTY = ([1, 2, 3, 4, 5, 6, 7, 8], [0.60, 0.22, 0.09, 0.04, 0.025, 0.012, 0.008, 0.005])
DISCOUNT = ([0, 5, 10, 15, 20], [0.45, 0.20, 0.18, 0.10, 0.07])
STATUS = (["Completed", "Cancelled", "Returned"], [0.88, 0.08, 0.04])
# Raw spellings of each status in orders_raw.csv (cleaned with Trim + Capitalize Each Word).
STATUS_RAW = {
    "Completed": ["Completed", "completed", " Completed ", "COMPLETED", "Completed "],
    "Cancelled": ["Cancelled", "cancelled", "CANCELLED", " Cancelled"],
    "Returned": ["Returned", "returned ", "RETURNED"],
}
RAW_END = dt.date(2025, 9, 30)  # orders_raw.csv: 2024-01-01 .. 2025-09-30; orders_2025_q4.csv: Oct-Dec 2025
N_DUPLICATES = 120
N_BLANK_DISCOUNT = 85
N_CUSTOMERS = 1500
N_BLANK_CITY = 40


@dataclass
class UrbanCart:
    channels: pd.DataFrame
    products: pd.DataFrame
    customers: pd.DataFrame  # clean dim_customer
    customers_raw: pd.DataFrame
    orders: pd.DataFrame  # clean fact_orders (all statuses)
    orders_raw: pd.DataFrame  # 2024-01 .. 2025-09, duplicates + messy status + blank discounts
    orders_q4: pd.DataFrame  # 2025-10 .. 2025-12, same layout as orders_raw (clean rows)


def _round1000(x: float) -> int:
    return int(round(x / 1000.0)) * 1000


def _products(rng: np.random.Generator) -> pd.DataFrame:
    rows = []
    n = 0
    for category, _price_range, _w, subs in CATALOG:
        for sub, names in subs:
            for name in names:
                n += 1
                price = PRICES[name]
                cost = _round1000(price * rng.uniform(0.55, 0.80))
                rows.append(
                    {
                        "product_id": f"P{n:03d}",
                        "product_name": name,
                        "category": category,
                        "subcategory": sub,
                        "brand": BRANDS[int(rng.integers(len(BRANDS)))],
                        "unit_cost": cost,
                        "list_price": price,
                    }
                )
    return pd.DataFrame(rows)


def _customers(rng: np.random.Generator, n_customers: int = N_CUSTOMERS, n_blank: int = N_BLANK_CITY) -> pd.DataFrame:
    cities = list(CITY_WEIGHTS)
    rows = []
    for i in range(1, n_customers + 1):
        female = rng.random() < 0.56
        family = FAMILY[int(rng.choice(len(FAMILY), p=np.array(FAMILY_W) / sum(FAMILY_W)))]
        middle = (MIDDLE_F if female else MIDDLE_M)[int(rng.integers(8))]
        given = (GIVEN_F if female else GIVEN_M)[int(rng.integers(20))]
        city = cities[int(rng.choice(len(cities), p=list(CITY_WEIGHTS.values())))]
        signup = dt.date(2022, 1, 1) + dt.timedelta(days=int(rng.integers(0, 730)))
        rows.append(
            {
                "customer_id": f"C{i:04d}",
                "full_name": f"{family} {middle} {given}",
                "gender": "Female" if female else "Male",
                "birth_year": int(rng.integers(1970, 2006)),
                "city": city,
                "region": CITY_REGION[city],
                "segment": "Business" if rng.random() < 0.15 else "Consumer",
                "signup_date": signup,
            }
        )
    df = pd.DataFrame(rows)
    blank = rng.choice(n_customers, size=n_blank, replace=False)
    df.loc[blank, "city"] = "Unknown"
    df.loc[blank, "region"] = "Unknown"
    return df


def _messy_name(rng: np.random.Generator, name: str) -> str:
    style = int(rng.choice(4, p=[0.35, 0.25, 0.25, 0.15]))
    if style == 0:
        out = name
    elif style == 1:
        out = name.upper()
    elif style == 2:
        out = name.lower()
    else:  # mixed: family upper, rest lower ("NGUYEN minh anh")
        parts = name.split(" ")
        out = " ".join([parts[0].upper(), *[p.lower() for p in parts[1:]]])
    if rng.random() < 0.30:
        out = " " * int(rng.integers(1, 3)) + out + " " * int(rng.integers(0, 3))
    return out


def _customers_raw(rng: np.random.Generator, customers: pd.DataFrame) -> pd.DataFrame:
    reverse: dict[str, list[str]] = {}
    for variant, canonical in CITY_VARIANTS.items():
        reverse.setdefault(canonical, []).append(variant)
    raw = customers.drop(columns=["region"]).copy()
    raw["full_name"] = [_messy_name(rng, n) for n in raw["full_name"]]
    cities = []
    for c in raw["city"]:
        if c == "Unknown":
            cities.append(None)
        elif c in reverse and rng.random() < 0.35:
            cities.append(reverse[c][int(rng.integers(len(reverse[c])))])
        else:
            cities.append(c)
    raw["city"] = cities
    return raw


def _orders(rng: np.random.Generator, products: pd.DataFrame, customers: pd.DataFrame, scale: float = 1.0,
            years: dict[int, int] | None = None) -> pd.DataFrame:
    cat_w = {c: w for c, _r, w, _s in CATALOG}
    pw = products["category"].map(cat_w).to_numpy(dtype=float)
    # cheaper products sell more often inside a category
    pw = pw / np.sqrt(products["list_price"].to_numpy(dtype=float) / 1e5)
    pw = pw / pw.sum()
    cust_w = rng.gamma(1.2, 1.0, size=len(customers))
    cust_w = cust_w / cust_w.sum()
    rows = []
    for year, total in (years or ORDERS_PER_YEAR).items():
        idx = np.array([MONTH_INDEX[m] for m in range(1, 13)])
        per_month = np.round(total * scale * idx / idx.sum()).astype(int)
        for month in range(1, 13):
            days = (dt.date(year + (month == 12), month % 12 + 1, 1) - dt.date(year, month, 1)).days
            for _ in range(per_month[month - 1]):
                day = int(rng.integers(1, days + 1))
                # double-day sales: extra mass on 11/11 and 12/12
                if month in (11, 12) and rng.random() < 0.12:
                    day = month
                order_date = dt.date(year, month, day)
                p = int(rng.choice(len(products), p=pw))
                status = STATUS[0][int(rng.choice(3, p=STATUS[1]))]
                rows.append(
                    {
                        "order_date": order_date,
                        "customer_id": customers["customer_id"].iat[int(rng.choice(len(customers), p=cust_w))],
                        "product_id": products["product_id"].iat[p],
                        "channel_id": int(rng.choice(4, p=CHANNEL_W[year])) + 1,
                        "quantity": int(rng.choice(QTY[0], p=QTY[1])),
                        "unit_price": int(products["list_price"].iat[p]),
                        "discount_pct": int(rng.choice(DISCOUNT[0], p=DISCOUNT[1])),
                        "status": status,
                        "ship_days": None if status == "Cancelled" else int(rng.integers(1, 6)),
                    }
                )
    df = pd.DataFrame(rows).sort_values("order_date", kind="stable").reset_index(drop=True)
    df.insert(0, "order_id", [f"UC{100001 + i}" for i in range(len(df))])
    df["ship_date"] = [
        None if pd.isna(d) else o + dt.timedelta(days=int(d)) for o, d in zip(df["order_date"], df["ship_days"])
    ]
    df = df.drop(columns=["ship_days"])
    df["sales_amount"] = (df["quantity"] * df["unit_price"] * (100 - df["discount_pct"]) // 100).astype("int64")
    assert ((df["quantity"] * df["unit_price"] * (100 - df["discount_pct"])) % 100 == 0).all()
    cost = products.set_index("product_id")["unit_cost"]
    df["cost_amount"] = (df["quantity"] * df["product_id"].map(cost)).astype("int64")
    cols = ["order_id", "order_date", "ship_date", "customer_id", "product_id", "channel_id", "quantity",
            "unit_price", "discount_pct", "status", "sales_amount", "cost_amount"]
    return df[cols]


RAW_COLS = ["order_id", "order_date", "ship_date", "customer_id", "product_id", "channel_id", "quantity",
            "unit_price", "discount_pct", "status"]


def _orders_raw(rng: np.random.Generator, orders: pd.DataFrame, scale: float = 1.0) -> tuple[pd.DataFrame, pd.DataFrame]:
    raw = orders[orders["order_date"] <= RAW_END][RAW_COLS].copy().astype({"discount_pct": "object"})
    q4 = orders[orders["order_date"] > RAW_END][RAW_COLS].copy()
    raw["status"] = [
        STATUS_RAW[s][0] if rng.random() < 0.7 else STATUS_RAW[s][int(rng.integers(len(STATUS_RAW[s])))]
        for s in raw["status"]
    ]
    zero = raw.index[raw["discount_pct"] == 0].to_numpy()
    blank = rng.choice(zero, size=max(3, round(N_BLANK_DISCOUNT * scale)), replace=False)
    raw.loc[blank, "discount_pct"] = None
    dups = raw.loc[rng.choice(raw.index.to_numpy(), size=max(3, round(N_DUPLICATES * scale)), replace=False)]
    raw = pd.concat([raw, dups]).sort_values(["order_date", "order_id"], kind="stable").reset_index(drop=True)
    return raw, q4.reset_index(drop=True)


def build(seed: int = SEED, scale: float = 1.0) -> UrbanCart:
    """The UrbanCart dataset. `scale` shrinks it (orders, customers, raw-file defects) for the problems' test data;
    another `seed` gives a different company of the same shape (hidden tests)."""
    rng = np.random.default_rng(seed)
    products = _products(rng)
    n_cust = max(60, round(N_CUSTOMERS * min(1.0, scale * 1.6)))
    customers = _customers(rng, n_cust, max(4, round(N_BLANK_CITY * n_cust / N_CUSTOMERS)))
    customers_raw = _customers_raw(rng, customers)
    orders = _orders(rng, products, customers, scale)
    orders_raw, orders_q4 = _orders_raw(rng, orders, scale)
    return UrbanCart(CHANNELS.copy(), products, customers, customers_raw, orders, orders_raw, orders_q4)


def date_table(start: dt.date = dt.date(2024, 1, 1), end: dt.date = dt.date(2025, 12, 31)) -> pd.DataFrame:
    """dim_date: one row per day (the marked date table of the course)."""
    days = [start + dt.timedelta(days=i) for i in range((end - start).days + 1)]
    return pd.DataFrame({
        "date": days,
        "year": [d.year for d in days],
        "quarter": [f"Q{(d.month - 1) // 3 + 1}" for d in days],
        "month": [d.month for d in days],
        "month_name": [d.strftime("%b") for d in days],
    })


# ---------------------------------------------------------------------------------------------- answers
def round_half_up(value: float | Decimal, decimals: int) -> Decimal:
    """Power BI / Excel rounding (half away from zero for positive numbers)."""
    q = Decimal(1).scaleb(-decimals)
    return Decimal(str(value)).quantize(q, rounding=ROUND_HALF_UP)


def pct(num: float, den: float, decimals: int = 2) -> Decimal:
    return round_half_up(Decimal(int(num)) * 100 / Decimal(int(den)), decimals)
