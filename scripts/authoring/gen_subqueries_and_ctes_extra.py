"""Generate visible / hidden_1 / hidden_2 datasets for SQL problems sql-401..sql-406
(topic subqueries-and-ctes, "LearnLoop" online-course marketplace domain).

Usage:
    python scripts/authoring/gen_subqueries_and_ctes_extra.py [--root problems]

Tables:
    learners    (learner_id, full_name, country_code, signup_date)
    courses     (course_id, title, track, instructor, list_price)
    enrollments (enrollment_id, learner_id, course_id, track, paid_amount, enrolled_on, status)
    - learner_id is NULL for enrollments redeemed with a gift code
    - track is copied from courses so both tables always agree
    - status is 'paid' or 'refunded'

- visible  : small hand-crafted data shown to learners (Jan-Mar 2026).
- hidden_1 : hand-crafted edge cases (Nov 2025 - Feb 2026):
    * gift-code enrollments (NULL learner_id) in Data and Design (NOT IN trap)
    * learners whose only Data / Design enrollments were refunded
    * learners without any enrollment, learners with only refunded enrollments
    * learner 204: exactly 3 paid enrollments worth exactly 200 USD (>= boundary)
    * learner 213: 3 paid enrollments worth 199 USD (just below threshold)
    * learner 206: 1 paid + 2 refunded enrollments (status trap for counts)
    * Language: a track with a single enrollment; Coding: only refunded enrollments
    * Design has a month without paid revenue (2025-12) -> calendar gap
    * Data courses 301/302 tie at rank 1 (500 USD), 303 = 499 USD
    * Marketing courses 307/308 tie at rank 2 (200 USD)
    * an 800 USD refunded enrollment on course 304 (would jump to the top if status is ignored)
- hidden_2 : larger random data (fixed seed) + forced ties / boundaries / a sparse track.

All data is synthetic (invented people, courses and instructors) and in English.
Money amounts are whole US dollars. Output is deterministic: re-running produces identical CSVs.
NULL is written as an empty field.
"""
from __future__ import annotations

import argparse
import csv
import random
from datetime import date, timedelta
from pathlib import Path

TOPIC = "subqueries-and-ctes"

COLUMNS = {
    "learners": ["learner_id", "full_name", "country_code", "signup_date"],
    "courses": ["course_id", "title", "track", "instructor", "list_price"],
    "enrollments": ["enrollment_id", "learner_id", "course_id", "track", "paid_amount",
                    "enrolled_on", "status"],
}

PROBLEM_TABLES = {
    "sql-401-enrollments-of-data-learners": ["enrollments"],
    "sql-402-learners-never-paid-for-design": ["learners", "enrollments"],
    "sql-403-enrollment-share-of-track": ["enrollments"],
    "sql-404-committed-learners-derived-table": ["learners", "enrollments"],
    "sql-405-monthly-track-revenue-mom": ["enrollments"],
    "sql-406-top2-courses-per-track": ["enrollments", "courses"],
}

N = None  # NULL marker
P, R = "paid", "refunded"


def build_enrollments(courses: list[tuple], raw: list[tuple]) -> list[tuple]:
    """raw rows: (enrollment_id, learner_id, course_id, paid_amount, enrolled_on, status).
    enrollments.track is copied from courses so both tables always agree."""
    track = {c[0]: c[2] for c in courses}
    return [(eid, lid, cid, track[cid], amt, d, st) for eid, lid, cid, amt, d, st in raw]


# ---------------------------------------------------------------------------
# visible
# ---------------------------------------------------------------------------
V_LEARNERS = [
    (1, "Linh Tran", "VN", "2025-09-14"),
    (2, "Arjun Mehta", "SG", "2025-10-02"),
    (3, "Siti Rahman", "MY", "2025-10-19"),
    (4, "Kenji Watanabe", "JP", "2025-11-07"),
    (5, "Maya Santos", "PH", "2025-11-23"),
    (6, "Bao Nguyen", "VN", "2025-12-03"),
    (7, "Chloe Tan", "SG", "2025-12-18"),
    (8, "Putri Wulandari", "ID", "2026-01-06"),
    (9, "Niran Chaiyaporn", "TH", "2026-02-11"),
    (10, "Duc Pham", "VN", "2026-03-02"),
]
V_COURSES = [
    (1, "SQL Foundations", "Data", "Hana Ito", 60),
    (2, "Dashboard Storytelling", "Data", "Marco Bellini", 150),
    (3, "Python for Analysts", "Data", "Priya Raman", 120),
    (4, "Figma Essentials", "Design", "Lea Dubois", 45),
    (5, "Color Theory Lab", "Design", "Tomas Herrera", 30),
    (6, "UX Research Sprint", "Design", "Lea Dubois", 90),
    (7, "SEO Playbook", "Marketing", "Grace Lim", 25),
    (8, "Email Funnels", "Marketing", "Owen Fitzgerald", 35),
    (9, "Git and Terminal Basics", "Coding", "Samir Haddad", 40),
    (10, "JavaScript Mini Projects", "Coding", "Samir Haddad", 55),
    (11, "Business English Express", "Language", "Fiona Clarke", 70),
]
V_ENROLLMENTS = build_enrollments(V_COURSES, [
    (101, 1, 2, 150, "2026-01-04", P),
    (102, 1, 7, 50, "2026-01-09", P),
    (103, 2, 4, 90, "2026-01-11", P),
    (104, 3, 1, 60, "2026-01-15", R),
    (105, 3, 9, 40, "2026-01-20", P),
    (106, 4, 5, 30, "2026-01-22", P),
    (107, 2, 1, 60, "2026-02-02", P),
    (108, 5, 8, 50, "2026-02-05", P),
    (109, 1, 3, 120, "2026-02-08", P),
    (110, 6, 6, 90, "2026-02-12", P),
    (111, 4, 10, 55, "2026-02-14", R),
    (112, 7, 7, 35, "2026-02-18", P),
    (113, 3, 4, 45, "2026-02-21", P),
    (114, 5, 2, 150, "2026-03-01", P),
    (115, 2, 5, 60, "2026-03-03", P),
    (116, 8, 9, 80, "2026-03-06", P),
    (117, 6, 1, 60, "2026-03-10", P),
    (118, 8, 6, 90, "2026-03-14", R),
    (119, 7, 3, 120, "2026-03-18", P),
    (120, 1, 10, 55, "2026-03-25", P),
    (121, N, 8, 35, "2026-03-27", P),              # gift-code enrollment
])
VISIBLE = {"learners": V_LEARNERS, "courses": V_COURSES, "enrollments": V_ENROLLMENTS}

# ---------------------------------------------------------------------------
# hidden_1 (hand-crafted edge cases, see module docstring)
# ---------------------------------------------------------------------------
H1_LEARNERS = [
    (201, "Ananya Iyer", "SG", "2025-08-01"),
    (202, "Rafael Cruz", "PH", "2025-08-15"),
    (203, "Mei Ling Goh", "MY", "2025-09-03"),
    (204, "Quang Le", "VN", "2025-09-20"),
    (205, "Dewi Lestari", "ID", "2025-10-01"),
    (206, "Haruto Sato", "JP", "2025-10-12"),
    (207, "Pim Suwannarat", "TH", "2025-10-25"),
    (208, "Isabel Reyes", "PH", "2025-11-01"),
    (209, "Minh Anh Vo", "VN", "2025-11-09"),
    (210, "Farid Hakim", "MY", "2025-11-21"),
    (211, "Yuki Tanaka", "JP", "2025-12-04"),
    (212, "Ravi Kumar", "SG", "2025-12-19"),
    (213, "Thao Do", "VN", "2026-01-02"),
    (214, "Budi Santoso", "ID", "2026-01-30"),
]
H1_COURSES = [
    (301, "Forecasting with Spreadsheets", "Data", "Elena Kovac", 200),
    (302, "Power Query in Practice", "Data", "Hana Ito", 150),
    (303, "A/B Testing Fundamentals", "Data", "Priya Raman", 100),
    (304, "Statistics Without Tears", "Data", "Marco Bellini", 150),
    (305, "Logo Design Studio", "Design", "Tomas Herrera", 70),
    (306, "Content Calendar Mastery", "Marketing", "Grace Lim", 75),
    (307, "Paid Social Basics", "Marketing", "Owen Fitzgerald", 100),
    (308, "Brand Voice Workshop", "Marketing", "Grace Lim", 100),
    (309, "Influencer Outreach", "Marketing", "Nadia Petrov", 40),
    (310, "Docker for Beginners", "Coding", "Samir Haddad", 55),
    (311, "Japanese for Travel", "Language", "Aiko Mori", 65),
    (312, "Regex Puzzles", "Coding", "Samir Haddad", 15),
]
H1_ENROLLMENTS = build_enrollments(H1_COURSES, [
    # Data: 301 = 500, 302 = 500, 303 = 499, 304 = 200 (paid only)
    (5001, 201, 301, 200, "2025-11-03", P),
    (5002, 205, 301, 300, "2026-02-14", P),
    (5003, 201, 302, 150, "2025-12-10", P),
    (5004, 206, 302, 350, "2026-01-20", P),
    (5005, 207, 303, 200, "2025-12-31", P),
    (5006, 204, 304, 50, "2026-01-31", P),
    (5007, 208, 304, 150, "2026-02-01", P),
    (5008, 202, 304, 800, "2025-11-20", R),      # 202: only a refunded Data enrollment
    (5009, 209, 304, 600, "2026-02-10", R),
    (5023, N, 303, 100, "2026-02-27", P),         # gift-code Data enrollment
    (5027, 213, 303, 79, "2025-11-09", P),
    (5028, 213, 303, 60, "2025-12-01", P),
    (5029, 213, 303, 60, "2026-01-10", P),
    # Design: only course 305; 2025-12 has no paid revenue
    (5010, 202, 305, 70, "2025-11-15", P),
    (5011, 204, 305, 70, "2026-01-05", P),
    (5012, N, 305, 70, "2026-02-02", P),          # gift-code Design enrollment (NOT IN trap)
    (5013, 203, 305, 70, "2025-12-05", R),        # 203: only a refunded Design enrollment
    # Marketing: 306 = 300, 307 = 200, 308 = 200, 309 = 80
    (5014, 201, 306, 150, "2026-01-05", P),
    (5015, 210, 306, 150, "2025-11-28", P),
    (5016, 202, 307, 200, "2025-12-12", P),
    (5017, 203, 308, 200, "2026-01-22", P),
    (5018, 204, 309, 80, "2026-02-01", P),
    # Coding: refunded only
    (5019, 203, 310, 55, "2025-12-20", R),
    (5020, 211, 310, 110, "2026-02-20", R),
    (5022, 212, 312, 15, "2025-11-25", R),
    (5025, 206, 310, 55, "2026-01-21", R),
    (5026, 206, 312, 15, "2026-01-22", R),
    # Language: a single enrollment
    (5021, 203, 311, 65, "2026-01-14", P),
])
HIDDEN_1 = {"learners": H1_LEARNERS, "courses": H1_COURSES, "enrollments": H1_ENROLLMENTS}


# ---------------------------------------------------------------------------
# hidden_2 (random, fixed seed)
# ---------------------------------------------------------------------------
def gen_hidden_2(seed: int = 20261116) -> dict:
    """The sequence of rng calls is part of the dataset: changing it changes every row."""
    rng = random.Random(seed)
    first = ["An", "Bich", "Chen", "Dara", "Eka", "Farah", "Gia", "Hiro", "Indra", "Jun",
             "Kiet", "Lan", "Mika", "Nam", "Omar", "Ploy", "Rizal", "Sakura", "Tuan", "Uma",
             "Vy", "Wira"]
    last = ["Abdullah", "Bui", "Chua", "Dizon", "Endo", "Fong", "Gunawan", "Ho", "Ishii",
            "Jaidee", "Koh", "Mendoza", "Ngo", "Ong"]
    country_codes = ["VN", "SG", "TH", "MY", "ID", "PH", "JP"]
    instructors = ["Hana Ito", "Marco Bellini", "Priya Raman", "Lea Dubois", "Tomas Herrera",
                   "Grace Lim", "Owen Fitzgerald", "Samir Haddad", "Elena Kovac", "Nadia Petrov"]

    learners = []
    for lid in range(1001, 1401):
        signup = date(2025, 1, 1) + timedelta(days=rng.randint(0, 420))
        learners.append((lid, f"{rng.choice(first)} {rng.choice(last)}",
                         rng.choice(country_codes), signup.isoformat()))

    tracks = {
        "Data": (12, 40, 200), "Design": (10, 20, 120), "Marketing": (12, 15, 90),
        "Coding": (10, 25, 150),
    }
    courses = []
    cid = 2001
    for track, (n, lo, hi) in tracks.items():
        for i in range(n):
            courses.append((cid, f"{track} Course {i + 1:02d}", track, rng.choice(instructors),
                            rng.randint(lo, hi)))
            cid += 1
    # sparse track: Language (few enrollments, only some months -> calendar gaps)
    language = [(cid, "Spanish Conversation Basics", "Language", "Fiona Clarke", 60),
                (cid + 1, "Korean Hangul in a Week", "Language", "Aiko Mori", 35),
                (cid + 2, "French Pronunciation Clinic", "Language", "Fiona Clarke", 45)]
    courses += language
    random_courses = [c for c in courses if c[2] != "Language"]

    learner_ids = [c[0] for c in learners]
    no_enrollments = set(rng.sample(learner_ids, 45))
    start = date(2025, 4, 1)
    span = (date(2026, 3, 31) - start).days

    raw = []
    eid = 700001
    for lid in learner_ids:
        if lid in no_enrollments or lid >= 1398:  # 1398-1400: boundary learners, added below
            continue
        for _ in range(rng.randint(1, 15)):
            c = rng.choice(random_courses)
            amount = c[4] * rng.randint(1, 3)  # team seats
            status = P if rng.random() < 0.87 else R
            learner = lid if rng.random() > 0.02 else N
            d = start + timedelta(days=rng.randint(0, span))
            raw.append((eid, learner, c[0], amount, d.isoformat(), status))
            eid += 1
    for d, c, lid, amt, st in (("2025-05-03", language[0], 1004, 60, P),
                               ("2025-06-11", language[1], N, 35, P),
                               ("2025-09-21", language[1], 1005, 70, P),
                               ("2025-09-22", language[0], 1006, 60, P),
                               ("2025-12-01", language[2], 1008, 90, R),
                               ("2026-02-27", language[2], 1007, 45, P)):
        raw.append((eid, lid, c[0], amt, d, st)); eid += 1

    # boundary learners for the commitment threshold (>= 3 paid enrollments and >= 200 USD)
    data_courses = [c for c in courses if c[2] == "Data"]
    for lid, amounts in ((1398, [80, 70, 50]), (1399, [80, 70, 49]), (1400, [100, 100])):
        for a in amounts:
            raw.append((eid, lid, data_courses[0][0], a, "2025-10-15", P)); eid += 1
    raw.append((eid, 1400, data_courses[0][0], 100, "2025-10-16", R)); eid += 1

    # force ties in course revenue (paid enrollments only)
    def revenue() -> dict[int, int]:
        rev: dict[int, int] = {}
        for _, _, c, a, _, s in raw:
            if s == P:
                rev[c] = rev.get(c, 0) + a
        return rev

    by_track: dict[str, list[int]] = {}
    for c in courses:
        by_track.setdefault(c[2], []).append(c[0])
    rev = revenue()
    # Data: tie at rank 1 (dense_rank vs rank); Marketing: tie at rank 2
    for track, a, b in (("Data", 0, 1), ("Marketing", 1, 2)):
        ranked = sorted(by_track[track], key=lambda x: (-rev.get(x, 0), x))
        target, other = ranked[a], ranked[b]
        diff = rev[target] - rev[other]
        assert diff > 0
        raw.append((eid, rng.choice(learner_ids[:300]), other, diff, "2026-03-20", P)); eid += 1
    rev = revenue()
    d_ = sorted(by_track["Data"], key=lambda x: (-rev.get(x, 0), x))
    assert rev[d_[0]] == rev[d_[1]] > rev[d_[2]]
    m_ = sorted(by_track["Marketing"], key=lambda x: (-rev.get(x, 0), x))
    assert rev[m_[0]] > rev[m_[1]] == rev[m_[2]] > rev[m_[3]]

    rng.shuffle(raw)
    return {"learners": learners, "courses": courses,
            "enrollments": build_enrollments(courses, raw)}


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
    datasets = {"visible": VISIBLE, "hidden_1": HIDDEN_1, "hidden_2": gen_hidden_2()}
    for slug, tables in PROBLEM_TABLES.items():
        for test_id, data in datasets.items():
            for t in tables:
                write_csv(root / slug / "data" / test_id / f"{t}.csv", COLUMNS[t], data[t])
    print(f"Wrote datasets for {len(PROBLEM_TABLES)} problems into {root}/")


if __name__ == "__main__":
    main()
