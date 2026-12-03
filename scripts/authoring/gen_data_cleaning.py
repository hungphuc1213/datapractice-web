"""Generate visible / hidden_1 / hidden_2 datasets for topic data-cleaning (problems sql-701..sql-710).

Usage:
    python scripts/authoring/gen_data_cleaning.py [--root problems]

Domain: "StayNest", a fictional hotel-booking platform. Bookings are exported from the website,
the mobile app, partner travel agencies and front-desk staff, and nobody validated the input.
All names, hotels and values are invented.

- `bookings`: messy booking export: inconsistent case and spaces in guest names (NULL / blank too),
  nationality written many ways ('Viet Nam', 'VN', ' vietnam ', 'Korea, South', 'KR'...),
  inconsistent booking_status ('Confirmed', 'CONFIRMED ', 'confirm', 'cancelled', 'no show'...),
  negative / NULL nightly_rate, `check_in` stored as TEXT in mixed formats (and impossible dates),
  exact duplicate rows, repeated bookings and ties on `created_at`.
- `hotels`: the hotel catalog (some hotels never booked).

- visible  : small hand-crafted data shown to learners.
- hidden_1 : hand-crafted edge cases (unseen variants that must stay untouched, leap days,
             year range limits, double spaces, full month names, all ties, NULL keys...).
- hidden_2 : larger random data (fixed seed) with injected duplicates and ties.
Per-problem variations are applied in `VARIANTS` (e.g. an all-NULL column for sql-706).

Output is deterministic (seeded): re-running produces identical CSVs. NULL = empty field.
A "blank" text value cannot be an empty string in CSV, so blanks are written as spaces only.
"""
from __future__ import annotations

import argparse
import csv
import random
from datetime import date, datetime, timedelta
from pathlib import Path

TOPIC = "data-cleaning"

COLUMNS = {
    "bookings": ["booking_id", "guest_id", "guest_name", "nationality", "hotel_id",
                 "booking_status", "nightly_rate", "check_in", "created_at"],
    "hotels": ["hotel_id", "hotel_name", "city"],
}

PROBLEM_TABLES = {
    "sql-701-repeated-guest-names": ["bookings"],
    "sql-702-standardize-booking-status": ["bookings"],
    "sql-703-unify-guest-nationality": ["bookings"],
    "sql-704-fill-missing-guest-names": ["bookings"],
    "sql-705-clean-nightly-rates-per-hotel": ["bookings", "hotels"],
    "sql-706-booking-data-quality-profile": ["bookings"],
    "sql-707-first-booking-per-guest": ["bookings"],
    "sql-708-exact-duplicate-bookings": ["bookings"],
    "sql-709-parse-mixed-check-in-dates": ["bookings"],
    "sql-710-end-to-end-clean-bookings": ["bookings"],
}

N = None  # NULL marker

# ---------------------------------------------------------------------------
# bookings
# (booking_id, guest_id, guest_name, nationality, hotel_id, booking_status, nightly_rate,
#  check_in, created_at)
# ---------------------------------------------------------------------------
BOOKINGS_VISIBLE = [
    (1, 501, "Linh Pham", "Vietnam", 1, "Confirmed", 85, "2025-03-07", "2025-02-10 09:15:00"),
    (2, 502, "jae-won choi", "Korea, South", 2, "CONFIRMED ", 120, "07/03/2025", "2025-02-11 10:02:00"),
    (3, 503, "  Aiko Tanaka ", "Japan", 3, "confirm", 95, "2025.03.08", "2025-02-12 18:30:00"),
    (4, 501, "LINH PHAM", "Viet Nam", 4, "Canceled", -85, "9 Mar 2025", "2025-02-13 20:00:00"),
    (5, 504, N, " vietnam ", 2, "cancelled", N, "TBD", "2025-02-14 21:10:00"),
    (6, 505, "   ", "KR", 3, "No-Show", 0, "2025-02-30", "2025-02-15 11:00:00"),
    (7, 502, "Jae-won Choi", "South Korea", 5, "no show", 140, N, "2025-02-15 12:45:00"),
    (8, 506, "marco bellini", "VN", 1, " Confirmed", 70, "2025-03-11", "2025-02-16 14:00:00"),
    (9, 503, "Aiko Tanaka", "Thailand", 2, N, 110, "11/03/2025", "2025-02-12 18:30:00"),
    (10, 507, "Sofia Reyes", "japan", 5, "on hold", 150, "2025-03-12 ", "2025-02-17 09:00:00"),
    (11, N, "walk-in guest", "Vietnam", 1, "Confirmed", 60, "  ", "2025-02-17 10:00:00"),
    (12, 506, "Marco Bellini", "Vietnam", 1, "Confirmed", 70, "2025-03-11", "2025-02-05 08:00:00"),
    (13, 508, "Noor Haddad", "Italia", 2, "confirmed", 120, "14 mar 2025", "2025-02-18 19:00:00"),
    (14, 508, "Noor Haddad", "Italia", 2, "confirmed", 120, "14 mar 2025", "2025-02-18 19:00:05"),
    (15, 504, N, " vietnam ", 2, "cancelled", N, "TBD", "2025-02-14 21:11:00"),
    (16, 509, "Chloe Park", "K.R.", 3, "Confirmed", 95, "29/02/2024", "2024-01-20 20:00:00"),
    (17, 510, "Tomas Novak", "   ", 4, "Confirm", 130, "Mar 15 2025", "2025-02-19 17:20:00"),
    (18, 505, "Hana Sato", "jp", 3, "No-show", 100, "2025-13-01", "2025-02-20 13:00:00"),
    (19, 507, "sofia reyes", "Japan", 5, "on hold", 150, "2025-03-12", "2025-02-17 09:00:30"),
    (20, 511, "Omar Diallo", "Republic of Korea", 5, "CHECKED-OUT", -150, "31/04/2025",
     "2025-02-21 21:45:00"),
]

BOOKINGS_HIDDEN_1 = [
    # unseen nationality variants that must stay untouched; unseen statuses -> INITCAP
    (201, 601, "  zoe  ADAMS  ", "Viet-Nam", 11, "CANCELED ", 90, " 2025-03-07 ", "2025-01-05 10:00:00"),
    (202, 601, "Zoe Adams", "Korea South", 12, "Cancelled.", 90, "2024-02-29", "2025-01-05 10:00:00"),
    (203, 601, "zoe adams", "Viet  Nam", 13, "in progress", 80, "2025-02-29", "2025-01-05 10:00:00"),
    (204, 602, "Emile Laurent", "S. Korea", 11, "CONFIRM", 0, "29/02/2025", "2025-01-06 09:00:00"),
    (205, 602, "EMILE LAURENT", "korea, south", 11, "confirmed", -5, "29 Feb 2024", "2025-01-06 08:59:59"),
    (206, 603, "      ", "v.n.", 14, "   ", N, "29 feb 2025", "2025-01-07 12:00:00"),
    (207, 603, N, "   ", 14, N, N, "   ", "2025-01-07 12:00:00"),
    (208, 604, "Ivy Chen", "JP", 15, "checked out", 145, "2025.3.7", "2025-01-08 15:00:00"),
    (209, 604, "Ivy Chen", "Japan", 15, "Checked Out", 145, "1999-12-31", "2025-01-08 14:00:00"),
    (210, 604, "ivy chen", "Nippon", 16, "pending payment", 60, "2100-01-01", "2025-01-08 16:00:00"),
    (211, 605, "Felix Moreau", "VN", 16, "noshow", 75, "07/03/25", "2025-01-09 10:00:00"),
    (212, 605, "felix moreau", " KOREA, SOUTH ", 16, "no  show", 75, "7  Mar 2025", "2025-01-09 10:00:00"),
    (213, 605, "Felix Moreau", "VIETNAM", 17, "No_Show", 75, "7 March 2025", "2025-01-09 11:00:00"),
    (214, N, "Front Desk", "Vietnam", 11, "Confirmed", 55, "2025-03-31", "2025-01-10 10:00:00"),
    (215, N, "Front Desk", "Vietnam", 11, "Confirmed", 55, "2025-03-31", "2025-01-10 10:00:01"),
    (216, 606, "Grace  Kim", "Korea (South)", N, "Confirmed", 110, "00/03/2025", "2025-01-11 10:00:00"),
    (217, 606, "Grace  Kim", "Korea (South)", N, "Confirmed", 110, "00/03/2025", "2025-01-11 10:00:02"),
    (218, 606, "Grace  Kim", "Korea (South)", N, "Confirmed", 110, "00/03/2025", "2025-01-11 10:00:03"),
    (219, 607, "Omar Diallo", "Senegal ", 12, "confirmed", 130, "31/12/2024", "2025-01-12 18:00:00"),
    (220, 607, "Omar Diallo", "senegal", 12, "Confirmed", 130, "2024.12.31", "2025-01-12 17:00:00"),
    (221, 608, "Hana Sato", "Japan", 13, "NO-SHOW", 0, "31 Dec 2024", "2025-01-13 20:00:00"),
    (222, 608, "Hana Sato", "Japan", 13, "NO-SHOW", 0, "31 Dec 2024", "2025-01-13 20:00:00"),
    (223, 609, "linh pham", "vn", 17, "Canceled", -1, "2025-04-31", "2025-01-14 09:00:00"),
    (224, 609, "Linh Pham", "v.n", 18, "cancelled", N, "31/06/2025", "2025-01-14 09:30:00"),
    (225, 610, "Tomas Novak", "Czechia", 18, "Cancel", 95, "2025-06-30", "2025-01-15 11:00:00"),
    (226, 610, "Tomas Novak", "Czechia", 18, "Cancel", 95, "2025-06-30", "2025-01-15 11:00:00"),
    (227, 611, "Marco Bellini", "N/A", 19, "Confirmed", 100, "TBD", "2025-01-16 13:00:00"),
    (228, 611, "Marco Bellini", "Italy", 19, "Confirmed", 100, "30/06/2025", "2025-01-16 12:00:00"),
    (229, 612, "Mia Rossi", "Italy", 99, "confirmed", 65, "2000-01-01", "2025-01-17 19:00:00"),
    (230, 612, "Mia Rossi", "Italy", 99, "confirmed", 65, "2099-12-31", "2025-01-17 19:00:00"),
    (231, 613, "  CHLOE PARK", " south korea ", 11, "Confirmed", 125, "1 Jan 2025", "2025-01-18 08:00:00"),
    (232, 614, "Ben  Okafor", "nigeria", 12, "on Hold", 70, "2025.02.28", "2025-01-19 08:00:00"),
    (233, 615, "Jae-won Choi", "Republic Of Korea", 13, "Confirmed", 88, "07 Mar 2025", "2025-01-20 08:00:00"),
    (234, 615, "jae-won  choi", "kr", 14, "checked-out", 88, "Sept 7 2025", "2025-01-20 09:00:00"),
    # near-duplicate of 225/226: only the letter case of the name differs -> not an exact copy
    (235, 610, "TOMAS NOVAK", "Czechia", 18, "Cancel", 95, "2025-06-30", "2025-01-15 11:00:09"),
]

# Name / variant pools for the random dataset
FIRST = ["Linh", "Minh", "Aiko", "Jae-won", "Sofia", "Marco", "Noor", "Chloe", "Hana", "Omar",
         "Ivy", "Felix", "Zoe", "Grace", "Ben", "Mia", "Tomas", "Nina", "Ravi", "Yuna"]
LAST = ["Pham", "Choi", "Tanaka", "Bellini", "Reyes", "Haddad", "Park", "Sato", "Diallo",
        "Chen", "Moreau", "Adams", "Kim", "Okafor", "Rossi", "Novak", "Hoang", "Lindqvist"]
NATIONALITY_VARIANTS = [
    "Vietnam", "Viet Nam", "VN", " vietnam ", "vietnam", "VIET NAM", "V.N.", "Vietnam ",
    "South Korea", "Korea, South", "KR", "south korea", " KOREA, SOUTH", "Republic of Korea",
    "K.R.", "Japan", "japan", "JP", " jp", "JAPAN ",
    "Thailand", "Italy", "Italia", "Senegal", "France",
    "Viet-Nam", "Korea South", "S. Korea", "Nippon", "Viet  Nam", "N/A", None, "   ",
]
STATUS_VARIANTS = [
    "Confirmed", "CONFIRMED ", "confirmed", " Confirmed", "confirm", "Confirm", "Cancelled",
    "canceled", "CANCELLED", "Canceled ", "No-Show", "no show", "NO SHOW ", "no-show",
    "Checked Out", "checked-out", "CHECKED OUT", "on hold", "ON HOLD", "noshow", "pending payment",
    None, "  ",
]
MON = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
BAD_DATES = ["TBD", "2025-02-30", "2025-02-29", "29/02/2025", "2023-02-29", "31/09/2024",
             "2024-04-31", "2025-13-01", "13/13/2024", "Mar 15 2025", "2025-3-7", "7/3/2025",
             "1999-12-31", "2100-01-01", "unknown", "32 Mar 2025", "7 March 2025", "2025/03/07",
             "20250307", "0000-01-01", "2025.02.29", "31 Apr 2025"]
GOOD_EDGE_DATES = ["2024-02-29", "29/02/2024", "29 Feb 2024", "29 FEB 2024", "2024.02.29",
                   "2000-01-01", "31/12/2099", "31 Dec 2024", "01 Jan 2025"]


def _messy_name(rng: random.Random, name: str) -> str:
    style = rng.random()
    if style < 0.35:
        out = name
    elif style < 0.5:
        out = name.lower()
    elif style < 0.6:
        out = name.upper()
    elif style < 0.75:
        out = "  " + name + " "
    elif style < 0.85:
        out = name.lower() + "  "
    else:
        out = " " + name.upper()
    if rng.random() < 0.05:
        out = out.replace(" ", "  ", 1) if out.strip() == out else out
    return out


def _format_date(rng: random.Random, d: date) -> str:
    fmt = rng.randrange(6)
    if fmt in (0, 1):
        s = d.isoformat()
    elif fmt == 2:
        s = d.strftime("%Y.%m.%d")
    elif fmt == 3:
        s = d.strftime("%d/%m/%Y")
    elif fmt == 4:
        s = f"{d.day} {MON[d.month - 1]} {d.year}"
    else:
        s = f"{d.day:02d} {MON[d.month - 1].lower()} {d.year}"
    if rng.random() < 0.12:
        s = " " + s + " "
    return s


def gen_bookings_hidden_2(seed: int = 7102026) -> list[tuple]:
    rng = random.Random(seed)
    guests = {}
    for gid in range(801, 841):
        guests[gid] = f"{rng.choice(FIRST)} {rng.choice(LAST)}"
    rows: list[tuple] = []
    bid = 3000
    base = datetime(2025, 1, 1, 8, 0, 0)
    for _ in range(80):
        bid += rng.randint(1, 3)
        gid = rng.choice(list(guests)) if rng.random() > 0.06 else None
        r = rng.random()
        if gid is None:
            name = rng.choice(["walk-in guest", "Walk-In Guest", "front desk"])
        elif r < 0.08:
            name = None
        elif r < 0.14:
            name = rng.choice(["   ", " ", "      "])
        else:
            name = _messy_name(rng, guests[gid])
        nat = rng.choice(NATIONALITY_VARIANTS)
        hotel = rng.randint(21, 28) if rng.random() > 0.05 else rng.choice([None, 99])
        status = rng.choice(STATUS_VARIANTS)
        p = rng.random()
        if p < 0.08:
            rate = None
        elif p < 0.16:
            rate = -rng.choice([40, 55, 80, 95, 120])
        elif p < 0.22:
            rate = 0
        else:
            rate = rng.choice([45, 60, 75, 85, 95, 110, 125, 140, 180])
        d = date(2024, 6, 1) + timedelta(days=rng.randint(0, 540))
        q = rng.random()
        if q < 0.07:
            ci = None
        elif q < 0.12:
            ci = rng.choice(["   ", " "])
        elif q < 0.30:
            ci = rng.choice(BAD_DATES)
        elif q < 0.38:
            ci = rng.choice(GOOD_EDGE_DATES)
        else:
            ci = _format_date(rng, d)
        created = base + timedelta(minutes=rng.randint(0, 60 * 24 * 150))
        rows.append((bid, gid, name, nat, hotel, status, rate, ci, created.strftime("%Y-%m-%d %H:%M:%S")))

    # exact duplicates (same business columns, new id, later created_at)
    for src in rng.sample(rows, 7):
        for k in range(rng.choice([1, 1, 2])):
            bid += 1
            t = datetime.fromisoformat(src[8]) + timedelta(seconds=3 * (k + 1))
            rows.append((bid,) + src[1:8] + (t.strftime("%Y-%m-%d %H:%M:%S"),))
    # near-duplicates: same row but the name is typed in upper case (not an exact copy)
    named = [r for r in rows if r[2] and r[2].strip() and r[2] != r[2].upper()]
    for src in rng.sample(named, 3):
        bid += 1
        t = datetime.fromisoformat(src[8]) + timedelta(seconds=7)
        rows.append((bid, src[1], src[2].upper()) + src[3:8] + (t.strftime("%Y-%m-%d %H:%M:%S"),))
    # repeated bookings of the same guest + hotel with a different spelling, some tied on
    # created_at, some created earlier than the original despite a larger booking_id
    for src in rng.sample([r for r in rows if r[1] is not None and r[4] is not None], 8):
        bid += 1
        t = datetime.fromisoformat(src[8])
        shift = rng.choice([0, 0, -3600, 120])
        t2 = (t + timedelta(seconds=shift)).strftime("%Y-%m-%d %H:%M:%S")
        name = src[2].strip().title() if src[2] and src[2].strip() else src[2]
        rows.append((bid, src[1], name, rng.choice(NATIONALITY_VARIANTS), src[4],
                     rng.choice(STATUS_VARIANTS), src[6], src[7], t2))
    # a different hotel by the same guest at exactly the same second (tie for sql-707)
    for src in rng.sample([r for r in rows if r[1] is not None], 4):
        bid += 1
        rows.append((bid, src[1], src[2], src[3], rng.randint(21, 28), "Confirmed", 85,
                     "2025-05-01", src[8]))
    rng.shuffle(rows)
    return rows


# ---------------------------------------------------------------------------
# hotels (hotel_id, hotel_name, city)
# ---------------------------------------------------------------------------
HOTELS_VISIBLE = [
    (1, "Harborlight Inn", "Da Nang"),
    (2, "Maple Court Suites", "Busan"),
    (3, "Cedar Loft Hotel", "Kyoto"),
    (4, "Lantern Bay Resort", "Hoi An"),
    (5, "Skyline Nest", "Seoul"),
    (6, "Willow Garden Hostel", "Osaka"),
]

HOTELS_HIDDEN_1 = [
    (11, "Coral Step Lodge", "Nha Trang"),
    (12, "Pinecrest House", "Sapporo"),
    (13, "Riverstone Hotel", "Hanoi"),
    (14, "Blue Kite Inn", "Jeju"),
    (15, "Amber Terrace", "Nara"),
    (16, "Seabreeze Cabins", "Phu Quoc"),
    (17, "Old Mill Suites", "Gyeongju"),
    (18, "Lotus Pier Hotel", "Hue"),
    (19, "Moonwell Ryokan", "Hakone"),
    (20, "Quiet Dune Retreat", "Mui Ne"),
]

HOTELS_HIDDEN_2 = [
    (21, "Copper Gate Hotel", "Ho Chi Minh City"),
    (22, "North Star Inn", "Incheon"),
    (23, "Bamboo Court", "Da Lat"),
    (24, "Saltwind Lodge", "Fukuoka"),
    (25, "Granite Peak Hotel", "Sokcho"),
    (26, "Orchid Lane Suites", "Can Tho"),
    (27, "Willowmere House", "Kanazawa"),
    (28, "Desert Rose Inn", "Phan Thiet"),
    (29, "Unbooked Pavilion", "Daegu"),
    (30, "Second Quiet Inn", "Kobe"),
]


# ---------------------------------------------------------------------------
# per-problem variations
# ---------------------------------------------------------------------------
def _null_column(rows: list[tuple], idx: int) -> list[tuple]:
    return [r[:idx] + (None,) + r[idx + 1:] for r in rows]


def _blank_column(rows: list[tuple], idx: int) -> list[tuple]:
    return [r[:idx] + (" " * (1 + i % 3),) + r[idx + 1:] for i, r in enumerate(rows)]


VARIANTS = {
    # sql-706: an all-NULL column (nationality) in hidden_2 and an all-blank column
    # (booking_status) in hidden_1
    ("sql-706-booking-data-quality-profile", "hidden_2", "bookings"): lambda rows: _null_column(rows, 3),
    ("sql-706-booking-data-quality-profile", "hidden_1", "bookings"): lambda rows: _blank_column(rows, 5),
}


# ---------------------------------------------------------------------------
def write_csv(path: Path, columns: list[str], rows: list[tuple]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="", encoding="utf-8") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(columns)
        for row in rows:
            w.writerow(["" if v is None else v for v in row])


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", default="problems")
    args = ap.parse_args()
    root = Path(args.root) / TOPIC

    datasets = {
        "visible": {"bookings": BOOKINGS_VISIBLE, "hotels": HOTELS_VISIBLE},
        "hidden_1": {"bookings": BOOKINGS_HIDDEN_1, "hotels": HOTELS_HIDDEN_1},
        "hidden_2": {"bookings": gen_bookings_hidden_2(), "hotels": HOTELS_HIDDEN_2},
    }
    for slug, tables in PROBLEM_TABLES.items():
        for test_id, data in datasets.items():
            for t in tables:
                rows = data[t]
                fn = VARIANTS.get((slug, test_id, t))
                if fn:
                    rows = fn(rows)
                write_csv(root / slug / "data" / test_id / f"{t}.csv", COLUMNS[t], rows)
    print(f"Wrote datasets for {len(PROBLEM_TABLES)} problems into {root}/")


if __name__ == "__main__":
    main()
