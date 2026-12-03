"""Generate visible / hidden_1 / hidden_2 datasets for SQL problems sql-001..sql-013 (PedalGo bike sharing).

Usage:
    python scripts/authoring/gen_sql_datasets.py [--root problems]

Problems live in topic folders (problems/<topic>/<slug>/); PROBLEM_TABLES keys are
"<topic>/<slug>" paths relative to --root.

- visible  : small hand-crafted data shown to learners.
- hidden_1 : hand-crafted edge cases (orphan FK, NULL FK, ties, month/year boundaries...).
- hidden_2 : large random data (fixed seed) to catch logic errors and slow solutions.

All data is synthetic and in English (PedalGo, an invented bike-sharing company).
Fares are whole US cents; maintenance budgets are whole US dollars.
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
    "riders": ["rider_id", "rider_name", "home_district", "joined_on", "invited_by"],
    "stations": ["station_id", "station_name", "station_type"],
    "rides": ["ride_id", "rider_id", "station_id", "ride_date", "fare", "ride_status"],
    "app_rentals": ["station_id", "rent_date", "fare"],
    "kiosk_rentals": ["station_id", "rent_date", "fare"],
    "app_unlocks": ["rider_id", "unlock_date"],
    "card_unlocks": ["rider_id", "unlock_date"],
    "maintenance_budget": ["district_name", "budget"],
    "maintenance_spend": ["district_name", "spend"],
}

# Which tables each problem uses
PROBLEM_TABLES = {
    "joins-and-unions/sql-001-revenue-by-station-type": ["rides", "stations"],
    "joins-and-unions/sql-002-riders-without-completed-ride": ["riders", "rides"],
    "joins-and-unions/sql-003-fare-per-rider": ["riders", "rides"],
    "joins-and-unions/sql-004-who-invited-whom": ["riders"],
    "joins-and-unions/sql-005-combine-rental-channels": ["app_rentals", "kiosk_rentals"],
    "joins-and-unions/sql-006-active-rider-days": ["app_unlocks", "card_unlocks"],
    "joins-and-unions/sql-007-maintenance-budget-vs-spend": ["maintenance_budget", "maintenance_spend"],
    "subqueries-and-ctes/sql-008-above-average-fare": ["rides"],
    "subqueries-and-ctes/sql-009-above-rider-average": ["rides"],
    "subqueries-and-ctes/sql-010-stations-above-avg-revenue": ["rides", "stations"],
    "subqueries-and-ctes/sql-011-top3-riders-rank": ["riders", "rides"],
    "cohort-and-rfm-analysis/sql-012-monthly-rider-retention": ["rides"],
    "cohort-and-rfm-analysis/sql-013-rider-rfm-scores": ["rides"],
}

N = None  # NULL marker

# ---------------------------------------------------------------------------
# PedalGo dataset: visible
# ---------------------------------------------------------------------------
EW_VISIBLE = {
    "riders": [
        (1, "Alice Carter", "Old Quarter", "2025-11-03", N),
        (2, "Ben Thompson", "Riverbend", "2025-11-10", 1),
        (3, "Chloe Lee", "Old Quarter", "2025-11-21", 1),
        (4, "Daniel Price", "Hillcrest", "2025-12-02", 2),
        (5, "Grace Hall", "Riverbend", "2025-12-15", N),
        (6, "Hannah Wood", "Old Quarter", "2026-01-05", 3),
        (7, "Kevin Ross", "Harbor Point", "2026-01-18", 5),
        (8, "Laura Bell", "Old Quarter", "2026-02-01", N),
        (9, "Mason Diaz", "Riverbend", "2026-02-14", 2),
        (10, "Nina Patel", "Hillcrest", "2026-02-20", 4),
    ],
    "stations": [
        (101, "Central Library", "Food Court"),
        (102, "Union Square", "Food Court"),
        (103, "Market Hall", "Market Street"),
        (104, "Elm Street", "Residential"),
        (105, "Arena Gate", "Stadium"),
        (106, "University Gate", "Campus"),
    ],
    "rides": [
        (1001, 1, 101, "2025-11-05", 45, "completed"),
        (1002, 1, 103, "2025-11-20", 320, "completed"),
        (1003, 2, 102, "2025-11-12", 150, "completed"),
        (1004, 3, 104, "2025-11-28", 4500, "completed"),
        (1005, 2, 101, "2025-12-01", 55, "completed"),
        (1006, 1, 105, "2025-12-06", 180, "completed"),
        (1007, 4, 103, "2025-12-05", 250, "cancelled"),
        (1008, 4, 103, "2025-12-05", 250, "completed"),
        (1009, 5, 102, "2025-12-20", 210, "completed"),
        (1010, 3, 101, "2025-12-22", 39, "completed"),
        (1011, 2, 104, "2026-01-03", 2990, "completed"),
        (1012, 6, 101, "2026-01-06", 49, "completed"),
        (1013, 1, 103, "2026-01-10", 410, "completed"),
        (1014, 7, 105, "2026-01-19", 160, "completed"),
        (1015, 5, 102, "2026-01-25", 95, "refunded"),
        (1016, 6, 103, "2026-02-02", 275, "completed"),
        (1017, 4, 101, "2026-02-04", 42, "completed"),
        (1018, 9, 102, "2026-02-15", 130, "completed"),
        (1019, 10, 104, "2026-02-21", 7990, "cancelled"),
        (1020, 3, 105, "2026-02-22", 200, "completed"),
        (1021, 2, 103, "2026-02-25", 365, "completed"),
        (1022, 1, 101, "2026-02-26", 45, "completed"),
        (1023, 7, 102, "2026-02-27", 88, "cancelled"),
        (1024, 9, 101, "2026-02-28", 52, "completed"),
    ],
}

# ---------------------------------------------------------------------------
# PedalGo dataset: hidden_1 (hand-crafted edge cases)
#   - station_id 999 does not exist (orphan FK)
#   - ride 5026 has NULL rider_id
#   - rider 204 inviter 77 does not exist; riders 208, 212 have no ride
#   - rider 209 has only cancelled/refunded rides
#   - rider 205: first ride FAILED in Nov, first completed in Dec (cohort trap)
#   - 2025-12-31 -> 2026-01-01 and 2026-01-31 -> 2026-02-01 boundaries
#   - top spenders: 9,000 / 7,000 / 5,000 / 5,000 US cents (tie at rank 3)
#   - huge cancelled rides (9,900 and 12,000 US cents) distort averages if ride_status is ignored
# ---------------------------------------------------------------------------
EW_HIDDEN_1 = {
    "riders": [
        (201, "Tina Lopez", "Old Quarter", "2025-10-02", N),
        (202, "Peter Mills", "Riverbend", "2025-10-15", 201),
        (203, "Quinn Turner", "Hillcrest", "2025-10-30", 201),
        (204, "Sam Howard", "Old Quarter", "2025-11-11", 77),
        (205, "Tom Chase", "Harbor Point", "2025-11-29", 202),
        (206, "Uma Kelly", "Old Quarter", "2025-12-08", N),
        (207, "Vera Lane", "Riverbend", "2025-12-31", 203),
        (208, "Xavier Ortiz", "Old Quarter", "2026-01-01", N),
        (209, "Yara Malik", "Hillcrest", "2026-01-20", 206),
        (210, "Brandon Tate", "Old Quarter", "2026-02-03", 209),
        (211, "Chris Quinn", "Riverbend", "2026-02-17", N),
        (212, "Derek Lucas", "Old Quarter", "2026-03-01", 211),
    ],
    "stations": [
        (301, "Lotus Lake", "Food Court"),
        (302, "Clock Tower", "Food Court"),
        (303, "Night Market", "Market Street"),
        (304, "Pine Hill", "Residential"),
        (305, "Velodrome", "Sports Park"),
        (306, "Coach Station", "Bus Terminal"),
        (307, "Pier Seven", "Waterfront"),
    ],
    "rides": [
        (5001, 201, 304, "2025-10-05", 6000, "completed"),
        (5002, 201, 303, "2025-11-30", 1500, "completed"),
        (5003, 201, 301, "2025-12-31", 500, "completed"),
        (5004, 201, 306, "2026-01-01", 1000, "completed"),
        (5005, 202, 306, "2025-10-20", 3500, "completed"),
        (5006, 202, 304, "2025-10-21", 3500, "completed"),
        (5007, 202, 302, "2025-11-15", 80, "cancelled"),
        (5008, 203, 301, "2026-01-31", 2000, "completed"),
        (5009, 203, 303, "2026-02-01", 3000, "completed"),
        (5010, 205, 305, "2025-12-01", 5000, "completed"),
        (5011, 205, 304, "2025-11-29", 9900, "cancelled"),
        (5012, 206, 301, "2025-12-10", 1000, "completed"),
        (5013, 206, 302, "2026-01-15", 1000, "completed"),
        (5014, 206, 303, "2026-03-02", 1000, "completed"),
        (5015, 204, 303, "2025-11-12", 400, "completed"),
        (5016, 204, 303, "2025-11-25", 800, "completed"),
        (5017, 207, 301, "2025-12-31", 60, "completed"),
        (5018, 207, 302, "2026-01-02", 75, "completed"),
        (5019, 209, 304, "2026-01-22", 12000, "cancelled"),
        (5020, 209, 301, "2026-01-23", 50, "refunded"),
        (5021, 210, 302, "2026-02-05", 90, "completed"),
        (5022, 210, 999, "2026-02-06", 300, "completed"),
        (5023, 211, 306, "2026-02-18", 1800, "completed"),
        (5024, 211, 301, "2026-03-03", 45, "completed"),
        (5025, 211, 302, "2026-03-03", 45, "completed"),
        (5026, N, 303, "2026-02-10", 700, "completed"),
        (5027, 206, 999, "2026-01-15", 250, "completed"),
    ],
}


def _date_str(d: date) -> str:
    return d.isoformat()


def gen_ewallet_hidden_2(seed: int = 20261111) -> dict:
    """Large random PedalGo dataset. Forces a tie at rank 2 among top spenders.

    The sequence of rng calls is part of the dataset: changing it changes every hidden_2 row.
    """
    rng = random.Random(seed)
    first = ["Adam", "Bella", "Caleb", "Diana", "Ethan", "Fiona", "Gavin", "Holly", "Isaac", "Jade",
             "Kyle", "Lily", "Mark", "Nora", "Owen", "Paige", "Ryan", "Sara", "Tyler", "Ursula",
             "Victor", "Wendy", "Xander", "Yvonne", "Zoe"]
    last = ["Smith", "Johnson", "Brown", "Garcia", "Miller", "Davis", "Wilson", "Moore", "Taylor",
            "Clark", "Lewis", "Walker"]
    cities = ["Old Quarter", "Riverbend", "Hillcrest", "Harbor Point", "Greenfield", "Stonebridge"]

    riders = []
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
            ref = 99999  # non-existent inviter
        riders.append((uid, name, rng.choice(cities), _date_str(signup), ref))

    categories = ["Food Court", "Market Street", "Residential", "Stadium", "Campus", "Bus Terminal", "Sports Park"]
    amount_range = {  # US cents
        "Food Court": (20, 300), "Market Street": (50, 1500), "Residential": (500, 5000),
        "Stadium": (60, 500), "Campus": (40, 600), "Bus Terminal": (200, 3000),
        "Sports Park": (300, 2000),
    }
    stations = []
    for mid in range(401, 441):
        cat = categories[(mid - 401) % len(categories)]
        stations.append((mid, f"Station {mid} {cat}", cat))
    merchant_cat = {m[0]: m[2] for m in stations}

    whales = {10398: [50000], 10399: [20000, 20000], 10400: [40000]}
    inactive = set(rng.sample(user_ids[:-3], 40))  # riders with no ride at all

    txns = []
    ride_id = 900001
    t_start = date(2025, 6, 1)
    t_days = (date(2026, 3, 31) - t_start).days
    for uid in user_ids:
        if uid in inactive or uid in whales:
            continue
        for _ in range(rng.randint(1, 20)):
            mid = rng.choice(list(merchant_cat))
            lo, hi = amount_range[merchant_cat[mid]]
            fare = rng.randint(lo, hi)
            r = rng.random()
            ride_status = "completed" if r < 0.85 else ("cancelled" if r < 0.95 else "refunded")
            if rng.random() < 0.01:
                mid = 499  # orphan station
            user = uid if rng.random() > 0.005 else N
            d = t_start + timedelta(days=rng.randint(0, t_days))
            txns.append((ride_id, user, mid, _date_str(d), fare, ride_status))
            ride_id += 1
    for uid, amounts in whales.items():
        for a in amounts:
            d = t_start + timedelta(days=rng.randint(0, t_days))
            txns.append((ride_id, uid, 404, _date_str(d), a, "completed"))
            ride_id += 1
    rng.shuffle(txns)

    # Guarantee: no non-whale rider reaches the whale spend levels
    totals: dict[int, int] = {}
    for _, u, _, _, a, s in txns:
        if s == "completed" and u is not None:
            totals[u] = totals.get(u, 0) + a
    assert max(v for k, v in totals.items() if k not in whales) < 40000
    return {"riders": riders, "stations": stations, "rides": txns}


# ---------------------------------------------------------------------------
# PedalGo: app / kiosk rentals (sql-005), US cents
# ---------------------------------------------------------------------------
ORDERS_VISIBLE = {
    "app_rentals": [
        (1, "2026-01-03", 85), (1, "2026-01-03", 120), (2, "2026-01-05", 64),
        (2, "2026-01-12", 64), (3, "2026-01-20", 150), (1, "2026-02-02", 99),
    ],
    "kiosk_rentals": [
        (1, "2026-01-03", 85), (2, "2026-01-05", 45), (3, "2026-01-20", 210),
        (3, "2026-02-01", 75), (2, "2026-02-14", 130),
    ],
}
ORDERS_HIDDEN_1 = {
    # duplicates inside the same table (two identical orders) + store 8 only offline
    "app_rentals": [
        (5, "2025-12-31", 70), (5, "2025-12-31", 70), (6, "2026-01-01", 55),
        (6, "2026-01-01", 55), (6, "2026-01-01", 55), (7, "2026-03-15", 300),
    ],
    "kiosk_rentals": [
        (5, "2025-12-31", 70), (8, "2026-02-28", 42), (8, "2026-02-28", 42),
        (7, "2026-03-15", 300),
    ],
}


def gen_orders_hidden_2(seed: int = 5005) -> dict:
    rng = random.Random(seed)
    start = date(2025, 1, 1)
    out = {}
    for table, n in (("app_rentals", 2500), ("kiosk_rentals", 3000)):
        rows = []
        for _ in range(n):
            rows.append((rng.randint(1, 15), _date_str(start + timedelta(days=rng.randint(0, 120))),
                         rng.choice(range(25, 205, 5))))
        out[table] = rows
    return out


# ---------------------------------------------------------------------------
# QR / card ride logs (sql-006): target month = 2026-01
# ---------------------------------------------------------------------------
PAYLOG_VISIBLE = {
    "app_unlocks": [
        (11, "2026-01-02"), (11, "2026-01-02"), (12, "2026-01-02"), (13, "2026-01-15"),
        (14, "2025-12-30"), (11, "2026-02-01"),
    ],
    "card_unlocks": [
        (11, "2026-01-02"), (15, "2026-01-10"), (13, "2026-01-16"), (16, "2026-02-03"),
        (12, "2026-01-31"),
    ],
}
PAYLOG_HIDDEN_1 = {
    # boundary dates 2025-12-31 / 2026-02-01 in BOTH tables; repeated rides in both
    "app_unlocks": [
        (21, "2025-12-31"), (22, "2026-01-01"), (22, "2026-01-01"), (23, "2026-01-31"),
        (24, "2026-02-01"), (25, "2026-01-20"),
    ],
    "card_unlocks": [
        (21, "2025-12-31"), (22, "2026-01-01"), (26, "2026-02-01"), (23, "2026-01-31"),
        (23, "2026-01-31"), (27, "2026-01-05"),
    ],
}


def gen_paylog_hidden_2(seed: int = 6006) -> dict:
    rng = random.Random(seed)
    start = date(2025, 11, 1)
    out = {}
    for table, n in (("app_unlocks", 3000), ("card_unlocks", 2500)):
        out[table] = [(rng.randint(1, 600), _date_str(start + timedelta(days=rng.randint(0, 120))))
                      for _ in range(n)]
    return out


# ---------------------------------------------------------------------------
# District maintenance budget vs spend (sql-007), US cents
# ---------------------------------------------------------------------------
BUDGET_VISIBLE = {
    "maintenance_budget": [("Old Quarter", 500000), ("Riverbend", 300000), ("Hillcrest", 450000),
                    ("Harbor Point", 120000), ("Greenfield", 80000)],
    "maintenance_spend": [("Old Quarter", 560000), ("Riverbend", 280000), ("Hillcrest", 450000),
                    ("Harbor Point", 95000), ("Stonebridge", 60000)],
}
BUDGET_HIDDEN_1 = {
    # budget 0 vs missing budget, actual 0, several districts on only one side
    "maintenance_budget": [("Lakeview", 200000), ("Northgate", 0), ("Southport", 350000),
                    ("Westwood", 900000), ("Eastfield", 150000)],
    "maintenance_spend": [("Lakeview", 0), ("Northgate", 15000), ("Millbrook", 410000),
                    ("Fairhaven", 70000), ("Westwood", 650000)],
}


def gen_budget_hidden_2(seed: int = 7007) -> dict:
    rng = random.Random(seed)
    depts = [f"DIST-{i:04d}" for i in range(1, 801)]
    budget_depts = [d for d in depts if rng.random() < 0.8]
    actual_depts = [d for d in depts if rng.random() < 0.8]
    return {
        "maintenance_budget": [(d, rng.randint(0, 1000) * 1000) for d in budget_depts],
        "maintenance_spend": [(d, rng.randint(0, 1200) * 1000) for d in actual_depts],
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
        "visible": {**EW_VISIBLE, **ORDERS_VISIBLE, **PAYLOG_VISIBLE, **BUDGET_VISIBLE},
        "hidden_1": {**EW_HIDDEN_1, **ORDERS_HIDDEN_1, **PAYLOG_HIDDEN_1, **BUDGET_HIDDEN_1},
        "hidden_2": {**gen_ewallet_hidden_2(), **gen_orders_hidden_2(),
                     **gen_paylog_hidden_2(), **gen_budget_hidden_2()},
    }
    for slug, tables in PROBLEM_TABLES.items():
        for test_id, data in datasets.items():
            for t in tables:
                write_csv(root / slug / "data" / test_id / f"{t}.csv", COLUMNS[t], data[t])
    print(f"Wrote datasets for {len(PROBLEM_TABLES)} problems into {root}/")


if __name__ == "__main__":
    main()
