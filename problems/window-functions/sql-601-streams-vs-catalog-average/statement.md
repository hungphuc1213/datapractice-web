# Each Track Next to the Catalog Average

> Topic: **Master Window Functions** · Difficulty: **easy** · Dialect: **PostgreSQL**

## Context

You are a Data Analyst at Melodia, a fictional music-streaming service. The data contains Melodia's catalog: artists (with their record label), their tracks, listener ratings and monthly stream counts. The Editorial team wants to see every recent track next to catalog-wide streaming figures, without collapsing the rows into one summary line.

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

- Only consider tracks released in **2020 or later** (`release_year >= 2020`) whose `monthly_streams` is known (not NULL). Tracks with a NULL `release_year` are not considered.
- For **every** such track, show its own `monthly_streams` together with the average, the minimum and the maximum `monthly_streams` of **all tracks that pass this filter** (one value repeated on every row).
- Round `avg_streams` to 2 decimals (`ROUND(x::numeric, 2)`). `min_streams` and `max_streams` are not rounded.
- Hint: an aggregate with an empty window, e.g. `AVG(monthly_streams) OVER ()`, keeps every row.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `track_id` | Track ID |
| 2 | `track_title` | Track title |
| 3 | `monthly_streams` | Streams of the track |
| 4 | `avg_streams` | Average streams of the filtered tracks, 2 decimals |
| 5 | `min_streams` | Minimum streams of the filtered tracks |
| 6 | `max_streams` | Maximum streams of the filtered tracks |

**Sorting:** Not required (rows can be in any order).

## Example output on the sample data (12/12 rows)

| track_id | track_title | monthly_streams | avg_streams | min_streams | max_streams |
|---|---|---|---|---|---|
| 2 | Paper Satellites | 2400000 | 804583.33 | 40000 | 3100000 |
| 3 | Night Bus Home | 980000 | 804583.33 | 40000 | 3100000 |
| 5 | Lighthouse Static | 455000 | 804583.33 | 40000 | 3100000 |
| 6 | Glass Tide | 720000 | 804583.33 | 40000 | 3100000 |
| 9 | Slow Lanterns | 120000 | 804583.33 | 40000 | 3100000 |
| 13 | Blue Receipt | 640000 | 804583.33 | 40000 | 3100000 |
| 14 | Fjord Pulse | 260000 | 804583.33 | 40000 | 3100000 |
| 15 | Aurora Loop | 720000 | 804583.33 | 40000 | 3100000 |
| 17 | Turf Smoke | 40000 | 804583.33 | 40000 | 3100000 |
| 18 | Neon Persimmon | 3100000 | 804583.33 | 40000 | 3100000 |
| 20 | Harbor Lights Again | 150000 | 804583.33 | 40000 | 3100000 |
| 21 | Quiet Engine | 70000 | 804583.33 | 40000 | 3100000 |

## Notes

- Only `SELECT` / `WITH` statements are allowed (one statement).
- Your query is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
