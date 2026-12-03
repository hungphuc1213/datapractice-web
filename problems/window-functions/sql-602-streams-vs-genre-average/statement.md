# How Far From the Genre Average?

> Topic: **Master Window Functions** · Difficulty: **easy** · Dialect: **PostgreSQL**

## Context

You are a Data Analyst at Melodia, a fictional music-streaming service. The data contains Melodia's catalog: artists (with their record label), their tracks, listener ratings and monthly stream counts. Genre curators want to know, for every track, how its streams compare with the average streams of tracks of the same genre.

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

- Only consider tracks with a known `genre` and a known `monthly_streams` (both not NULL).
- `genre_avg_streams` = average `monthly_streams` of the considered tracks of the **same genre** (every track row is kept; use `AVG(...) OVER (PARTITION BY genre)`).
- `diff_from_avg` = `monthly_streams - genre_avg_streams` (positive when the track has more streams than its genre average).
- Round both `genre_avg_streams` and `diff_from_avg` to 2 decimals. Compute the difference from the exact average, then round.
- A genre with a single track has `diff_from_avg = 0`.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `track_id` | Track ID |
| 2 | `track_title` | Track title |
| 3 | `genre` | Genre of the track |
| 4 | `monthly_streams` | Streams of the track |
| 5 | `genre_avg_streams` | Average streams of the genre, 2 decimals |
| 6 | `diff_from_avg` | `monthly_streams` minus the genre average, 2 decimals |

**Sorting:** Not required (rows can be in any order).

## Example output on the sample data (19/19 rows)

| track_id | track_title | genre | monthly_streams | genre_avg_streams | diff_from_avg |
|---|---|---|---|---|---|
| 6 | Glass Tide | Electronic | 720000 | 566666.67 | 153333.33 |
| 15 | Aurora Loop | Electronic | 720000 | 566666.67 | 153333.33 |
| 14 | Fjord Pulse | Electronic | 260000 | 566666.67 | -306666.67 |
| 16 | Willow and Wire | Folk | 95000 | 95000.00 | 0.00 |
| 13 | Blue Receipt | Hip-Hop | 640000 | 1213333.33 | -573333.33 |
| 11 | Concrete Psalm | Hip-Hop | 1900000 | 1213333.33 | 686666.67 |
| 12 | Midnight Ledger | Hip-Hop | 1100000 | 1213333.33 | -113333.33 |
| 9 | Slow Lanterns | Indie | 120000 | 278285.71 | -158285.71 |
| 10 | Lemon Sky Motel | Indie | 88000 | 278285.71 | -190285.71 |
| 20 | Harbor Lights Again | Indie | 150000 | 278285.71 | -128285.71 |
| 5 | Lighthouse Static | Indie | 455000 | 278285.71 | 176714.29 |
| 21 | Quiet Engine | Indie | 70000 | 278285.71 | -208285.71 |
| 4 | Cardboard Kingdom | Indie | 610000 | 278285.71 | 331714.29 |
| 8 | Rain on Carver Street | Indie | 455000 | 278285.71 | 176714.29 |
| 22 | Low Tide Waltz | Jazz | 52000 | 52000.00 | 0.00 |
| 18 | Neon Persimmon | Pop | 3100000 | 1932500.00 | 1167500.00 |
| 3 | Night Bus Home | Pop | 980000 | 1932500.00 | -952500.00 |
| 2 | Paper Satellites | Pop | 2400000 | 1932500.00 | 467500.00 |
| 1 | Golden Static | Pop | 1250000 | 1932500.00 | -682500.00 |

## Notes

- Only `SELECT` / `WITH` statements are allowed (one statement).
- Your query is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
