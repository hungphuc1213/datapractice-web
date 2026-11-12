"""Generate visible / hidden_1 / hidden_2 datasets for SQL problems sql-001..sql-013.

Usage:
    python scripts/authoring/gen_sql_datasets.py [--root problems]

Problems live in topic folders (problems/<topic>/<slug>/); PROBLEM_TABLES keys are
"<topic>/<slug>" paths relative to --root.

- visible  : small hand-crafted data shown to learners.
- hidden_1 : hand-crafted edge cases (orphan FK, NULL FK, ties, month/year boundaries...).
- hidden_2 : large random data (fixed seed) to catch logic errors and slow solutions.

All data is synthetic and in English. Money amounts are whole US dollars.
Output is deterministic (seeded), so re-running produces identical CSVs. NULL is written as an empty field.
"""
from __future__ import annotations

import argparse
import csv
import random
from datetime import date, timedelta
from pathlib import Path

# ---------------------------------------------------------------------------
# Table schemas (column order matters for CSV headers)
# ---------------------------------------------------------------------------
COLUMNS = {
    "users": ["user_id", "full_name", "city", "signup_date", "referrer_id"],
    "merchants": ["merchant_id", "merchant_name", "category"],
    "transactions": ["txn_id", "user_id", "merchant_id", "txn_date", "amount", "status"],
    "orders_online": ["store_id", "order_date", "amount"],
    "orders_offline": ["store_id", "order_date", "amount"],
    "traffic_app": ["customer_id", "visit_date"],
    "traffic_web": ["customer_id", "visit_date"],
    "dept_budget": ["department", "budget"],
    "dept_actual": ["department", "actual_spend"],
}

# Which tables each problem uses
PROBLEM_TABLES = {
    "joins-and-unions/sql-001-revenue-by-category": ["transactions", "merchants"],
    "joins-and-unions/sql-002-users-without-success-txn": ["users", "transactions"],
    "joins-and-unions/sql-003-spending-per-user": ["users", "transactions"],
    "joins-and-unions/sql-004-referral-self-join": ["users"],
    "joins-and-unions/sql-005-combine-sales-channels": ["orders_online", "orders_offline"],
    "joins-and-unions/sql-006-monthly-unique-visitors": ["traffic_app", "traffic_web"],
    "joins-and-unions/sql-007-budget-vs-actual": ["dept_budget", "dept_actual"],
    "subqueries-and-ctes/sql-008-above-average-txn": ["transactions"],
    "subqueries-and-ctes/sql-009-above-user-average": ["transactions"],
    "subqueries-and-ctes/sql-010-merchants-above-avg-revenue": ["transactions", "merchants"],
    "subqueries-and-ctes/sql-011-top3-spenders-rank": ["users", "transactions"],
    "cohort-and-rfm-analysis/sql-012-monthly-cohort-retention": ["transactions"],
    "cohort-and-rfm-analysis/sql-013-rfm-scores": ["transactions"],
}

N = None  # NULL marker

# ---------------------------------------------------------------------------
# Digital wallet dataset: visible
# ---------------------------------------------------------------------------
EW_VISIBLE = {
    "users": [
        (1, "Alice Carter", "New York", "2025-11-03", N),
        (2, "Ben Thompson", "Chicago", "2025-11-10", 1),
        (3, "Chloe Lee", "New York", "2025-11-21", 1),
        (4, "Daniel Price", "Seattle", "2025-12-02", 2),
        (5, "Grace Hall", "Chicago", "2025-12-15", N),
        (6, "Hannah Wood", "New York", "2026-01-05", 3),
        (7, "Kevin Ross", "Austin", "2026-01-18", 5),
        (8, "Laura Bell", "New York", "2026-02-01", N),
        (9, "Mason Diaz", "Chicago", "2026-02-14", 2),
        (10, "Nina Patel", "Seattle", "2026-02-20", 4),
    ],
    "merchants": [
        (101, "Morning Dew Bistro", "F&B"),
        (102, "Cloud Kitchen", "F&B"),
        (103, "Green Market", "Grocery"),
        (104, "Star Electronics", "Electronics"),
        (105, "Sunshine Cinema", "Entertainment"),
        (106, "Golden Page Books", "Books"),
    ],
    "transactions": [
        (1001, 1, 101, "2025-11-05", 45, "success"),
        (1002, 1, 103, "2025-11-20", 320, "success"),
        (1003, 2, 102, "2025-11-12", 150, "success"),
        (1004, 3, 104, "2025-11-28", 4500, "success"),
        (1005, 2, 101, "2025-12-01", 55, "success"),
        (1006, 1, 105, "2025-12-06", 180, "success"),
        (1007, 4, 103, "2025-12-05", 250, "failed"),
        (1008, 4, 103, "2025-12-05", 250, "success"),
        (1009, 5, 102, "2025-12-20", 210, "success"),
        (1010, 3, 101, "2025-12-22", 39, "success"),
        (1011, 2, 104, "2026-01-03", 2990, "success"),
        (1012, 6, 101, "2026-01-06", 49, "success"),
        (1013, 1, 103, "2026-01-10", 410, "success"),
        (1014, 7, 105, "2026-01-19", 160, "success"),
        (1015, 5, 102, "2026-01-25", 95, "refunded"),
        (1016, 6, 103, "2026-02-02", 275, "success"),
        (1017, 4, 101, "2026-02-04", 42, "success"),
        (1018, 9, 102, "2026-02-15", 130, "success"),
        (1019, 10, 104, "2026-02-21", 7990, "failed"),
        (1020, 3, 105, "2026-02-22", 200, "success"),
        (1021, 2, 103, "2026-02-25", 365, "success"),
        (1022, 1, 101, "2026-02-26", 45, "success"),
        (1023, 7, 102, "2026-02-27", 88, "failed"),
        (1024, 9, 101, "2026-02-28", 52, "success"),
    ],
}

# ---------------------------------------------------------------------------
# Digital wallet dataset: hidden_1 (hand-crafted edge cases)
#   - merchant_id 999 does not exist (orphan FK)
#   - txn 5026 has NULL user_id
#   - user 204 referrer 77 does not exist; users 208, 212 have no txn
#   - user 209 has only failed/refunded txns
#   - user 205: first txn FAILED in Nov, first success in Dec (cohort trap)
#   - 2025-12-31 -> 2026-01-01 and 2026-01-31 -> 2026-02-01 boundaries
#   - top spenders: 9,000 / 7,000 / 5,000 / 5,000 USD (tie at rank 3)
#   - huge failed txns (9,900 and 12,000 USD) distort averages if status is ignored
# ---------------------------------------------------------------------------
EW_HIDDEN_1 = {
    "users": [
        (201, "Tina Lopez", "New York", "2025-10-02", N),
        (202, "Peter Mills", "Chicago", "2025-10-15", 201),
        (203, "Quinn Turner", "Seattle", "2025-10-30", 201),
        (204, "Sam Howard", "New York", "2025-11-11", 77),
        (205, "Tom Chase", "Austin", "2025-11-29", 202),
        (206, "Uma Kelly", "New York", "2025-12-08", N),
        (207, "Vera Lane", "Chicago", "2025-12-31", 203),
        (208, "Xavier Ortiz", "New York", "2026-01-01", N),
        (209, "Yara Malik", "Seattle", "2026-01-20", 206),
        (210, "Brandon Tate", "New York", "2026-02-03", 209),
        (211, "Chris Quinn", "Chicago", "2026-02-17", N),
        (212, "Derek Lucas", "New York", "2026-03-01", 211),
    ],
    "merchants": [
        (301, "Pink Cloud Bubble Tea", "F&B"),
        (302, "Old Town Noodles", "F&B"),
        (303, "Fresh Market 24h", "Grocery"),
        (304, "Blue Mountain Tech", "Electronics"),
        (305, "Shape Up Gym", "Fitness"),
        (306, "Coast to Coast Bus", "Travel"),
        (307, "Bloom Florist", "Gifts"),
    ],
    "transactions": [
        (5001, 201, 304, "2025-10-05", 6000, "success"),
        (5002, 201, 303, "2025-11-30", 1500, "success"),
        (5003, 201, 301, "2025-12-31", 500, "success"),
        (5004, 201, 306, "2026-01-01", 1000, "success"),
        (5005, 202, 306, "2025-10-20", 3500, "success"),
        (5006, 202, 304, "2025-10-21", 3500, "success"),
        (5007, 202, 302, "2025-11-15", 80, "failed"),
        (5008, 203, 301, "2026-01-31", 2000, "success"),
        (5009, 203, 303, "2026-02-01", 3000, "success"),
        (5010, 205, 305, "2025-12-01", 5000, "success"),
        (5011, 205, 304, "2025-11-29", 9900, "failed"),
        (5012, 206, 301, "2025-12-10", 1000, "success"),
        (5013, 206, 302, "2026-01-15", 1000, "success"),
        (5014, 206, 303, "2026-03-02", 1000, "success"),
        (5015, 204, 303, "2025-11-12", 400, "success"),
        (5016, 204, 303, "2025-11-25", 800, "success"),
        (5017, 207, 301, "2025-12-31", 60, "success"),
        (5018, 207, 302, "2026-01-02", 75, "success"),
        (5019, 209, 304, "2026-01-22", 12000, "failed"),
        (5020, 209, 301, "2026-01-23", 50, "refunded"),
        (5021, 210, 302, "2026-02-05", 90, "success"),
        (5022, 210, 999, "2026-02-06", 300, "success"),
        (5023, 211, 306, "2026-02-18", 1800, "success"),
        (5024, 211, 301, "2026-03-03", 45, "success"),
        (5025, 211, 302, "2026-03-03", 45, "success"),
        (5026, N, 303, "2026-02-10", 700, "success"),
        (5027, 206, 999, "2026-01-15", 250, "success"),
    ],
}


def _date_str(d: date) -> str:
    return d.isoformat()


def gen_ewallet_hidden_2(seed: int = 20261111) -> dict:
    """Large random digital wallet dataset. Forces a tie at rank 2 among top spenders.

    The sequence of rng calls is part of the dataset: changing it changes every hidden_2 row.
    """
    rng = random.Random(seed)
    first = ["Adam", "Bella", "Caleb", "Diana", "Ethan", "Fiona", "Gavin", "Holly", "Isaac", "Jade",
             "Kyle", "Lily", "Mark", "Nora", "Owen", "Paige", "Ryan", "Sara", "Tyler", "Ursula",
             "Victor", "Wendy", "Xander", "Yvonne", "Zoe"]
    last = ["Smith", "Johnson", "Brown", "Garcia", "Miller", "Davis", "Wilson", "Moore", "Taylor",
            "Clark", "Lewis", "Walker"]
    cities = ["New York", "Chicago", "Seattle", "Austin", "Boston", "Denver"]

    users = []
    start_signup = date(2025, 5, 1)
    user_ids = list(range(10001, 10401))
    for i, uid in enumerate(user_ids):
        last_name = rng.choice(last)
        first_name = rng.choice(first)
        name = f"{first_name} {last_name}"
        signup = start_signup + timedelta(days=rng.randint(0, 300))
        r = rng.random()
        if r < 0.60 or i == 0:
            ref = N
        elif r < 0.95:
            ref = rng.choice(user_ids[:i])
        else:
            ref = 99999  # non-existent referrer
        users.append((uid, name, rng.choice(cities), _date_str(signup), ref))

    categories = ["F&B", "Grocery", "Electronics", "Entertainment", "Books", "Travel", "Fitness"]
    amount_range = {  # USD
        "F&B": (20, 300), "Grocery": (50, 1500), "Electronics": (500, 5000),
        "Entertainment": (60, 500), "Books": (40, 600), "Travel": (200, 3000),
        "Fitness": (300, 2000),
    }
    merchants = []
    for mid in range(401, 441):
        cat = categories[(mid - 401) % len(categories)]
        merchants.append((mid, f"Merchant {mid} {cat}", cat))
    merchant_cat = {m[0]: m[2] for m in merchants}

    whales = {10398: [50000], 10399: [20000, 20000], 10400: [40000]}
    inactive = set(rng.sample(user_ids[:-3], 40))  # users with no txn at all

    txns = []
    txn_id = 900001
    t_start = date(2025, 6, 1)
    t_days = (date(2026, 3, 31) - t_start).days
    for uid in user_ids:
        if uid in inactive or uid in whales:
            continue
        for _ in range(rng.randint(1, 20)):
            mid = rng.choice(list(merchant_cat))
            lo, hi = amount_range[merchant_cat[mid]]
            amount = rng.randint(lo, hi)
            r = rng.random()
            status = "success" if r < 0.85 else ("failed" if r < 0.95 else "refunded")
            if rng.random() < 0.01:
                mid = 499  # orphan merchant
            user = uid if rng.random() > 0.005 else N
            d = t_start + timedelta(days=rng.randint(0, t_days))
            txns.append((txn_id, user, mid, _date_str(d), amount, status))
            txn_id += 1
    for uid, amounts in whales.items():
        for a in amounts:
            d = t_start + timedelta(days=rng.randint(0, t_days))
            txns.append((txn_id, uid, 404, _date_str(d), a, "success"))
            txn_id += 1
    rng.shuffle(txns)

    # Guarantee: no non-whale user reaches the whale spend levels
    totals: dict[int, int] = {}
    for _, u, _, _, a, s in txns:
        if s == "success" and u is not None:
            totals[u] = totals.get(u, 0) + a
    assert max(v for k, v in totals.items() if k not in whales) < 40000
    return {"users": users, "merchants": merchants, "transactions": txns}


# ---------------------------------------------------------------------------
# Sneaker retail chain: online/offline orders (sql-005), USD
# ---------------------------------------------------------------------------
ORDERS_VISIBLE = {
    "orders_online": [
        (1, "2026-01-03", 85), (1, "2026-01-03", 120), (2, "2026-01-05", 64),
        (2, "2026-01-12", 64), (3, "2026-01-20", 150), (1, "2026-02-02", 99),
    ],
    "orders_offline": [
        (1, "2026-01-03", 85), (2, "2026-01-05", 45), (3, "2026-01-20", 210),
        (3, "2026-02-01", 75), (2, "2026-02-14", 130),
    ],
}
ORDERS_HIDDEN_1 = {
    # duplicates inside the same table (two identical orders) + store 8 only offline
    "orders_online": [
        (5, "2025-12-31", 70), (5, "2025-12-31", 70), (6, "2026-01-01", 55),
        (6, "2026-01-01", 55), (6, "2026-01-01", 55), (7, "2026-03-15", 300),
    ],
    "orders_offline": [
        (5, "2025-12-31", 70), (8, "2026-02-28", 42), (8, "2026-02-28", 42),
        (7, "2026-03-15", 300),
    ],
}


def gen_orders_hidden_2(seed: int = 5005) -> dict:
    rng = random.Random(seed)
    start = date(2025, 1, 1)
    out = {}
    for table, n in (("orders_online", 2500), ("orders_offline", 3000)):
        rows = []
        for _ in range(n):
            rows.append((rng.randint(1, 15), _date_str(start + timedelta(days=rng.randint(0, 120))),
                         rng.choice(range(25, 205, 5))))
        out[table] = rows
    return out


# ---------------------------------------------------------------------------
# Traffic app/web (sql-006): target month = 2026-01
# ---------------------------------------------------------------------------
TRAFFIC_VISIBLE = {
    "traffic_app": [
        (11, "2026-01-02"), (11, "2026-01-02"), (12, "2026-01-02"), (13, "2026-01-15"),
        (14, "2025-12-30"), (11, "2026-02-01"),
    ],
    "traffic_web": [
        (11, "2026-01-02"), (15, "2026-01-10"), (13, "2026-01-16"), (16, "2026-02-03"),
        (12, "2026-01-31"),
    ],
}
TRAFFIC_HIDDEN_1 = {
    # boundary dates 2025-12-31 / 2026-02-01 in BOTH tables; repeated visits in both
    "traffic_app": [
        (21, "2025-12-31"), (22, "2026-01-01"), (22, "2026-01-01"), (23, "2026-01-31"),
        (24, "2026-02-01"), (25, "2026-01-20"),
    ],
    "traffic_web": [
        (21, "2025-12-31"), (22, "2026-01-01"), (26, "2026-02-01"), (23, "2026-01-31"),
        (23, "2026-01-31"), (27, "2026-01-05"),
    ],
}


def gen_traffic_hidden_2(seed: int = 6006) -> dict:
    rng = random.Random(seed)
    start = date(2025, 11, 1)
    out = {}
    for table, n in (("traffic_app", 3000), ("traffic_web", 2500)):
        out[table] = [(rng.randint(1, 600), _date_str(start + timedelta(days=rng.randint(0, 120))))
                      for _ in range(n)]
    return out


# ---------------------------------------------------------------------------
# Department budget vs actual (sql-007), USD
# ---------------------------------------------------------------------------
BUDGET_VISIBLE = {
    "dept_budget": [("Marketing", 500000), ("Sales", 300000), ("IT", 450000),
                    ("HR", 120000), ("Legal", 80000)],
    "dept_actual": [("Marketing", 560000), ("Sales", 280000), ("IT", 450000),
                    ("HR", 95000), ("Customer Service", 60000)],
}
BUDGET_HIDDEN_1 = {
    # budget 0 vs missing budget, actual 0, several depts on only one side
    "dept_budget": [("Data", 200000), ("Finance", 0), ("Operations", 350000),
                    ("R&D", 900000), ("Security", 150000)],
    "dept_actual": [("Data", 0), ("Finance", 15000), ("Logistics", 410000),
                    ("Procurement", 70000), ("R&D", 650000)],
}


def gen_budget_hidden_2(seed: int = 7007) -> dict:
    rng = random.Random(seed)
    depts = [f"DEPT-{i:04d}" for i in range(1, 801)]
    budget_depts = [d for d in depts if rng.random() < 0.8]
    actual_depts = [d for d in depts if rng.random() < 0.8]
    return {
        "dept_budget": [(d, rng.randint(0, 1000) * 1000) for d in budget_depts],
        "dept_actual": [(d, rng.randint(0, 1200) * 1000) for d in actual_depts],
    }


# ---------------------------------------------------------------------------
def write_csv(path: Path, columns: list[str], rows: list[tuple]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(columns)
        for row in rows:
            w.writerow(["" if v is None else v for v in row])


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", default="problems")
    args = ap.parse_args()
    root = Path(args.root)

    datasets = {
        "visible": {**EW_VISIBLE, **ORDERS_VISIBLE, **TRAFFIC_VISIBLE, **BUDGET_VISIBLE},
        "hidden_1": {**EW_HIDDEN_1, **ORDERS_HIDDEN_1, **TRAFFIC_HIDDEN_1, **BUDGET_HIDDEN_1},
        "hidden_2": {**gen_ewallet_hidden_2(), **gen_orders_hidden_2(),
                     **gen_traffic_hidden_2(), **gen_budget_hidden_2()},
    }
    for slug, tables in PROBLEM_TABLES.items():
        for test_id, data in datasets.items():
            for t in tables:
                write_csv(root / slug / "data" / test_id / f"{t}.csv", COLUMNS[t], data[t])
    print(f"Wrote datasets for {len(PROBLEM_TABLES)} problems into {root}/")


if __name__ == "__main__":
    main()
