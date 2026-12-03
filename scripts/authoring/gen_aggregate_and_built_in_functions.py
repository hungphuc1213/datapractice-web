"""Generate visible / hidden_1 / hidden_2 datasets for topic aggregate-and-built-in-functions
(problems sql-201..sql-210).

Usage:
    python scripts/authoring/gen_aggregate_and_built_in_functions.py [--root problems]

Domain: "ZipRide", a fictional ride-hailing company operating in fictional cities.
Tables: `trips`, `drivers`, `city_zones`, `trip_feedback`. All names and numbers are invented.

Data rules for `trips` (shared by every problem that uses it):
- status in ('completed', 'cancelled', 'no_show').
- Non-completed trips: distance_km, duration_min, fare, tip and rating are NULL;
  driver_id may be NULL (cancelled before a driver was assigned).
- Completed trips: driver_id, duration_min, fare, tip (>= 0) are NOT NULL; distance_km is
  NULL for a few trips (GPS loss); rating may be NULL (rider did not rate).

- visible  : small hand-crafted data shown to learners.
- hidden_1 : hand-crafted edge cases (groups with no completed trip, HAVING boundaries,
             CASE boundaries, midnight timestamps / month ends / Sundays, messy strings,
             area = 0, repeated words in feedback...).
- hidden_2 : larger random data (fixed seed) with injected edge cases.

Output is deterministic (seeded): re-running produces identical CSVs. NULL = empty field.
"""
from __future__ import annotations

import argparse
import csv
import random
from datetime import datetime, timedelta
from decimal import ROUND_HALF_UP, Decimal
from pathlib import Path

TOPIC = "aggregate-and-built-in-functions"

COLUMNS = {
    "trips": ["trip_id", "city", "service_tier", "driver_id", "requested_at", "status",
              "distance_km", "eta_min", "duration_min", "fare", "tip", "rating", "promo_code"],
    "drivers": ["driver_id", "full_name", "plate_number", "vehicle_model", "home_city",
                "joined_date", "birth_year"],
    "city_zones": ["zone_id", "city", "zone_name", "area_km2", "population", "launch_year"],
    "trip_feedback": ["feedback_id", "trip_id", "channel", "comment"],
}

PROBLEM_TABLES = {
    "sql-201-lumora-trips-in-one-row": ["trips"],
    "sql-202-trips-by-city-and-tier": ["trips"],
    "sql-203-label-trip-punctuality": ["trips"],
    "sql-204-clean-driver-profiles": ["drivers"],
    "sql-205-high-earning-car-drivers": ["trips"],
    "sql-206-trip-distance-bands": ["trips"],
    "sql-207-trip-status-pivot-by-city": ["trips"],
    "sql-208-trip-calendar-and-cutoff": ["trips"],
    "sql-209-zone-density-by-city": ["city_zones"],
    "sql-210-common-words-in-trip-feedback": ["trip_feedback"],
}

N = None  # NULL marker
L, B, K, NF, SP = "Lumora", "Brightwater", "Kessel Bay", "Northfield", "Silverpine"
BIKE, CAR, XL = "Bike", "Car", "Car XL"
C, X, NS = "completed", "cancelled", "no_show"


def done(tid, city, tier, drv, ts, dist, eta, dur, fare, tip, rating, promo=N):
    return (tid, city, tier, drv, ts, C, dist, eta, dur, fare, tip, rating, promo)


def miss(tid, city, tier, drv, ts, status, eta, promo=N):
    return (tid, city, tier, drv, ts, status, N, eta, N, N, N, N, promo)


# ---------------------------------------------------------------------------
# trips
# ---------------------------------------------------------------------------
TRIPS_VISIBLE = [
    done(1, L, CAR, 101, "2026-01-03 08:15:00", "5.20", 15, 17, "11.50", "1.00", 5),
    done(2, L, BIKE, 102, "2026-01-04 18:40:00", "2.10", 8, 7, "3.20", "0.00", 4),
    done(3, L, CAR, 101, "2026-01-31 23:50:00", "12.80", 25, 31, "19.90", "2.00", N, "ZIP10"),
    miss(4, L, CAR, N, "2026-02-02 07:05:00", X, 12),
    done(5, L, XL, 103, "2026-02-14 12:30:00", "8.00", 20, 20, "24.00", "0.00", 3),
    done(6, L, CAR, 101, "2026-02-28 09:00:00", N, 18, 16, "12.60", "0.50", 4),
    miss(7, L, BIKE, 102, "2026-03-02 00:10:00", NS, 9),
    done(8, L, CAR, 104, "2026-03-15 17:45:00", "3.00", 10, 12, "8.40", "0.00", 5, "ZIP10"),
    done(9, L, CAR, 101, "2026-03-20 19:20:00", "15.00", 30, 28, "14.00", "3.00", 5),
    miss(10, L, XL, 103, "2026-03-31 13:00:00", X, 22),
    done(11, B, CAR, 104, "2026-01-10 10:00:00", "7.50", 18, 18, "15.60", "1.50", 5),
    done(12, B, CAR, 104, "2026-01-12 11:30:00", "4.40", 12, 15, "12.00", "0.00", 4),
    done(13, B, BIKE, 106, "2026-01-15 08:00:00", "2.90", 10, 9, "3.80", "0.00", N),
    done(14, B, CAR, 105, "2026-02-01 21:15:00", "9.10", 22, 19, "21.30", "2.00", 5, "RIDE5"),
    miss(15, B, CAR, 105, "2026-02-03 06:45:00", X, 14),
    done(16, B, CAR, 105, "2026-02-20 16:10:00", "6.00", 14, 14, "18.70", "1.00", 4),
    miss(17, B, XL, 107, "2026-02-21 15:00:00", NS, 25),
    done(18, B, XL, 107, "2026-03-05 09:40:00", "15.00", 35, 41, "33.50", "5.00", 2),
    miss(19, B, BIKE, N, "2026-03-08 12:00:00", X, 11),
    done(20, K, BIKE, 108, "2026-01-20 07:30:00", "1.80", 6, 6, "2.60", "0.00", 5),
    done(21, K, BIKE, 108, "2026-01-22 08:10:00", "3.40", 12, 14, "4.70", "0.00", 3),
    miss(22, K, XL, N, "2026-02-07 20:00:00", X, 28, "RIDE5"),
    done(23, K, CAR, 106, "2026-02-11 18:30:00", "16.20", 32, 30, "22.40", "0.00", 1),
    done(24, K, CAR, 102, "2026-03-10 22:05:00", "10.00", 24, 26, "16.80", "1.20", 4),
    miss(25, K, BIKE, 108, "2026-03-28 23:59:00", NS, 7),
]

TRIPS_HIDDEN_1 = [
    # Lumora: midnight / last-second timestamps, month ends (Dec 31, Apr 30), Sundays,
    # rating NULL on several completed trips, a NULL-distance completed trip.
    done(201, L, CAR, 301, "2025-12-31 23:59:59", "8.00", 20, 24, "12.00", "0.00", N),
    done(202, L, CAR, 301, "2026-01-01 00:00:00", "3.00", 9, 9, "12.00", "2.00", 4, "NEWYEAR"),
    done(203, L, CAR, 301, "2026-01-11 06:00:00", "4.75", 13, 11, "11.99", "0.00", 5),
    done(204, L, XL, 302, "2026-02-01 12:00:00", "15.00", 33, 33, "30.00", "4.00", N),
    done(205, L, XL, 302, "2026-02-08 13:30:00", "15.01", 34, 40, "31.00", "0.00", 3),
    done(206, L, XL, 302, "2026-02-27 18:00:00", N, 30, 29, "26.00", "1.00", N),
    miss(207, L, CAR, 302, "2026-03-01 09:00:00", X, 15),
    done(208, L, BIKE, 303, "2026-03-14 07:45:00", "2.99", 9, 8, "3.10", "0.00", 2),
    done(209, L, CAR, 303, "2026-03-15 00:00:00", "7.99", 18, 18, "9.50", "0.50", 4),
    done(210, L, CAR, 303, "2026-03-16 08:30:00", "8.01", 18, 25, "13.00", "0.00", N),
    done(211, L, BIKE, 303, "2026-03-22 17:05:00", "2.40", 7, 7, "2.90", "0.00", 5),
    miss(212, L, CAR, N, "2026-03-31 23:30:00", X, 16),
    done(213, L, CAR, 304, "2026-04-30 10:10:00", "22.40", 40, 38, "35.80", "6.00", 5),
    miss(214, L, BIKE, 304, "2026-04-05 19:00:00", NS, 8),
    # Brightwater: early/late/on time, no-shows; driver 305 (2 completed + 2 cancelled).
    done(215, B, CAR, 305, "2026-01-05 08:00:00", "6.60", 15, 15, "20.00", "2.00", 5),
    done(216, B, CAR, 305, "2026-01-06 09:00:00", "7.20", 16, 21, "22.00", "0.00", 4),
    miss(217, B, CAR, 305, "2026-01-07 10:00:00", X, 17),
    miss(218, B, CAR, 305, "2026-01-08 11:00:00", NS, 18),
    done(219, B, BIKE, 306, "2026-02-10 07:00:00", "1.20", 5, 4, "1.90", "0.00", 3),
    done(220, B, XL, 306, "2026-02-12 19:00:00", "12.00", 28, 27, "29.00", "3.00", 5),
    done(221, B, CAR, 306, "2026-02-13 20:00:00", "5.00", 12, 30, "9.00", "0.00", 1),
    miss(222, B, XL, N, "2026-02-15 21:00:00", X, 26),
    done(223, B, CAR, 307, "2026-02-28 23:00:00", "0.80", 4, 4, "8.00", "0.00", N),
    # Kessel Bay: driver 308 has 2 Car + 1 Bike completed trips (tier filter matters).
    done(224, K, CAR, 308, "2026-01-18 10:00:00", "9.00", 20, 22, "18.00", "1.00", 5),
    done(225, K, CAR, 308, "2026-01-19 10:00:00", "9.50", 21, 20, "19.00", "0.00", 4),
    done(226, K, BIKE, 308, "2026-01-20 10:00:00", "2.00", 7, 7, "3.00", "0.00", 4),
    done(227, K, BIKE, 311, "2026-01-21 10:00:00", "2.20", 7, 9, "3.20", "0.00", 4),
    miss(228, K, XL, N, "2026-01-25 18:00:00", NS, 30),
    miss(229, K, XL, 309, "2026-01-26 18:00:00", X, 31),
    # Silverpine: launched recently, nothing completed yet.
    miss(230, SP, CAR, N, "2026-03-03 08:00:00", X, 14),
    miss(231, SP, CAR, 310, "2026-03-04 08:00:00", NS, 14),
    miss(232, SP, BIKE, N, "2026-03-29 08:00:00", X, 9, "ZIP10"),
]

HIDDEN2_CITIES = [L, B, K, NF]
TIER_BASE = {BIKE: (Decimal("1.00"), Decimal("0.90")), CAR: (Decimal("3.50"), Decimal("1.40")),
             XL: (Decimal("6.00"), Decimal("1.90"))}
PROMOS = ["ZIP10", "RIDE5", "NIGHTOWL", "WEEKEND20"]


def _money(x: Decimal) -> str:
    return str(x.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP))


def gen_trips_hidden_2(seed: int = 201208) -> list[tuple]:
    rng = random.Random(seed)
    start = datetime(2025, 12, 1)
    rows: list[tuple] = []
    tid = 5000
    special_ts = ["2025-12-31 23:59:59", "2026-01-01 00:00:00", "2026-02-28 12:00:00",
                  "2026-03-15 00:00:00", "2026-03-31 00:00:00", "2026-04-30 23:59:00",
                  "2026-01-04 10:00:00", "2026-03-22 21:00:00"]
    for i in range(150):
        tid += rng.randint(1, 3)
        city = HIDDEN2_CITIES[i % 4] if i < 8 else rng.choice(HIDDEN2_CITIES)
        tier = rng.choices([BIKE, CAR, XL], weights=[3, 5, 2])[0]
        if i < len(special_ts):
            ts = special_ts[i]
        else:
            ts = (start + timedelta(minutes=rng.randint(0, 150 * 24 * 60 - 1))).strftime(
                "%Y-%m-%d %H:%M:00")
        status = rng.choices([C, X, NS], weights=[75, 17, 8])[0]
        drv = 400 + rng.randint(1, 30)
        eta = rng.randint(4, 45)
        promo = rng.choice(PROMOS) if rng.random() < 0.15 else N
        if status != C:
            if status == X and rng.random() < 0.5:
                drv = N
            rows.append(miss(tid, city, tier, drv, ts, status, eta, promo))
            continue
        r = rng.random()
        if r < 0.05:
            dist = N
            km = Decimal(rng.randint(10, 150)) / 10
        elif r < 0.17:
            km = Decimal(rng.choice(["3.00", "8.00", "15.00"]))
            dist = str(km)
        else:
            km = Decimal(rng.randint(30, 2500)) / 100
            dist = _money(km)
        base, per_km = TIER_BASE[tier]
        fare = _money(base + per_km * km + Decimal(rng.randint(0, 150)) / 100)
        tip = "0.00" if rng.random() < 0.55 else _money(Decimal(rng.randint(20, 600)) / 100)
        rating = N if rng.random() < 0.2 else rng.choices([1, 2, 3, 4, 5], weights=[1, 1, 2, 4, 6])[0]
        dur = max(1, eta + rng.randint(-6, 9))
        if rng.random() < 0.2:
            dur = eta
        rows.append(done(tid, city, tier, drv, ts, dist, eta, dur, fare, tip, rating, promo))
    # Injected HAVING boundary: driver 499 has exactly 3 car trips averaging exactly 12.00.
    for j, f in enumerate(["10.00", "12.00", "14.00"]):
        tid += 1
        rows.append(done(tid, NF, CAR, 499, f"2026-02-{10 + j:02d} 09:00:00", "5.50", 14, 15,
                         f, "0.00", 4))
    # Driver 498: 2 completed car trips + 1 cancelled (count without status filter = 3).
    for j, (st, f) in enumerate([(C, "25.00"), (C, "27.00"), (X, None)]):
        tid += 1
        ts = f"2026-03-{3 + j:02d} 18:00:00"
        if st == C:
            rows.append(done(tid, B, CAR, 498, ts, "11.00", 22, 22, f, "1.00", 5))
        else:
            rows.append(miss(tid, B, CAR, 498, ts, X, 22))
    # A city with requests only (no completed trip) and an all-cancelled city/tier group.
    for j in range(3):
        tid += 1
        rows.append(miss(tid, SP, XL, N if j else 497, f"2026-04-0{j + 1} 08:00:00",
                         X if j != 1 else NS, 30))
    rng.shuffle(rows)
    return rows


# ---------------------------------------------------------------------------
# drivers
# ---------------------------------------------------------------------------
DRIVERS_VISIBLE = [
    (101, "  mai   linh tran ", " 51a-123.45 ", "toyota  vios", L, "2024-03-11", 1990),
    (102, "OSCAR  BELL", "51b-678.90", " honda wave ", L, "2025-01-05", N),
    (103, "Priya Nandakumar ", " 29c-004.12", "   ", L, "2023-07-19", 1985),
    (104, " jonah   kwame  ", "51A-555.01 ", N, B, "2024-11-02", 1993),
    (105, "Lena  Fischer", "43d-100.00", "KIA   MORNING", B, "2022-05-30", 1979),
    (106, "  tomas reyes", " 51f-321.09 ", "Yamaha Exciter", K, "2025-06-14", 2001),
    (107, "ana  sofia  delgado ", "30g-888.88", "ford transit ", L, "2023-02-01", 1988),
    (108, "Kofi Mensah", "51H-246.80", N, L, "2026-01-09", N),
    (109, "  RUBY  ok", "29k-135.79 ", "  vinfast  vf5  ", L, "2025-09-21", 1997),
]

DRIVERS_HIDDEN_1 = [
    (301, "a", "51a-1.1", "mazda 3", L, "2024-01-01", 1990),
    (302, "   ELENA     VOSS   ", "  51b-999.99  ", "   ", L, "2023-03-03", N),
    (303, "\tmarco polo-diaz", "51c-123.45", "TOYOTA\tINNOVA", L, "2022-02-02", 1984),
    (304, "Zed  Zed", " 51d-000.01", N, L, "2026-04-01", 2004),
    (305, "Ivy Chen", "51e-222.22", "hyundai i10", B, "2021-12-12", 1975),
    (306, " grace  hopper ", "  29f-777.70", "   kia   carnival   ", L, "2025-05-05", 1999),
    (307, "NO MODEL", "51G-404.04", " ", L, "2025-07-07", N),
    (308, "Sam  O Neil", "30h-1.00", "Honda  City", K, "2024-08-08", 1991),
]

FIRST = ["mai", "linh", "oscar", "priya", "jonah", "lena", "tomas", "ana", "kofi", "ruby",
         "nina", "pavel", "hugo", "sara", "dmitri", "yuki", "bao", "omar", "ella", "finn"]
LAST = ["tran", "bell", "nandakumar", "kwame", "fischer", "reyes", "delgado", "mensah",
        "okafor", "larsen", "moreau", "silva", "petrov", "hale", "quinn", "vance"]
MODELS = ["toyota vios", "honda wave", "kia morning", "yamaha exciter", "ford transit",
          "vinfast vf5", "hyundai accent", "mazda cx5", "suzuki ertiga"]


def _mess_case(rng: random.Random, s: str) -> str:
    return rng.choice([s, s.upper(), s.lower(), s.title(), s.capitalize()])


def _mess_space(rng: random.Random, words: list[str]) -> str:
    inner = "".join(w + " " * rng.randint(1, 3) for w in words[:-1]) + words[-1]
    return " " * rng.choice([0, 0, 1, 2]) + inner + " " * rng.choice([0, 0, 1, 3])


def gen_drivers_hidden_2(seed: int = 204204) -> list[tuple]:
    rng = random.Random(seed)
    rows = []
    for i in range(40):
        did = 400 + i + 1
        words = [rng.choice(FIRST)] + ([rng.choice(FIRST)] if rng.random() < 0.3 else []) + [rng.choice(LAST)]
        name = _mess_space(rng, [_mess_case(rng, w) for w in words])
        plate = f"{rng.randint(10, 99)}{rng.choice('abcdefghk')}-{rng.randint(0, 999):03d}.{rng.randint(0, 99):02d}"
        plate = _mess_case(rng, plate)
        plate = " " * rng.choice([0, 1, 2]) + plate + " " * rng.choice([0, 1])
        r = rng.random()
        if r < 0.12:
            model = N
        elif r < 0.22:
            model = " " * rng.randint(1, 4)
        else:
            model = _mess_space(rng, [_mess_case(rng, w) for w in rng.choice(MODELS).split()])
        city = rng.choice([L, L, B, K, NF])
        joined = (datetime(2021, 1, 1) + timedelta(days=rng.randint(0, 1900))).strftime("%Y-%m-%d")
        birth = N if rng.random() < 0.15 else rng.randint(1965, 2005)
        rows.append((did, name, plate, model, city, joined, birth))
    rng.shuffle(rows)
    return rows


# ---------------------------------------------------------------------------
# city_zones
# ---------------------------------------------------------------------------
ZONES_VISIBLE = [
    (1, "Lumora", "Old Harbour", "4.50", 61200, 2023),
    (2, " lumora ", "Glass District", "12.00", 85400, 2024),
    (3, "LUMORA", "Riverside Flats", "30.25", 120050, 2025),
    (4, "Brightwater", "Canal Quarter", "9.00", 44100, 2024),
    (5, "brightwater  ", "Airport Strip", "0.00", 350, 2026),
    (6, "Kessel  Bay", "Fish Market", "6.25", 30900, N),
    (7, "kessel bay", "Lighthouse Point", "16.00", 9800, 2025),
    (8, "Northfield", "Rail Yard", "0.00", 120, 2026),
    (9, "  ", "Unassigned Pocket", "2.25", 1500, 2022),
    (10, "Lumora", "Hilltop Park", "1.00", 4200, N),
]

ZONES_HIDDEN_1 = [
    (1, "lumora", "A", "0.00", 10, 2025),
    (2, "LUMORA", "B", "0.00", 99999, 2024),
    (3, "Kessel   BAY", "C", "100.00", 1000000, 2025),
    (4, "kessel bay", "D", "0.01", 9, 2024),
    (5, N, "E", "4.00", 400, N),
    (6, "", "F", "9.00", 900, 2026),
    (7, "\tbrightwater", "G", "25.00", 12345, 2026),
    (8, "Silver  Pine", "H", "1.00", 1, 2025),
    (9, "silver pine ", "I", "1.00", 2, 2025),
    (10, "Northfield", "J", "2.56", 25600, 2023),
]

ZONE_WORDS = ["Market", "Harbour", "Park", "Heights", "Yard", "Quarter", "Gardens", "Point"]
ZONE_PRE = ["North", "South", "Old", "New", "Upper", "Lower", "East", "West"]


def gen_zones_hidden_2(seed: int = 209209) -> list[tuple]:
    rng = random.Random(seed)
    cities = ["lumora", "brightwater", "kessel bay", "northfield", "silverpine", "copper ridge"]
    rows = []
    for i in range(45):
        c = rng.choice(cities)
        r = rng.random()
        if r < 0.07:
            city = N
        elif r < 0.12:
            city = " " * rng.randint(1, 3)
        else:
            city = _mess_space(rng, [_mess_case(rng, w) for w in c.split()])
        area = "0.00" if rng.random() < 0.1 else _money(Decimal(rng.randint(25, 8000)) / 100)
        pop = rng.randint(50, 950000)
        if str(pop).rstrip("0") == "1":
            pop += 7
        launch = N if rng.random() < 0.15 else rng.randint(2021, 2026)
        rows.append((i + 1, city, f"{rng.choice(ZONE_PRE)} {rng.choice(ZONE_WORDS)}", area, pop, launch))
    # A city whose only zone has area 0 -> density NULL.
    rows.append((46, "Dustvale", "Depot", "0.00", 75, 2026))
    rng.shuffle(rows)
    return rows


# ---------------------------------------------------------------------------
# trip_feedback
# ---------------------------------------------------------------------------
FEEDBACK_VISIBLE = [
    (1, 1, "app", "Smooth ride, very polite driver."),
    (2, 3, "app", "Driver took a strange route at night"),
    (3, 5, "email", "Spacious car, polite driver and clean seats!"),
    (4, 6, "app", "Clean car. Smooth smooth ride."),
    (5, 8, "app", "  Quick pickup, quick drop-off "),
    (6, 9, "app", "Music too loud; driver friendly though"),
    (7, 9, "email", "Forgot my umbrella - driver returned it. Friendly!"),
    (8, 11, "app", N),
    (9, 14, "app", "Pickup took 10 minutes, route was strange"),
    (10, 18, "email", "Air-con broken, seats dirty. Driver apologised."),
    (11, 23, "app", "Rough driving, braking hard"),
    (12, 24, "app", "Great music and smooth driving"),
]

FEEDBACK_HIDDEN_1 = [
    (1, 201, "app", "DRIVER driver Driver"),
    (2, 202, "app", "driver's car was clean"),
    (3, 202, "email", "Clean, CLEAN, clean!!!"),
    (4, 203, "app", "   "),
    (5, 204, "app", N),
    (6, 205, "app", "seats\tseats\nseats"),
    (7, 206, "app", "Cars, cars and more cars"),
    (8, 207, "email", "4ever late... late LATE"),
    (9, 208, "app", "nice ride"),
    (10, 209, "app", "nice-ride nice ride"),
    (11, 210, "app", "Polite driver"),
    (12, 211, "app", "polite! polite?"),
    (13, 212, "app", "brake"),
    (14, 213, "app", "Brake brakes braked"),
]

FB_WORDS = ["driver", "smooth", "clean", "polite", "route", "pickup", "music", "seats", "quick",
            "friendly", "late", "rude", "car", "ride", "great", "slow", "traffic", "helmet",
            "safe", "aircon", "fast", "nice", "the", "was", "very", "and", "but"]
FB_PUNCT = ["", "", "", ",", ".", "!", "?", "...", ";"]


def gen_feedback_hidden_2(seed: int = 210210) -> list[tuple]:
    rng = random.Random(seed)
    rows = []
    for i in range(60):
        trip = 5000 + rng.randint(1, 40)
        if rng.random() < 0.06:
            comment = N
        else:
            words = []
            for _ in range(rng.randint(2, 9)):
                w = _mess_case(rng, rng.choice(FB_WORDS)) + rng.choice(FB_PUNCT)
                if rng.random() < 0.05:
                    w = str(rng.randint(1, 99)) + w
                if rng.random() < 0.05:
                    w = w + "-" + rng.choice(FB_WORDS)
                words.append(w)
            comment = _mess_space(rng, words)
        rows.append((i + 1, trip, rng.choice(["app", "app", "email"]), comment))
    rng.shuffle(rows)
    return rows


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
        "visible": {"trips": TRIPS_VISIBLE, "drivers": DRIVERS_VISIBLE,
                    "city_zones": ZONES_VISIBLE, "trip_feedback": FEEDBACK_VISIBLE},
        "hidden_1": {"trips": TRIPS_HIDDEN_1, "drivers": DRIVERS_HIDDEN_1,
                     "city_zones": ZONES_HIDDEN_1, "trip_feedback": FEEDBACK_HIDDEN_1},
        "hidden_2": {"trips": gen_trips_hidden_2(), "drivers": gen_drivers_hidden_2(),
                     "city_zones": gen_zones_hidden_2(), "trip_feedback": gen_feedback_hidden_2()},
    }
    for slug, tables in PROBLEM_TABLES.items():
        for test_id, data in datasets.items():
            for t in tables:
                write_csv(root / slug / "data" / test_id / f"{t}.csv", COLUMNS[t], data[t])
    print(f"Wrote datasets for {len(PROBLEM_TABLES)} problems into {root}/")


if __name__ == "__main__":
    main()
