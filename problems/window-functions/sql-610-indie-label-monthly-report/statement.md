# Signed Indie Artists Monthly Report

> Topic: **Master Window Functions** · Difficulty: **hard** · Dialect: **PostgreSQL**

## Context

You are a Data Analyst at Melodia, a fictional music-streaming service. The data contains Melodia's catalog: artists (with their record label), their tracks, listener ratings and monthly stream counts. The Indie desk prepares a monthly royalty report for Indie artists that are signed to a record label.

## Data

**`artists`**

| Column | Type | Description |
|---|---|---|
| `artist_id` | INTEGER | Artist ID (primary key, unique) |
| `artist_name` | TEXT | Stage name of the artist |
| `genre` | TEXT | Main genre of the artist, e.g. `'Indie'` |
| `home_city` | TEXT | Home city of the artist |
| `label` | TEXT | Record label, NULL for independent (unsigned) artists |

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

- **Selected artists**: artists in `artists` whose own `genre` is `'Indie'` (the artist's genre, not the track's genre) **and** whose `label` is not NULL.
- Join `monthly_stats` → `tracks` (on `track_id`) → `artists` (on `artist_id`). Rows of tracks or artists that do not exist are excluded.
- Only use rows whose `streams` is known (not NULL).
- Within each artist, the **timeline order** is `month` ascending, then `track_id` ascending.
- `cumulative_streams` = sum of `streams` of the current row and all earlier rows of the same artist in timeline order (rows of the same month are added one at a time; use an explicit `ROWS` frame).
- `prev_streams` = `streams` of the previous row of the same artist in timeline order; NULL for the first row.
- `streams_rank` = position of the row inside its artist by `streams` descending, computed with `RANK()` (equal streams → same rank, next rank skipped).

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `artist_id` | Artist ID |
| 2 | `artist_name` | Stage name of the artist |
| 3 | `month` | Month |
| 4 | `track_id` | Track ID |
| 5 | `track_title` | Track title |
| 6 | `streams` | Streams of the row |
| 7 | `cumulative_streams` | Cumulative streams of the artist in timeline order |
| 8 | `prev_streams` | Streams of the previous row of the artist, or NULL |
| 9 | `streams_rank` | `RANK()` by streams within the artist |

**Sorting:** `artist_id` ASC, `month` ASC, `track_id` ASC. **Row order is checked.**

## Example output on the sample data (9/9 rows)

| artist_id | artist_name | month | track_id | track_title | streams | cumulative_streams | prev_streams | streams_rank |
|---|---|---|---|---|---|---|---|---|
| 2 | The Paper Owls | 2026-01-01 | 4 | Cardboard Kingdom | 31000 | 31000 | NULL | 3 |
| 2 | The Paper Owls | 2026-01-01 | 5 | Lighthouse Static | 40000 | 71000 | 31000 | 2 |
| 2 | The Paper Owls | 2026-02-01 | 4 | Cardboard Kingdom | 29000 | 100000 | 40000 | 4 |
| 2 | The Paper Owls | 2026-03-01 | 5 | Lighthouse Static | 52000 | 152000 | 29000 | 1 |
| 2 | The Paper Owls | 2026-03-01 | 20 | Harbor Lights Again | 29000 | 181000 | 52000 | 4 |
| 4 | Dusk Avenue | 2026-01-01 | 8 | Rain on Carver Street | 37000 | 37000 | NULL | 1 |
| 4 | Dusk Avenue | 2026-01-01 | 9 | Slow Lanterns | 12000 | 49000 | 37000 | 4 |
| 4 | Dusk Avenue | 2026-03-01 | 8 | Rain on Carver Street | 35000 | 84000 | 12000 | 2 |
| 4 | Dusk Avenue | 2026-04-01 | 9 | Slow Lanterns | 15000 | 99000 | 35000 | 3 |

## Notes

- Only `SELECT` / `WITH` statements are allowed (one statement).
- Your query is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
