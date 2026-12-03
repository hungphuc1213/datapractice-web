# ROW_NUMBER vs RANK vs DENSE_RANK

> Topic: **Master Window Functions** · Difficulty: **easy** · Dialect: **PostgreSQL**

## Context

You are a Data Analyst at Melodia, a fictional music-streaming service. The data contains Melodia's catalog: artists (with their record label), their tracks, listener ratings and monthly stream counts. The Playlist team is building a "Listeners' favourites" shelf and wants to compare the three ranking functions side by side on scores that are often tied.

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

**`ratings`**

| Column | Type | Description |
|---|---|---|
| `track_id` | INTEGER | Track (FK → `tracks.track_id`, unique), may point to a track that does not exist |
| `avg_score` | NUMERIC(3,1) | Average listener score from 1.0 to 5.0 (many tracks share the same score), may be NULL |
| `votes` | INTEGER | Number of listener votes behind the score |

## Requirements

- Join `ratings` to `tracks` on `track_id`; ratings of tracks that do not exist in `tracks` are ignored.
- Only rank tracks whose `avg_score` is not NULL **and** whose `votes` is at least 50 (`votes >= 50`). Tracks that fail this rule do not appear and do not take a position.
- All three numbers rank by `avg_score` from highest to lowest:
  - `row_num`: `ROW_NUMBER()`; tracks with the same score are ordered by `track_id` ascending (1, 2, 3, 4, …).
  - `score_rank`: `RANK()` — tied scores share a position and the next position is skipped (1, 1, 3, …).
  - `score_dense_rank`: `DENSE_RANK()` — tied scores share a position and no position is skipped (1, 1, 2, …).

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `track_id` | Track ID |
| 2 | `track_title` | Track title |
| 3 | `avg_score` | Average listener score |
| 4 | `row_num` | Position from `ROW_NUMBER()` |
| 5 | `score_rank` | Position from `RANK()` |
| 6 | `score_dense_rank` | Position from `DENSE_RANK()` |

**Sorting:** Not required (rows can be in any order).

## Example output on the sample data (13/13 rows)

| track_id | track_title | avg_score | row_num | score_rank | score_dense_rank |
|---|---|---|---|---|---|
| 2 | Paper Satellites | 4.6 | 1 | 1 | 1 |
| 5 | Lighthouse Static | 4.6 | 2 | 1 | 1 |
| 11 | Concrete Psalm | 4.6 | 3 | 1 | 1 |
| 6 | Glass Tide | 4.4 | 4 | 4 | 2 |
| 14 | Fjord Pulse | 4.4 | 5 | 4 | 2 |
| 1 | Golden Static | 4.2 | 6 | 6 | 3 |
| 3 | Night Bus Home | 4.2 | 7 | 6 | 3 |
| 8 | Rain on Carver Street | 4.2 | 8 | 6 | 3 |
| 16 | Willow and Wire | 4.1 | 9 | 9 | 4 |
| 18 | Neon Persimmon | 4.0 | 10 | 10 | 5 |
| 4 | Cardboard Kingdom | 3.9 | 11 | 11 | 6 |
| 15 | Aurora Loop | 3.9 | 12 | 11 | 6 |
| 12 | Midnight Ledger | 3.7 | 13 | 13 | 7 |

## Notes

- Only `SELECT` / `WITH` statements are allowed (one statement).
- Your query is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
