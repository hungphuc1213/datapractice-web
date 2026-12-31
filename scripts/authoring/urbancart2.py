# scripts/authoring/urbancart2.py
"""UrbanCart, one year later: the dataset of Intermediate Power BI (course "pbii", decision 2026-12-28).

Same fictional company and generator as urbancart.py (Power BI Fundamentals), whose tables stay untouched. Added here:
orders of January-June 2026 (the year is not over), revenue targets by month and region, customer tags (a customer
has several: many-to-many), the cost of every product over time, refunds, and two report-style files to reshape.
Everything comes from the seed; nothing is typed by hand.
"""

from __future__ import annotations

import datetime as dt

import numpy as np
import pandas as pd

import urbancart as uc

LAST_ORDER = dt.date(2026, 6, 30)
OPEN_END = dt.date(2099, 12, 31)  # valid_to of the current version in cost_history
REGIONS = ["Central", "North", "South"]
MONTHS = ["jan", "feb", "mar", "apr", "may", "jun", "jul", "aug", "sep", "oct", "nov", "dec"]
TAGS = [(1, "Newsletter", 0.42), (2, "Loyalty Club", 0.30), (3, "Student", 0.16), (4, "Corporate Gift", 0.10)]
WAREHOUSES = ["Binh Duong", "Da Nang", "Hung Yen"]


def _orders_2026(rng: np.random.Generator, base: uc.UrbanCart, scale: float) -> pd.DataFrame:
    new = uc._orders(rng, base.products, base.customers, scale, years={2026: 7900})
    # Dormant customers: about a quarter of the customers buy nothing in 2026.
    quiet = set(rng.choice(base.customers["customer_id"], size=len(base.customers) // 4, replace=False))
    new = new[(new["order_date"] <= LAST_ORDER) & ~new["customer_id"].isin(quiet)].reset_index(drop=True)
    new["order_id"] = [f"UC{200001 + i}" for i in range(len(new))]
    return new


def _targets(rng: np.random.Generator, orders: pd.DataFrame, customers: pd.DataFrame) -> pd.DataFrame:
    """fact_target: one row per month and region, 2025-01 .. 2026-12, in whole millions."""
    done = orders[orders["status"] == "Completed"].merge(customers[["customer_id", "region"]], on="customer_id")
    key = [(d.year, d.month) for d in done["order_date"]]
    actual = done.groupby([pd.Series(key, index=done.index), "region"])["sales_amount"].sum()
    rows = []
    for year in (2025, 2026):
        for month in range(1, 13):
            for region in REGIONS:
                known = actual.get(((year, month), region), 0)
                if not known:  # the future: last year plus growth
                    known = 1.18 * actual.get(((year - 1, month), region), 20_000_000)
                amount = max(5, round(known * rng.uniform(0.86, 1.16) / 1e6)) * 1_000_000
                rows.append({"month_start": dt.date(year, month, 1), "region": region, "target_amount": amount})
    return pd.DataFrame(rows)


def _cost_history(rng: np.random.Generator, products: pd.DataFrame) -> pd.DataFrame:
    """cost_history: one row per product and period; the last version is the current unit_cost of dim_product."""
    rows = []
    for p in products.itertuples():
        n = int(rng.choice([1, 2, 3], p=[0.25, 0.45, 0.30]))
        days = sorted(int(x) for x in rng.choice(np.arange(60, 860), size=n - 1, replace=False))
        starts = [dt.date(2024, 1, 1), *[dt.date(2024, 1, 1) + dt.timedelta(days=d) for d in days]]
        cost = float(p.unit_cost)
        costs = [int(p.unit_cost)]
        for _ in range(n - 1):  # older versions were cheaper
            cost *= rng.uniform(0.80, 0.94)
            costs.insert(0, max(1000, int(round(cost / 1000)) * 1000))
        for i, start in enumerate(starts):
            end = starts[i + 1] - dt.timedelta(days=1) if i + 1 < n else OPEN_END
            rows.append({"product_id": p.product_id, "unit_cost": costs[i], "valid_from": start, "valid_to": end})
    return pd.DataFrame(rows)


def _refunds(rng: np.random.Generator, orders: pd.DataFrame) -> pd.DataFrame:
    """refunds: one or two payments per returned order (the bank pays large refunds in two parts)."""
    rows = []
    for o in orders[orders["status"] == "Returned"].itertuples():
        share = float(rng.choice([1.0, 1.0, 0.8, 0.5]))
        total = int(o.sales_amount * share) // 1000 * 1000
        parts = [total]
        if rng.random() < 0.45:
            first = int(round(total * 0.6 / 1000)) * 1000
            parts = [first, total - first]
        for part in parts:
            rows.append({"order_id": o.order_id, "refund_date": o.order_date + dt.timedelta(days=int(rng.integers(6, 25))),
                         "refund_amount": part})
    df = pd.DataFrame(rows).sort_values("refund_date", kind="stable").reset_index(drop=True)
    df.insert(0, "refund_id", [f"R{i + 1:04d}" for i in range(len(df))])
    return df


def _targets_wide(targets: pd.DataFrame) -> pd.DataFrame:
    """targets_2026: the planning file, one column per month."""
    rows = []
    for region in REGIONS:
        t = targets[(targets["region"] == region) & targets["month_start"].map(lambda d: d.year == 2026)]
        rows.append({"region": region, **{m: int(v) for m, v in zip(MONTHS, t["target_amount"])}})
    return pd.DataFrame(rows)


def _stock_report(rng: np.random.Generator, products: pd.DataFrame) -> pd.DataFrame:
    """stock_report: a printed report. The warehouse is written once per block, each block ends with a Total row,
    and a category a warehouse does not store has empty cells."""
    cats = list(dict.fromkeys(products["category"]))
    rows = []
    for w_i, w in enumerate(WAREHOUSES):
        block = []
        skipped = int(rng.integers(len(cats))) if w_i else -1
        for i, c in enumerate(cats):
            level = float(rng.integers(120, 900))
            vals = [None if i == skipped else int(level * rng.uniform(0.7, 1.3)) for _ in range(6)]
            block.append({"warehouse": w if i == 0 else None, "category": c, **dict(zip(MONTHS[:6], vals))})
        total = {m: sum(b[m] or 0 for b in block) for m in MONTHS[:6]}
        rows += [*block, {"warehouse": None, "category": "Total", **total}]
    return pd.DataFrame(rows).astype({m: "Int64" for m in MONTHS[:6]})


METRICS = ["Revenue", "Orders", "Average Order Value"]
STAFF = ["an.nguyen", "lan.pham", "minh.do", "quang.le", "thu.ho"]


def _stock(rng: np.random.Generator, products: pd.DataFrame) -> pd.DataFrame:
    """fact_stock: units on hand per category, counted on the last working day of each month, 2025-01 .. 2026-06."""
    rows = []
    for category in dict.fromkeys(products["category"]):
        level = float(rng.integers(400, 1500))
        for i in range(18):
            year, month = 2025 + i // 12, i % 12 + 1
            day = dt.date(year + month // 12, month % 12 + 1, 1) - dt.timedelta(days=1)
            while day.weekday() > 4:
                day -= dt.timedelta(days=1)
            level = max(150.0, level * rng.uniform(0.82, 1.2))
            rows.append({"count_date": day, "category": category, "stock_units": int(level)})
    return pd.DataFrame(rows).sort_values(["count_date", "category"], kind="stable").reset_index(drop=True)


def _user_access(rng: np.random.Generator) -> pd.DataFrame:
    """user_access: who may see which region. One director sees everything, one manager covers two regions."""
    r = [REGIONS[i] for i in rng.permutation(3)]
    grants = [[*REGIONS, "Unknown"], [r[0]], [r[1]], [r[0], r[2]], [r[2]]]
    return pd.DataFrame([(f"{who}@urbancart.example", region) for who, regions in zip(STAFF, grants) for region in regions], columns=["email", "region"])


def date_table() -> pd.DataFrame:
    d = uc.date_table(dt.date(2024, 1, 1), dt.date(2026, 12, 31))
    d["month_start"] = [x.replace(day=1) for x in d["date"]]
    return d


def frames(seed: int, scale: float) -> dict[str, pd.DataFrame]:
    base = uc.build(seed, scale)
    rng = np.random.default_rng([seed, 2026])  # its own stream: the Fundamentals tables do not change
    late = _orders_2026(rng, base, scale)
    orders = pd.concat([base.orders, late], ignore_index=True)
    targets = _targets(rng, orders, base.customers)
    tags = [(c, tid) for c in base.customers["customer_id"] for tid, _n, p in TAGS if rng.random() < p]
    raw = late[["order_id", "order_date", "customer_id", "channel_id", "status"]].copy()
    raw["status"] = [uc.STATUS_RAW[s][0] if rng.random() < 0.7 else uc.STATUS_RAW[s][int(rng.integers(len(uc.STATUS_RAW[s])))]
                     for s in raw["status"]]
    extra = np.random.default_rng([seed, 4])  # topics 4-7: a stream of its own again
    names = dict(zip(uc.CHANNELS["channel_id"], uc.CHANNELS["channel_name"]))
    raw.insert(3, "channel", raw.pop("channel_id").map(names))
    return {
        "fact_orders": orders, "dim_customer": base.customers, "dim_product": base.products, "dim_channel": base.channels,
        "dim_date": date_table(), "fact_target": targets,
        "dim_tag": pd.DataFrame([(t, n) for t, n, _ in TAGS], columns=["tag_id", "tag_name"]),
        "bridge_customer_tag": pd.DataFrame(tags, columns=["customer_id", "tag_id"]),
        "cost_history": _cost_history(rng, base.products),
        "refunds": _refunds(rng, orders), "targets_2026": _targets_wide(targets),
        "stock_report": _stock_report(rng, base.products), "orders_2026_raw": raw,
        "fact_stock": _stock(extra, base.products), "user_access": _user_access(extra),
        "metric_list": pd.DataFrame({"metric_name": METRICS, "sort_order": [1, 2, 3]}),
    }
