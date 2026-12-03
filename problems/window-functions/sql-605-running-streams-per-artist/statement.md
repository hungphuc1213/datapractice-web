# Running Stream Total per Artist

> Topic: **Master Window Functions** · Difficulty: **medium** · Dialect: **PostgreSQL**

## Context

You are a Data Analyst at Melodia, a fictional music-streaming service. The data contains Melodia's catalog: artists (with their record label), their tracks, listener ratings and monthly stream counts. Finance pays royalties from monthly stream reports and wants a running (cumulative) stream total for each artist, report row by report row.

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

**`monthly_stats`**

| Column | Type | Description |
|---|---|---|
| `track_id` | INTEGER | Track (FK → `tracks.track_id`), may point to a track that does not exist |
| `month` | DATE | First day of the month, e.g. `2026-01-01`; (`track_id`, `month`) is unique |
| `streams` | BIGINT | Streams of the track in that month, may be NULL (not reported) |

## Requirements

- Join `monthly_stats` to `tracks` on `track_id` to find the artist of each row; rows of tracks that do not exist in `tracks` are ignored.
- Only use rows whose `streams` is known (not NULL).
- Within each artist (`tracks.artist_id`), order the rows by `month` ascending, then by `track_id` ascending (several tracks of the same artist in the same month are added one at a time, in `track_id` order).
- `running_streams` = sum of `streams` of the current row and **all previous rows** of the same artist in that order.
- Be careful: with `ORDER BY` inside `OVER`, the default window frame is `RANGE BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW`, which adds all rows with the same ordering value at once. Use an explicit frame `ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW` together with the full ordering.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `artist_id` | Artist ID |
| 2 | `track_id` | Track ID |
| 3 | `month` | Month of the report row |
| 4 | `streams` | Streams of the row |
| 5 | `running_streams` | Cumulative streams of the artist up to and including this row |

**Sorting:** Not required (rows can be in any order).

## Example output on the sample data (23/23 rows)

| artist_id | track_id | month | streams | running_streams |
|---|---|---|---|---|
| 1 | 1 | 2026-01-01 | 98000 | 98000 |
| 1 | 2 | 2026-01-01 | 210000 | 308000 |
| 1 | 1 | 2026-02-01 | 91000 | 399000 |
| 1 | 2 | 2026-02-01 | 260000 | 659000 |
| 1 | 3 | 2026-02-01 | 75000 | 734000 |
| 1 | 1 | 2026-03-01 | 88000 | 822000 |
| 1 | 2 | 2026-03-01 | 240000 | 1062000 |
| 2 | 4 | 2026-01-01 | 31000 | 31000 |
| 2 | 5 | 2026-01-01 | 40000 | 71000 |
| 2 | 4 | 2026-02-01 | 29000 | 100000 |
| 2 | 5 | 2026-03-01 | 52000 | 152000 |
| 2 | 20 | 2026-03-01 | 29000 | 181000 |
| 3 | 6 | 2026-01-01 | 64000 | 64000 |
| 3 | 6 | 2026-02-01 | 70000 | 134000 |
| 4 | 8 | 2026-01-01 | 37000 | 37000 |
| 4 | 9 | 2026-01-01 | 12000 | 49000 |
| 4 | 8 | 2026-03-01 | 35000 | 84000 |
| 4 | 9 | 2026-04-01 | 15000 | 99000 |
| 6 | 15 | 2026-04-01 | 58000 | 58000 |
| 7 | 17 | 2026-01-01 | 5000 | 5000 |
| 8 | 18 | 2026-02-01 | 300000 | 300000 |
| 9 | 21 | 2026-02-01 | 9000 | 9000 |
| 9 | 21 | 2026-04-01 | 11000 | 20000 |

## Notes

- Only `SELECT` / `WITH` statements are allowed (one statement).
- Your query is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
