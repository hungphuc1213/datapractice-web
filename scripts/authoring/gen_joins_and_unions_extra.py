"""Generate visible / hidden_1 / hidden_2 datasets for joins-and-unions problems sql-301..sql-303.

Usage:
    python scripts/authoring/gen_joins_and_unions_extra.py [--root problems]

Domain: PedalGo, the same invented bike-sharing company as sql-001..sql-013 (riders, stations,
rides, districts). Fares are whole US cents.
- sql-301-revenue-for-every-district : rides -> stations -> districts (RIGHT JOIN / join order)
- sql-302-station-type-week-grid     : distinct station types CROSS JOIN report_weeks, LEFT JOIN
                                       completed rides (Monday-based week boundaries)
- sql-303-invite-chain               : riders self-joined twice (inviter, inviter's inviter)
                                       + count of direct invites

- visible  : small hand-crafted data shown to learners.
- hidden_1 : hand-crafted edge cases (orphan FK, NULL FK, empty groups, week boundaries, duplicate names...).
- hidden_2 : larger random data (fixed seed).

Output is deterministic; re-running produces identical CSVs. NULL is written as an empty field.
This script only writes into the three sql-30x folders and never touches sql-001..sql-007.
"""
from __future__ import annotations

import argparse
import csv
import random
from datetime import date, timedelta
from pathlib import Path

TOPIC = "joins-and-unions"
N = None  # NULL marker

COLUMNS = {
    "districts": ["district_id", "district_name", "city"],
    "district_stations": ["station_id", "station_name", "station_type", "district_id"],
    "stations": ["station_id", "station_name", "station_type"],
    "rides": ["ride_id", "rider_id", "station_id", "ride_date", "fare", "ride_status"],
    "report_weeks": ["week_start"],
    "riders": ["rider_id", "rider_name", "home_district", "joined_on", "invited_by"],
}

# (problem slug) -> list of (csv/table name, COLUMNS key)
PROBLEM_TABLES = {
    "sql-301-revenue-for-every-district": [("districts", "districts"),
                                       ("stations", "district_stations"),
                                       ("rides", "rides")],
    "sql-302-station-type-week-grid": [("stations", "stations"),
                                   ("report_weeks", "report_weeks"),
                                   ("rides", "rides")],
    "sql-303-invite-chain": [("riders", "riders")],
}

FIRST = ["Aiden", "Bianca", "Cyrus", "Delia", "Emeka", "Freya", "Gideon", "Hana", "Ilya", "Juno",
         "Kofi", "Lorena", "Matteo", "Nadia", "Orin", "Petra", "Quinn", "Rhea", "Soren", "Talia"]
LAST = ["Abara", "Brennan", "Castell", "Dvorak", "Esposito", "Falk", "Gunnarsson", "Hollis",
        "Iwata", "Jarvik", "Kowal", "Lindqvist"]
CITIES = ["Harborview", "Maple Falls", "Crestwood", "Port Alder"]
STATUSES = ["completed", "cancelled", "refunded"]


def _d(d: date) -> str:
    return d.isoformat()


def _name(rng: random.Random) -> str:
    return f"{rng.choice(FIRST)} {rng.choice(LAST)}"


# ---------------------------------------------------------------------------
# sql-301: districts / stations (with district_id) / rides
# ---------------------------------------------------------------------------
ZONE_VISIBLE = {
    "districts": [(1, "Riverside", "Harborview"), (2, "Old Town", "Harborview"),
                       (3, "Tech Park", "Harborview"), (4, "University", "Maple Falls"),
                       (5, "Airport", "Maple Falls")],
    "district_stations": [
        (201, "North Gate", "Transit Hub", 1),
        (202, "Grand Market", "Shopping Street", 1),
        (203, "Finance Tower", "Business District", 2),
        (204, "Foundry Lane", "Industrial", 3),        # only cancelled / refunded rides
        (205, "Library Square", "Campus", 4),
        (206, "Lantern Street", "Nightlife", N),     # no district
        (207, "Dormitory Row", "Student Housing", 9),           # district 9 does not exist
        (208, "City Hospital", "Hospital", 1),        # no rides at all
    ],
    "rides": [
        (3001, 11, 201, "2026-03-02", 12, "completed"),
        (3002, 12, 201, "2026-03-03", 8, "completed"),
        (3003, 13, 202, "2026-03-04", 65, "completed"),
        (3004, 13, 202, "2026-03-05", 40, "cancelled"),
        (3005, 14, 203, "2026-03-06", 22, "completed"),
        (3006, 15, 203, "2026-03-07", 18, "refunded"),
        (3007, 16, 204, "2026-03-08", 150, "cancelled"),
        (3008, 17, 204, "2026-03-09", 90, "refunded"),
        (3009, 11, 205, "2026-03-10", 35, "completed"),
        (3010, 12, 206, "2026-03-11", 25, "completed"),
        (3011, 14, 207, "2026-03-12", 30, "completed"),
        (3012, 15, 299, "2026-03-13", 55, "completed"),   # unknown station
        (3013, 16, 201, "2026-03-14", 12, "completed"),
        (3014, N, 203, "2026-03-15", 20, "completed"),    # guest ride, still counts
    ],
}

ZONE_HIDDEN_1 = {
    # duplicate district names (group by id!), district with refunded-only rides, district with stations
    # but no rides, district without stations, identical rides, NULL / unknown station_id,
    # stations with NULL / unknown district, one station with both completed and cancelled rides.
    "districts": [(10, "Harbor Front", "Port Alder"), (11, "Market Square", "Port Alder"),
                       (12, "Harbor Front", "Crestwood"), (13, "Lakeside", "Crestwood"),
                       (14, "Industrial Belt", "Crestwood"), (15, "Station Quarter", "Port Alder")],
    "district_stations": [
        (401, "Ferry Terminal", "Transit Hub", 10),
        (402, "Fish Market", "Shopping Street", 10),
        (403, "Campus Housing", "Student Housing", 11),
        (404, "Harbor Lights", "Nightlife", 12),
        (405, "Ring Road", "Highway Exit", 13),
        (406, "Exchange Plaza", "Business District", 13),
        (407, "Ironworks", "Nightlife", 14),   # no rides
        (408, "Wanderer Point", "Shopping Street", N),
        (409, "Ghost Pier", "Shopping Street", 77),
        (410, "Bakers Row", "Riverside Walk", 11),
        (411, "Pier Clinic", "Hospital", 10),          # cancelled only, but district 10 still has others
    ],
    "rides": [
        (6001, 21, 401, "2026-04-01", 18, "completed"),
        (6002, 21, 401, "2026-04-01", 18, "completed"),   # identical ride, both count
        (6003, 22, 402, "2026-04-02", 72, "completed"),
        (6004, 22, 402, "2026-04-03", 300, "cancelled"),
        (6005, 23, 403, "2026-04-04", 15, "completed"),
        (6006, 24, 404, "2026-04-05", 48, "completed"),
        (6007, 25, 405, "2026-04-06", 60, "refunded"),
        (6008, 26, 406, "2026-04-07", 14, "refunded"),
        (6009, 27, 408, "2026-04-08", 999, "completed"),
        (6010, 28, 409, "2026-04-09", 888, "completed"),
        (6011, 29, 450, "2026-04-10", 777, "completed"),
        (6012, 30, N, "2026-04-11", 666, "completed"),
        (6013, 23, 410, "2026-04-12", 9, "completed"),
        (6014, 24, 403, "2026-04-13", 21, "completed"),
        (6015, 25, 411, "2026-04-14", 33, "cancelled"),
        (6016, N, 404, "2026-04-15", 52, "cancelled"),
    ],
}


def gen_zone_hidden_2(seed: int = 30111) -> dict:
    rng = random.Random(seed)
    zone_names = ["Riverside", "Old Town", "Tech Park", "University", "Airport", "Harbor Front",
                  "Market Square", "Lakeside"]
    zones = [(20 + i, n, rng.choice(CITIES)) for i, n in enumerate(zone_names)]
    zone_ids = [z[0] for z in zones]
    empty_zone = zone_ids[-1]          # no stations at all
    failed_only = zone_ids[-2]         # stations only get cancelled / refunded rides
    cats = ["Transit Hub", "Shopping Street", "Business District", "Nightlife", "Hospital", "Campus", "Highway Exit"]
    stations = []
    for mid in range(5001, 5041):
        r = rng.random()
        if r < 0.08:
            zid = N
        elif r < 0.13:
            zid = 98                    # unknown district
        else:
            zid = rng.choice(zone_ids[:-1])
        stations.append((mid, f"{rng.choice(LAST)} {rng.choice(['Station', 'Dock', 'Hub', 'Corner'])}",
                          rng.choice(cats), zid))
    mzone = {m[0]: m[3] for m in stations}
    txns = []
    tid = 900001
    start = date(2026, 1, 1)
    for _ in range(360):
        mid = rng.choice(list(mzone))
        r = rng.random()
        if r < 0.03:
            mid = N
        elif r < 0.07:
            mid = 5999                  # orphan station
        ride_status = rng.choices(STATUSES, weights=[75, 15, 10])[0]
        if mid is not None and mzone.get(mid) == failed_only:
            ride_status = rng.choice(["cancelled", "refunded"])
        uid = N if rng.random() < 0.05 else rng.randint(1, 120)
        txns.append((tid, uid, mid, _d(start + timedelta(days=rng.randint(0, 120))),
                     rng.randint(3, 250), ride_status))
        tid += 1
    for row in rng.sample(txns, 6):     # exact duplicates with a new ride_id
        txns.append((tid,) + row[1:])
        tid += 1
    rng.shuffle(txns)
    return {"districts": zones, "district_stations": stations, "rides": txns}


# ---------------------------------------------------------------------------
# sql-302: stations (station_type) x report_weeks grid
# ---------------------------------------------------------------------------
GRID_VISIBLE = {
    "stations": [
        (301, "North Gate", "Transit Hub"),
        (302, "South Gate", "Transit Hub"),
        (303, "Grand Market", "Shopping Street"),
        (304, "Finance Tower", "Business District"),
        (305, "Power Plant", "Office Park"),           # only a cancelled ride
    ],
    "report_weeks": [("2026-03-02",), ("2026-03-09",), ("2026-03-16",)],   # Mondays
    "rides": [
        (4001, 11, 301, "2026-03-02", 10, "completed"),   # Monday
        (4002, 12, 302, "2026-03-08", 14, "completed"),   # Sunday -> week of 03-02
        (4003, 13, 303, "2026-03-09", 80, "completed"),   # Monday -> week of 03-09
        (4004, 13, 303, "2026-03-11", 45, "refunded"),
        (4005, 14, 304, "2026-03-16", 25, "completed"),
        (4006, 14, 304, "2026-03-22", 30, "completed"),   # Sunday -> week of 03-16
        (4007, 15, 304, "2026-03-23", 28, "completed"),   # next Monday, week not reported
        (4008, 16, 305, "2026-03-10", 120, "cancelled"),
        (4009, 17, 399, "2026-03-04", 50, "completed"),   # unknown station
        (4010, 11, 301, "2026-03-01", 9, "completed"),    # Sunday before the report period
        (4011, 12, 301, "2026-03-18", 11, "completed"),
        (4012, 18, 302, "2026-03-18", 11, "completed"),
    ],
}

GRID_HIDDEN_1 = {
    # year boundary, non-consecutive weeks (2026-01-12 not reported), a station_type with no rides,
    # identical rides, NULL / unknown station_id, Sunday / Monday boundaries.
    "stations": [
        (501, "Ferry Terminal", "Transit Hub"),
        (502, "Fish Market", "Shopping Street"),
        (503, "Ring Road", "Highway Exit"),
        (504, "Pier Clinic", "Hospital"),               # no rides at all
        (505, "Exchange Plaza", "Business District"),
        (506, "Harbor Market", "Shopping Street"),
        (507, "Grid Tower", "Office Park"),         # refunded only
    ],
    "report_weeks": [("2025-12-22",), ("2025-12-29",), ("2026-01-05",), ("2026-01-19",)],
    "rides": [
        (7001, 31, 501, "2025-12-22", 6, "completed"),
        (7002, 31, 501, "2025-12-28", 7, "completed"),   # Sunday
        (7003, 32, 501, "2025-12-29", 8, "completed"),   # Monday
        (7004, 33, 502, "2025-12-31", 95, "completed"),
        (7005, 33, 502, "2025-12-31", 95, "completed"),  # identical, both count
        (7006, 34, 506, "2026-01-01", 40, "completed"),
        (7007, 35, 503, "2026-01-04", 55, "completed"),  # Sunday -> week of 12-29
        (7008, 35, 503, "2026-01-05", 60, "completed"),  # Monday -> week of 01-05
        (7009, 36, 505, "2026-01-11", 19, "completed"),  # Sunday -> week of 01-05
        (7010, 36, 505, "2026-01-12", 21, "completed"),  # Monday of a week not reported
        (7011, 37, 502, "2026-01-15", 70, "completed"),  # week not reported
        (7012, 37, 502, "2026-01-19", 33, "completed"),
        (7013, 38, 506, "2026-01-25", 44, "completed"),  # Sunday -> week of 01-19
        (7014, 38, 506, "2026-01-26", 46, "completed"),  # after the period
        (7015, 39, 507, "2026-01-06", 130, "refunded"),
        (7016, 40, 505, "2025-12-21", 17, "completed"),  # Sunday before the period
        (7017, 41, N, "2026-01-07", 500, "completed"),
        (7018, 42, 599, "2025-12-30", 400, "completed"),
        (7019, N, 501, "2026-01-20", 9, "completed"),
        (7020, 43, 503, "2025-12-23", 75, "cancelled"),
    ],
}


def gen_grid_hidden_2(seed: int = 30222) -> dict:
    rng = random.Random(seed)
    cats = ["Campus", "Transit Hub", "Highway Exit", "Shopping Street", "Hospital", "Nightlife", "Business District",
            "Office Park"]
    stations = []
    for mid in range(6001, 6025):
        cat = cats[(mid - 6001) % (len(cats) - 1)]       # "Office Park" gets its own station below
        stations.append((mid, f"{rng.choice(LAST)} {rng.choice(['Station', 'Dock', 'Hub', 'Corner'])}",
                          cat))
    stations.append((6025, "Volt Tower", "Office Park"))   # never paid completedfully
    first_monday = date(2026, 2, 2)
    mondays = [first_monday + timedelta(weeks=i) for i in range(10)]
    report = [m for i, m in enumerate(mondays) if i not in (3, 7)]  # gaps in the report
    quiet_week = mondays[5]             # no rides at all in this week
    mids = [m[0] for m in stations if m[0] != 6025]
    txns = []
    tid = 950001
    start, end = date(2026, 1, 25), date(2026, 4, 15)
    span = (end - start).days
    for _ in range(420):
        d = start + timedelta(days=rng.randint(0, span))
        if quiet_week <= d < quiet_week + timedelta(days=7):
            continue
        mid = rng.choice(mids)
        r = rng.random()
        if r < 0.03:
            mid = N
        elif r < 0.06:
            mid = 6999
        ride_status = rng.choices(STATUSES, weights=[78, 12, 10])[0]
        uid = N if rng.random() < 0.04 else rng.randint(1, 150)
        txns.append((tid, uid, mid, _d(d), rng.randint(3, 220), ride_status))
        tid += 1
    # completedful rides exactly on Mondays (week boundary) and Sundays
    for m in mondays + [mondays[-1] + timedelta(weeks=1)]:
        txns.append((tid, rng.randint(1, 150), rng.choice(mids), _d(m), 111, "completed"))
        tid += 1
        txns.append((tid, rng.randint(1, 150), rng.choice(mids), _d(m - timedelta(days=1)), 7, "completed"))
        tid += 1
    txns.append((tid, 5, 6025, _d(mondays[1]), 90, "cancelled"))
    tid += 1
    rng.shuffle(txns)
    return {"stations": stations, "report_weeks": [(_d(m),) for m in report], "rides": txns}


# ---------------------------------------------------------------------------
# sql-303: riders (two-level self join on invited_by)
# ---------------------------------------------------------------------------
REF_VISIBLE = {
    "riders": [
        (1, "Mira Okafor", "Harborview", "2025-09-01", N),
        (2, "Tobias Lind", "Harborview", "2025-09-10", 1),
        (3, "Keiko Sato", "Maple Falls", "2025-09-15", 1),
        (4, "Rafael Ortiz", "Harborview", "2025-10-02", 2),
        (5, "Amara Nwosu", "Crestwood", "2025-10-05", 2),
        (6, "Jonas Weber", "Maple Falls", "2025-10-20", 4),
        (7, "Lena Fischer", "Crestwood", "2025-11-01", N),
        (8, "Omar Haddad", "Crestwood", "2025-11-03", 7),
        (9, "Priya Raman", "Port Alder", "2025-11-15", 44),   # inviter account was deleted
        (10, "Felix Brandt", "Port Alder", "2025-12-01", 9),
        (11, "Sana Mir", "Maple Falls", "2025-12-05", 3),
        (12, "Nora Quinn", "Harborview", "2025-12-10", 6),
    ],
}

REF_HIDDEN_1 = {
    # duplicate full names, a long chain, a inviter with many referrals, deleted inviters at
    # both levels, two riders without a inviter and nobody referred by them.
    "riders": [
        (101, "Ada Brennan", "Port Alder", "2025-06-01", N),
        (102, "Leo Castell", "Port Alder", "2025-06-05", 101),
        (103, "Leo Castell", "Crestwood", "2025-06-09", 102),
        (104, "Ivy Hollis", "Crestwood", "2025-06-12", 102),
        (105, "Marco Falk", "Harborview", "2025-06-20", 103),
        (106, "Una Iwata", "Harborview", "2025-07-01", 105),
        (107, "Pia Kowal", "Harborview", "2025-07-02", 105),
        (108, "Remy Dvorak", "Maple Falls", "2025-07-03", 105),
        (109, "Leo Castell", "Maple Falls", "2025-07-04", 105),
        (110, "Zara Esposito", "Port Alder", "2025-07-10", 150),   # inviter deleted
        (111, "Bo Jarvik", "Port Alder", "2025-07-15", 110),       # grand inviter deleted
        (112, "Cleo Lindqvist", "Crestwood", "2025-07-20", N),     # no inviter, refers nobody
        (113, "Dov Abara", "Crestwood", "2025-08-01", 104),
        (114, "Esme Gunnarsson", "Harborview", "2025-08-05", 160),
        (115, "Finn Hollis", "Harborview", "2025-08-09", 111),
    ],
}


def gen_ref_hidden_2(seed: int = 30333) -> dict:
    rng = random.Random(seed)
    riders = []
    uid = 1001
    d = date(2025, 1, 6)
    existing: list[int] = []
    for i in range(90):
        r = rng.random()
        if not existing or r < 0.12:
            ref = N
        elif r < 0.18:
            ref = rng.choice([1900, 1901, 1902])     # deleted accounts
        else:
            # favour early riders so some people refer many others
            ref = existing[int(len(existing) * rng.random() ** 2)]
        riders.append((uid, _name(rng), rng.choice(CITIES), _d(d), ref))
        existing.append(uid)
        uid += 1
        d += timedelta(days=rng.randint(0, 4))
    rng.shuffle(riders)
    return {"riders": riders}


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
    root = Path(args.root) / TOPIC

    datasets = {
        "visible": {"sql-301-revenue-for-every-district": ZONE_VISIBLE,
                    "sql-302-station-type-week-grid": GRID_VISIBLE,
                    "sql-303-invite-chain": REF_VISIBLE},
        "hidden_1": {"sql-301-revenue-for-every-district": ZONE_HIDDEN_1,
                     "sql-302-station-type-week-grid": GRID_HIDDEN_1,
                     "sql-303-invite-chain": REF_HIDDEN_1},
        "hidden_2": {"sql-301-revenue-for-every-district": gen_zone_hidden_2(),
                     "sql-302-station-type-week-grid": gen_grid_hidden_2(),
                     "sql-303-invite-chain": gen_ref_hidden_2()},
    }
    for slug, tables in PROBLEM_TABLES.items():
        for test_id, per_problem in datasets.items():
            data = per_problem[slug]
            for table, key in tables:
                write_csv(root / slug / "data" / test_id / f"{table}.csv", COLUMNS[key], data[key])
    print(f"Wrote datasets for {len(PROBLEM_TABLES)} problems into {root}/")


if __name__ == "__main__":
    main()
