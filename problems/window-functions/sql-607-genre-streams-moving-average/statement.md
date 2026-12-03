# 3-Month Moving Average of Genre Streams

> Topic: **Master Window Functions** · Difficulty: **medium** · Dialect: **PostgreSQL**

## Context

You are a Data Analyst at Melodia, a fictional music-streaming service. The data contains Melodia's catalog: artists (with their record label), their tracks, listener ratings and monthly stream counts. The Insights team wants to smooth the monthly stream curve of each genre with a 3-period moving average.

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

- Join `monthly_stats` to `tracks` on `track_id` (rows of tracks that do not exist are ignored) and use the **track's** `genre`.
- Only use rows with a known `genre` and a known `streams`.
- Step 1: `total_streams` = sum of `streams` per `genre` and `month`. Months without any qualifying row for a genre do not appear for that genre.
- Step 2: `moving_avg_3` = average of `total_streams` over the current row and the **2 previous rows of the same genre** in the step-1 result, ordered by `month` (frame `ROWS BETWEEN 2 PRECEDING AND CURRENT ROW`). "Previous rows" means previous rows of the result, not calendar months: if March is missing for a genre, the window of April is January, February and April.
- The first two rows of a genre average only the rows available (1 and 2 rows respectively).
- Round `moving_avg_3` to 2 decimals.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `genre` | Genre of the tracks |
| 2 | `month` | Month |
| 3 | `total_streams` | Total streams of the genre in the month |
| 4 | `moving_avg_3` | Moving average over up to 3 rows of the genre, 2 decimals |

**Sorting:** Not required (rows can be in any order).

## Example output on the sample data (10/10 rows)

| genre | month | total_streams | moving_avg_3 |
|---|---|---|---|
| Electronic | 2026-01-01 | 64000 | 64000.00 |
| Electronic | 2026-02-01 | 70000 | 67000.00 |
| Electronic | 2026-04-01 | 58000 | 64000.00 |
| Indie | 2026-01-01 | 120000 | 120000.00 |
| Indie | 2026-02-01 | 38000 | 79000.00 |
| Indie | 2026-03-01 | 116000 | 91333.33 |
| Indie | 2026-04-01 | 26000 | 60000.00 |
| Pop | 2026-01-01 | 308000 | 308000.00 |
| Pop | 2026-02-01 | 726000 | 517000.00 |
| Pop | 2026-03-01 | 328000 | 454000.00 |

## Notes

- Only `SELECT` / `WITH` statements are allowed (one statement).
- Your query is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
