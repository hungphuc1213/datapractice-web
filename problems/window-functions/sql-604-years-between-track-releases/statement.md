# Years Since the Artist's Previous Release

> Topic: **Master Window Functions** · Difficulty: **easy** · Dialect: **PostgreSQL**

## Context

You are a Data Analyst at Melodia, a fictional music-streaming service. The data contains Melodia's catalog: artists (with their record label), their tracks, listener ratings and monthly stream counts. The Artist Relations team wants to see how regularly each artist releases new tracks.

## Data

**`tracks`**

| Column | Type | Description |
|---|---|---|
| `track_id` | INTEGER | Track ID (primary key, unique) |
| `artist_id` | INTEGER | Artist (FK → `artists.artist_id`), may point to an artist that does not exist |
| `track_title` | TEXT | Track title |
| `genre` | TEXT | Genre of the track, may be NULL (not tagged yet) |
| `release_year` | INTEGER | Release year, may be NULL (unknown) |
| `length_sec` | INTEGER | Track length in seconds, may be NULL (unknown) |
| `monthly_streams` | BIGINT | Streams during the last 30 days, may be NULL (not computed yet) |

## Requirements

- Only consider tracks with a known `release_year`.
- Within each artist (`artist_id`), order the tracks by `release_year` ascending; tracks released in the same year are ordered by `track_id` ascending.
- `prev_release_year` = `release_year` of the **previous** track of the same artist in that order (use `LAG`). The first track of an artist has no previous track → NULL.
- `years_since_prev` = `release_year - prev_release_year`. It is NULL for the first track of an artist (do **not** replace it with 0) and 0 when two tracks of the artist came out in the same year.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `track_id` | Track ID |
| 2 | `track_title` | Track title |
| 3 | `artist_id` | Artist ID |
| 4 | `release_year` | Release year |
| 5 | `prev_release_year` | Release year of the previous track of the same artist, or NULL |
| 6 | `years_since_prev` | Gap in years, or NULL |

**Sorting:** Not required (rows can be in any order).

## Example output on the sample data (21/21 rows)

| track_id | track_title | artist_id | release_year | prev_release_year | years_since_prev |
|---|---|---|---|---|---|
| 1 | Golden Static | 1 | 2019 | NULL | NULL |
| 2 | Paper Satellites | 1 | 2021 | 2019 | 2 |
| 3 | Night Bus Home | 1 | 2021 | 2021 | 0 |
| 4 | Cardboard Kingdom | 2 | 2018 | NULL | NULL |
| 5 | Lighthouse Static | 2 | 2022 | 2018 | 4 |
| 20 | Harbor Lights Again | 2 | 2022 | 2022 | 0 |
| 6 | Glass Tide | 3 | 2020 | NULL | NULL |
| 7 | Orbit Sketch | 3 | 2023 | 2020 | 3 |
| 8 | Rain on Carver Street | 4 | 2016 | NULL | NULL |
| 9 | Slow Lanterns | 4 | 2020 | 2016 | 4 |
| 11 | Concrete Psalm | 5 | 2019 | NULL | NULL |
| 12 | Midnight Ledger | 5 | 2019 | 2019 | 0 |
| 13 | Blue Receipt | 5 | 2024 | 2019 | 5 |
| 14 | Fjord Pulse | 6 | 2021 | NULL | NULL |
| 15 | Aurora Loop | 6 | 2021 | 2021 | 0 |
| 16 | Willow and Wire | 7 | 2017 | NULL | NULL |
| 17 | Turf Smoke | 7 | 2022 | 2017 | 5 |
| 18 | Neon Persimmon | 8 | 2020 | NULL | NULL |
| 19 | Second Skin | 8 | 2023 | 2020 | 3 |
| 21 | Quiet Engine | 9 | 2021 | NULL | NULL |
| 22 | Low Tide Waltz | 10 | 2018 | NULL | NULL |

## Notes

- Only `SELECT` / `WITH` statements are allowed (one statement).
- Your query is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
