"""Generate visible / hidden_1 / hidden_2 datasets for the window-functions topic (sql-601..sql-610).

Usage:
    python scripts/authoring/gen_window_functions.py [--root problems]

Domain: "Melodia", a fictional music-streaming service.
Tables:
    artists       (artist_id, artist_name, genre, home_city, label)
    tracks        (track_id, artist_id, track_title, genre, release_year, length_sec, monthly_streams)
    ratings       (track_id, avg_score, votes)
    monthly_stats (track_id, month, streams)

- visible  : small hand-crafted catalog shown to learners (shared by all problems of the topic).
             Already contains ties (release_year, monthly_streams, length_sec, avg_score, streams),
             NULL values, a missing month and an orphan monthly_stats row.
- hidden_1 : hand-crafted edge cases (three tracks of one artist in the same year, ties at the
             top-2 boundary, ties at both ends of length_sec, NULL streams / genre / year / length,
             vote-count boundaries 49 / 50, orphan ratings and stats rows, a track of an artist that
             does not exist, a label with a single track, gaps of several months).
- hidden_2 : larger random catalog (fixed seed per problem) + trap rows.

All names and numbers are invented. Output is deterministic: re-running produces identical CSVs.
NULL is written as an empty field, dates as YYYY-MM-DD.
"""
from __future__ import annotations

import argparse
import csv
import random
from pathlib import Path

TOPIC = "window-functions"
N = None  # NULL marker

COLUMNS = {
    "artists": ["artist_id", "artist_name", "genre", "home_city", "label"],
    "tracks": ["track_id", "artist_id", "track_title", "genre", "release_year", "length_sec",
               "monthly_streams"],
    "ratings": ["track_id", "avg_score", "votes"],
    "monthly_stats": ["track_id", "month", "streams"],
}

PROBLEM_TABLES = {
    "sql-601-streams-vs-catalog-average": ["tracks"],
    "sql-602-streams-vs-genre-average": ["tracks"],
    "sql-603-three-ways-to-rank-ratings": ["tracks", "ratings"],
    "sql-604-years-between-track-releases": ["tracks"],
    "sql-605-running-streams-per-artist": ["tracks", "monthly_stats"],
    "sql-606-top2-tracks-per-genre": ["tracks"],
    "sql-607-genre-streams-moving-average": ["tracks", "monthly_stats"],
    "sql-608-longest-and-shortest-track": ["tracks"],
    "sql-609-label-streams-ladder": ["artists", "tracks"],
    "sql-610-indie-label-monthly-report": ["artists", "tracks", "monthly_stats"],
}

K = 1_000

# ---------------------------------------------------------------------------
# visible (shared)
# ---------------------------------------------------------------------------
ARTISTS_VISIBLE = [
    # artist_id, artist_name, genre, home_city, label
    (1, "Nova Kestrel", "Pop", "Lisbon", "Brightline Records"),
    (2, "The Paper Owls", "Indie", "Portland", "Little Harbor"),
    (3, "Mira Sol", "Electronic", "Berlin", N),
    (4, "Dusk Avenue", "Indie", "Manchester", "Brightline Records"),
    (5, "Koa Reyes", "Hip-Hop", "Atlanta", "Northvale Music"),
    (6, "Lumen Choir", "Electronic", "Oslo", "Little Harbor"),
    (7, "Juniper Vale", "Folk", "Dublin", N),
    (8, "Static Bloom", "Pop", "Seoul", "Northvale Music"),
    (9, "Moss Parade", "Indie", "Glasgow", N),
    (10, "Ruby Fathom", "Jazz", "New Orleans", "Saltmarsh Sound"),
]

TRACKS_VISIBLE = [
    # track_id, artist_id, track_title, genre, release_year, length_sec, monthly_streams
    (1, 1, "Golden Static", "Pop", 2019, 204, 1_250 * K),
    (2, 1, "Paper Satellites", "Pop", 2021, 188, 2_400 * K),
    (3, 1, "Night Bus Home", "Pop", 2021, 231, 980 * K),
    (4, 2, "Cardboard Kingdom", "Indie", 2018, 245, 610 * K),
    (5, 2, "Lighthouse Static", "Indie", 2022, 199, 455 * K),
    (6, 3, "Glass Tide", "Electronic", 2020, 362, 720 * K),
    (7, 3, "Orbit Sketch", "Electronic", 2023, 298, N),
    (8, 4, "Rain on Carver Street", "Indie", 2016, 214, 455 * K),
    (9, 4, "Slow Lanterns", "Indie", 2020, 214, 120 * K),
    (10, 4, "Lemon Sky Motel", "Indie", N, 260, 88 * K),
    (11, 5, "Concrete Psalm", "Hip-Hop", 2019, 176, 1_900 * K),
    (12, 5, "Midnight Ledger", "Hip-Hop", 2019, 192, 1_100 * K),
    (13, 5, "Blue Receipt", "Hip-Hop", 2024, N, 640 * K),
    (14, 6, "Fjord Pulse", "Electronic", 2021, 415, 260 * K),
    (15, 6, "Aurora Loop", "Electronic", 2021, 330, 720 * K),
    (16, 7, "Willow and Wire", "Folk", 2017, 238, 95 * K),
    (17, 7, "Turf Smoke", N, 2022, 201, 40 * K),
    (18, 8, "Neon Persimmon", "Pop", 2020, 183, 3_100 * K),
    (19, 8, "Second Skin", "Pop", 2023, 183, N),
    (20, 2, "Harbor Lights Again", "Indie", 2022, 207, 150 * K),
    (21, 9, "Quiet Engine", "Indie", 2021, 230, 70 * K),
    (22, 10, "Low Tide Waltz", "Jazz", 2018, 312, 52 * K),
]

RATINGS_VISIBLE = [
    # track_id, avg_score, votes
    (1, 4.2, 1200),
    (2, 4.6, 3400),
    (3, 4.2, 800),
    (4, 3.9, 150),
    (5, 4.6, 95),
    (6, 4.4, 610),
    (7, 4.8, 30),     # too few votes
    (8, 4.2, 410),
    (9, N, 0),        # no score yet
    (11, 4.6, 2900),
    (12, 3.7, 1500),
    (14, 4.4, 50),    # boundary: exactly 50 votes
    (15, 3.9, 220),
    (16, 4.1, 75),
    (18, 4.0, 5100),
    (19, 4.9, 12),    # too few votes
    (20, 3.5, 49),    # just below the boundary
    (99, 4.7, 600),   # orphan: track 99 does not exist
]

MONTHLY_VISIBLE = [
    # track_id, month, streams
    (1, "2026-01-01", 98 * K),
    (2, "2026-01-01", 210 * K),
    (1, "2026-02-01", 91 * K),
    (2, "2026-02-01", 260 * K),
    (3, "2026-02-01", 75 * K),
    (1, "2026-03-01", 88 * K),
    (2, "2026-03-01", 240 * K),
    (3, "2026-03-01", N),       # not reported
    (4, "2026-01-01", 31 * K),
    (5, "2026-01-01", 40 * K),
    (4, "2026-02-01", 29 * K),
    (5, "2026-03-01", 52 * K),
    (20, "2026-03-01", 29 * K),
    (8, "2026-01-01", 37 * K),
    (9, "2026-01-01", 12 * K),
    (8, "2026-03-01", 35 * K),
    (9, "2026-04-01", 15 * K),
    (21, "2026-02-01", 9 * K),
    (21, "2026-04-01", 11 * K),
    (6, "2026-01-01", 64 * K),
    (6, "2026-02-01", 70 * K),
    (15, "2026-04-01", 58 * K),  # Electronic has no March row
    (18, "2026-02-01", 300 * K),
    (17, "2026-01-01", 5 * K),   # track with unknown genre
    (77, "2026-02-01", 50 * K),  # orphan: track 77 does not exist
]

# ---------------------------------------------------------------------------
# hidden_1 (hand-crafted edge cases, shared)
# ---------------------------------------------------------------------------
ARTISTS_HIDDEN_1 = [
    (11, "Halcyon Drift", "Electronic", "Reykjavik", "Polar Static Records"),
    (12, "Brass Monsoon", "Jazz", "Mumbai", N),
    (13, "Cedar and Smoke", "Folk", "Nashville", "Saltmarsh Sound"),
    (14, "Yuki Tanabe", "Pop", "Osaka", "Polar Static Records"),
    (15, "Grey Parade", "Indie", "Leeds", "Brightline Records"),
    (16, "Las Lunas", "Indie", "Bogota", N),
    (17, "Ozone Kids", "Hip-Hop", "Toronto", "Northvale Music"),
    (18, "Single Spark", "Pop", "Perth", "Ember Lane"),
    (19, "Echo Ward", "Indie", "Cardiff", "Little Harbor"),
    (20, "Quiet Hours Club", "Ambient", "Kyoto", "Little Harbor"),  # no tracks at all
]

TRACKS_HIDDEN_1 = [
    # Pop / Yuki Tanabe: three tracks in the same year, streams tie at the top-2 boundary
    (201, 14, "Sakura Signal", "Pop", 2015, 201, 5_000 * K),
    (202, 14, "Paper Lantern Kiss", "Pop", 2015, 214, 3_200 * K),
    (203, 14, "Osaka Overdrive", "Pop", 2015, 201, 3_200 * K),
    (204, 14, "Late Train Ballad", "Pop", N, 260, 9_000 * K),
    (205, 18, "Lone Ember", "Pop", 2019, 190, 750 * K),
    (206, 14, "Unreleased Demo", "Pop", 2024, N, N),
    # Electronic / Halcyon Drift: length ties at both ends, streams tie, NULL streams
    (207, 11, "Glacier Code", "Electronic", 2012, 402, 410 * K),
    (208, 11, "Northern Relay", "Electronic", 2017, 402, 410 * K),
    (209, 11, "Ice Choir", "Electronic", 2017, 288, N),
    (210, 11, "Magnet North", "Electronic", 2025, 288, 15 * K),
    # Jazz / Brass Monsoon (no label)
    (211, 12, "Monsoon Brass", "Jazz", 2010, 355, 61 * K),
    (212, 12, "Chai at Midnight", "Jazz", 2013, 298, 47 * K),
    # Folk / Cedar and Smoke
    (213, 13, "Pine Hollow", "Folk", 2008, 241, 33 * K),
    (214, 13, "Smoke Signals", "Folk", 2021, 199, 33 * K),
    (215, 13, "Kettle Song", "Folk", 2021, 199, N),
    # Indie / Grey Parade (label)
    (216, 15, "Grey Mondays", "Indie", 2019, 222, 280 * K),
    (217, 15, "Bus Shelter Sonnet", "Indie", 2020, 205, 190 * K),
    (218, 15, "Leeds by Night", "Indie", N, 233, 95 * K),
    # Indie / Las Lunas (no label)
    (219, 16, "Luna Roja", "Indie", 2022, 244, 520 * K),
    (220, 16, "Bogota Rain", "Indie", 2022, 211, 520 * K),
    # Hip-Hop / Ozone Kids
    (221, 17, "Cold Cash Winter", "Hip-Hop", 2018, 168, 2_700 * K),
    (222, 17, "Six Rings", "Hip-Hop", 2023, 185, 2_700 * K),
    (223, 17, "Skit (Interlude)", N, 2023, 45, 12_000 * K),     # unknown genre, huge streams
    # track of an artist that does not exist in artists
    (224, 99, "Ghost Feature", "Pop", 2021, 180, 1_500 * K),
    # Indie / Echo Ward (Little Harbor)
    (225, 19, "Echo Ward Theme", "Indie", 2016, 210, 60 * K),
]

RATINGS_HIDDEN_1 = [
    (201, 4.5, 9000),
    (202, 4.5, 4000),
    (203, 4.5, 700),     # 3-way tie: titles not in track_id order
    (204, 4.9, 49),      # just below the boundary
    (205, 4.0, 50),      # boundary: exactly 50 votes
    (207, 4.3, 300),
    (208, N, 120),
    (210, 4.3, 51),
    (211, 3.8, 80),
    (212, 4.7, 30),
    (213, 4.1, 1000),
    (214, 4.1, 1000),
    (216, 3.6, 500),
    (219, 4.8, 2200),
    (221, 4.0, 3000),
    (222, 4.4, 1800),
    (223, 2.9, 60),
    (224, 4.6, 900),
    (888, 5.0, 999),     # orphan rating
]

MONTHLY_HIDDEN_1 = [
    (201, "2025-11-01", 410 * K),
    (202, "2025-11-01", 380 * K),
    (203, "2025-11-01", 380 * K),
    (201, "2025-12-01", 395 * K),
    (202, "2025-12-01", N),
    (203, "2025-12-01", 120 * K),
    (201, "2026-02-01", 500 * K),
    (204, "2026-02-01", 760 * K),
    (205, "2026-03-01", 64 * K),
    (207, "2025-09-01", 33 * K),
    (208, "2025-09-01", 29 * K),
    (207, "2025-10-01", 31 * K),
    (208, "2026-01-01", 44 * K),
    (210, "2026-02-01", 2 * K),
    (211, "2026-03-01", 5 * K),
    (213, "2025-10-01", 2_500),
    (214, "2025-10-01", 2_500),
    (216, "2025-12-01", 21 * K),
    (217, "2025-12-01", 18 * K),
    (218, "2025-12-01", 21 * K),
    (216, "2026-01-01", 18 * K),
    (217, "2026-01-01", N),
    (218, "2026-03-01", 9 * K),
    (225, "2026-01-01", 4 * K),
    (225, "2026-03-01", 4 * K),
    (219, "2026-01-01", 60 * K),
    (220, "2026-01-01", 55 * K),
    (221, "2026-01-01", 210 * K),
    (221, "2026-02-01", 190 * K),
    (222, "2026-02-01", 260 * K),
    (223, "2026-01-01", 999 * K),   # unknown genre
    (224, "2026-01-01", 120 * K),   # artist missing from artists
    (999, "2026-01-01", 77 * K),    # orphan track
]

# ---------------------------------------------------------------------------
# hidden_2 (random, seeded per problem)
# ---------------------------------------------------------------------------
H2_GENRES = ["Pop", "Indie", "Electronic", "Hip-Hop", "Folk", "Jazz"]
H2_LABELS = ["Brightline Records", "Little Harbor", "Northvale Music", "Polar Static Records",
             "Saltmarsh Sound"]
H2_CITIES = ["Lisbon", "Austin", "Melbourne", "Lagos", "Montreal", "Busan", "Bristol", "Lima",
             "Tallinn", "Cape Town", "Wellington", "Porto"]
NAME_A = ["Silver", "Velvet", "Neon", "Paper", "Hollow", "Amber", "Cobalt", "Lunar", "Wild",
          "Quiet", "Electric", "Distant", "Crimson", "Golden"]
NAME_B = ["Foxes", "Harbor", "Atlas", "Choir", "Signal", "Orchard", "Tides", "Engines", "Parade",
          "Lanterns", "Rivers", "Static"]
TITLE_A = ["Midnight", "Broken", "Summer", "Glass", "Northern", "Slow", "Burning", "Hidden",
           "Frozen", "Paper", "Wandering", "Little", "Endless", "Late"]
TITLE_B = ["Radio", "Hearts", "Avenue", "Satellite", "Garden", "Motel", "Weather", "Postcard",
           "Highway", "Ocean", "Window", "Echo", "Fever", "Letters"]
MONTHS_H2 = [f"{y}-{m:02d}-01" for y in (2025, 2026) for m in range(1, 13)][:18]


def random_catalog(seed: int) -> dict[str, list[tuple]]:
    rng = random.Random(seed)
    artists: list[tuple] = []
    used_names: set[str] = set()
    for aid in range(301, 315):
        while True:
            name = f"{rng.choice(NAME_A)} {rng.choice(NAME_B)}"
            if name not in used_names:
                used_names.add(name)
                break
        genre = H2_GENRES[(aid - 301) % len(H2_GENRES)]
        label = rng.choice(H2_LABELS) if rng.random() < 0.75 else N
        artists.append((aid, name, genre, rng.choice(H2_CITIES), label))
    # fixed traps: an Indie artist without label, an Indie artist with a label,
    # a label with a single track, an artist without any track
    artists.append((315, "Lonely Pylon", "Indie", "Hull", N))
    artists.append((316, "Harbor Static", "Indie", "Halifax", "Little Harbor"))
    artists.append((317, "Solo Comet", "Pop", "Reno", "Ember Lane"))
    artists.append((318, "Empty Room Trio", "Jazz", "Turin", "Saltmarsh Sound"))

    track_counts = {aid: rng.choice([2, 3, 3, 4, 5]) for aid in range(301, 315)}
    track_counts.update({315: 3, 316: 4, 317: 1, 318: 0})
    genre_of = {a[0]: a[2] for a in artists}

    tracks: list[tuple] = []
    used_titles: set[str] = set()
    tid = 4001
    for aid, cnt in track_counts.items():
        base_year = rng.randint(2008, 2019)
        for _ in range(cnt):
            while True:
                title = f"{rng.choice(TITLE_A)} {rng.choice(TITLE_B)}"
                if title not in used_titles:
                    used_titles.add(title)
                    break
            genre = genre_of[aid] if rng.random() < 0.85 else rng.choice(H2_GENRES)
            year = base_year + rng.choice([0, 0, 1, 2, 3, 4, 6])
            length = rng.choice([165, 180, 192, 192, 205, 214, 214, 230, 248, 275, 301])
            streams = rng.choice([15, 40, 40, 85, 120, 120, 260, 480, 480, 900, 1_600, 3_000]) * K
            r = rng.random()
            if r < 0.07:
                streams = N
            elif r < 0.12:
                year = N
            elif r < 0.16:
                length = N
            if rng.random() < 0.04:
                genre = N
            tracks.append((tid, aid, title, genre, year, length, streams))
            tid += 1
    # trap rows: unknown genre with huge streams, artist that does not exist
    tracks.append((tid, 399, "Phantom Remix", "Pop", 2021, 199, 7_500 * K)); tid += 1
    tracks.append((tid, 305, "Hidden Outro", N, 2022, 60, 9_900 * K)); tid += 1

    ratings: list[tuple] = []
    for t in tracks:
        if rng.random() < 0.12:
            continue
        score = rng.choice([3.4, 3.8, 3.8, 4.0, 4.1, 4.1, 4.3, 4.5, 4.5, 4.7, 4.9])
        votes = rng.choice([10, 49, 50, 51, 180, 640, 2_300, 9_800])
        if rng.random() < 0.08:
            score = N
        ratings.append((t[0], score, votes))
    ratings.append((9999, 4.8, 30_000))  # orphan

    monthly: list[tuple] = []
    for t in tracks:
        if rng.random() < 0.15:
            continue
        start = rng.randint(0, 8)
        for mi in range(start, len(MONTHS_H2)):
            if rng.random() < 0.45:
                continue
            s = rng.choice([1, 2, 2, 3, 5, 5, 8, 12, 20, 35]) * K
            if rng.random() < 0.05:
                s = N
            monthly.append((t[0], MONTHS_H2[mi], s))
    monthly.append((9998, "2025-06-01", 88 * K))  # orphan
    monthly.sort(key=lambda r: (r[1], r[0]))
    return {"artists": artists, "tracks": tracks, "ratings": ratings, "monthly_stats": monthly}


# ---------------------------------------------------------------------------
def write_csv(path: Path, columns: list[str], rows: list[tuple]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="", encoding="utf-8") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(columns)
        for row in rows:
            assert len(row) == len(columns), (path, row)
            w.writerow(["" if v is None else v for v in row])


def check_unique(rows: list[tuple], key_len: int, what: str) -> None:
    keys = [r[:key_len] for r in rows]
    assert len(keys) == len(set(keys)), f"duplicate key in {what}"


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", default="problems")
    args = ap.parse_args()
    topic_dir = Path(args.root) / TOPIC

    shared = {
        "visible": {"artists": ARTISTS_VISIBLE, "tracks": TRACKS_VISIBLE,
                    "ratings": RATINGS_VISIBLE, "monthly_stats": MONTHLY_VISIBLE},
        "hidden_1": {"artists": ARTISTS_HIDDEN_1, "tracks": TRACKS_HIDDEN_1,
                     "ratings": RATINGS_HIDDEN_1, "monthly_stats": MONTHLY_HIDDEN_1},
    }
    for slug, tables in PROBLEM_TABLES.items():
        pdir = topic_dir / slug
        if not pdir.is_dir():
            raise SystemExit(f"missing problem folder: {pdir}")
        num = int(slug.split("-")[1])
        datasets = dict(shared)
        datasets["hidden_2"] = random_catalog(seed=7000 + num)
        for test_id, data in datasets.items():
            check_unique(data["artists"], 1, f"{test_id}/artists")
            check_unique(data["tracks"], 1, f"{test_id}/tracks")
            check_unique(data["ratings"], 1, f"{test_id}/ratings")
            check_unique(data["monthly_stats"], 2, f"{test_id}/monthly_stats")
            for table in tables:
                write_csv(pdir / "data" / test_id / f"{table}.csv", COLUMNS[table], data[table])
    print(f"wrote datasets for {len(PROBLEM_TABLES)} problems under {topic_dir}")


if __name__ == "__main__":
    main()
