# Longest and Shortest Track of the Artist

> Topic: **Master Window Functions** · Difficulty: **medium** · Dialect: **PostgreSQL**

## Context

You are a Data Analyst at Melodia, a fictional music-streaming service. The data contains Melodia's catalog: artists (with their record label), their tracks, listener ratings and monthly stream counts. Artist pages show a small "from epic to snack-size" card: the longest and the shortest track of the artist, next to every track.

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

- Only consider tracks with a known `length_sec`.
- Within each artist (`artist_id`), order tracks by `length_sec` descending, ties broken by `track_id` ascending.
- `longest_title` = `track_title` of the **first** track of the artist in that order (use `FIRST_VALUE`).
- `shortest_title` = `track_title` of the **last** track of the artist in that order (use `LAST_VALUE`).
- Every considered track is returned, with the two titles of its artist repeated on each row.
- Watch out: `LAST_VALUE` with the default frame only looks up to the current row. Use `ROWS BETWEEN UNBOUNDED PRECEDING AND UNBOUNDED FOLLOWING`.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `track_id` | Track ID |
| 2 | `track_title` | Track title |
| 3 | `artist_id` | Artist ID |
| 4 | `length_sec` | Track length in seconds |
| 5 | `longest_title` | Title of the longest track of the artist |
| 6 | `shortest_title` | Title of the shortest track of the artist |

**Sorting:** Not required (rows can be in any order).

## Example output on the sample data (21/21 rows)

| track_id | track_title | artist_id | length_sec | longest_title | shortest_title |
|---|---|---|---|---|---|
| 3 | Night Bus Home | 1 | 231 | Night Bus Home | Paper Satellites |
| 1 | Golden Static | 1 | 204 | Night Bus Home | Paper Satellites |
| 2 | Paper Satellites | 1 | 188 | Night Bus Home | Paper Satellites |
| 4 | Cardboard Kingdom | 2 | 245 | Cardboard Kingdom | Lighthouse Static |
| 20 | Harbor Lights Again | 2 | 207 | Cardboard Kingdom | Lighthouse Static |
| 5 | Lighthouse Static | 2 | 199 | Cardboard Kingdom | Lighthouse Static |
| 6 | Glass Tide | 3 | 362 | Glass Tide | Orbit Sketch |
| 7 | Orbit Sketch | 3 | 298 | Glass Tide | Orbit Sketch |
| 10 | Lemon Sky Motel | 4 | 260 | Lemon Sky Motel | Slow Lanterns |
| 8 | Rain on Carver Street | 4 | 214 | Lemon Sky Motel | Slow Lanterns |
| 9 | Slow Lanterns | 4 | 214 | Lemon Sky Motel | Slow Lanterns |
| 12 | Midnight Ledger | 5 | 192 | Midnight Ledger | Concrete Psalm |
| 11 | Concrete Psalm | 5 | 176 | Midnight Ledger | Concrete Psalm |
| 14 | Fjord Pulse | 6 | 415 | Fjord Pulse | Aurora Loop |
| 15 | Aurora Loop | 6 | 330 | Fjord Pulse | Aurora Loop |
| 16 | Willow and Wire | 7 | 238 | Willow and Wire | Turf Smoke |
| 17 | Turf Smoke | 7 | 201 | Willow and Wire | Turf Smoke |
| 18 | Neon Persimmon | 8 | 183 | Neon Persimmon | Second Skin |
| 19 | Second Skin | 8 | 183 | Neon Persimmon | Second Skin |
| 21 | Quiet Engine | 9 | 230 | Quiet Engine | Quiet Engine |
| 22 | Low Tide Waltz | 10 | 312 | Low Tide Waltz | Low Tide Waltz |

## Notes

- Only `SELECT` / `WITH` statements are allowed (one statement).
- Your query is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
