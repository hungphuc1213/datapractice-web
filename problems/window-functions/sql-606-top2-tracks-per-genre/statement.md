# Top 2 Most-Streamed Tracks per Genre

> Topic: **Master Window Functions** · Difficulty: **medium** · Dialect: **PostgreSQL**

## Context

You are a Data Analyst at Melodia, a fictional music-streaming service. The data contains Melodia's catalog: artists (with their record label), their tracks, listener ratings and monthly stream counts. Each genre page on the home screen shows exactly two featured tracks: the two most-streamed tracks of the genre.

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

- Only consider tracks with a known `genre`. Tracks whose `monthly_streams` is NULL are **not** eligible (careful: with `ORDER BY ... DESC`, PostgreSQL sorts NULLs **first**).
- Within each genre, order tracks by `monthly_streams` descending; when two tracks have the same streams, the one with the smaller `track_id` comes first.
- Number the tracks in that order with `ROW_NUMBER()` and keep positions 1 and 2 only. A genre with only one eligible track returns one row. Exactly **at most 2 rows per genre**, even when there are ties.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `genre` | Genre |
| 2 | `position` | 1 or 2 (from `ROW_NUMBER()`) |
| 3 | `track_id` | Track ID |
| 4 | `track_title` | Track title |
| 5 | `monthly_streams` | Streams of the track |

**Sorting:** `genre` ASC, then `position` ASC. **Row order is checked.**

## Example output on the sample data (10/10 rows)

| genre | position | track_id | track_title | monthly_streams |
|---|---|---|---|---|
| Electronic | 1 | 6 | Glass Tide | 720000 |
| Electronic | 2 | 15 | Aurora Loop | 720000 |
| Folk | 1 | 16 | Willow and Wire | 95000 |
| Hip-Hop | 1 | 11 | Concrete Psalm | 1900000 |
| Hip-Hop | 2 | 12 | Midnight Ledger | 1100000 |
| Indie | 1 | 4 | Cardboard Kingdom | 610000 |
| Indie | 2 | 5 | Lighthouse Static | 455000 |
| Jazz | 1 | 22 | Low Tide Waltz | 52000 |
| Pop | 1 | 18 | Neon Persimmon | 3100000 |
| Pop | 2 | 2 | Paper Satellites | 2400000 |

## Notes

- Only `SELECT` / `WITH` statements are allowed (one statement).
- Your query is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
