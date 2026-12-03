# Record Label Streams Ladder

> Topic: **Master Window Functions** · Difficulty: **hard** · Dialect: **PostgreSQL**

## Context

You are a Data Analyst at Melodia, a fictional music-streaming service. The data contains Melodia's catalog: artists (with their record label), their tracks, listener ratings and monthly stream counts. Label managers want a ladder of their tracks: each track next to the one just below it in streams, and its share of the label's total streams.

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

## Requirements

- Join `tracks` to `artists` on `artist_id` to get the `label` of each track; tracks whose artist does not exist in `artists` are ignored.
- Only consider tracks whose artist has a known `label` (independent artists with a NULL label are excluded) and whose `monthly_streams` is known.
- Only keep labels that have **at least 2** such tracks (count the tracks after the filters above). Labels with a single track do not appear at all.
- Within each label, order tracks by `monthly_streams` descending, ties broken by `track_id` ascending.
- `next_title`, `next_streams` = title and `monthly_streams` of the **next** track in that order (use `LEAD`); NULL for the last track of the label.
- `streams_drop` = `monthly_streams - next_streams` (0 when the next track has the same streams, NULL for the last track).
- `pct_of_label` = `100 * monthly_streams / (total monthly_streams of the considered tracks of the same label)`, rounded to 2 decimals. Use `SUM(...) OVER (PARTITION BY label)`.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `track_id` | Track ID |
| 2 | `track_title` | Track title |
| 3 | `label` | Record label of the artist |
| 4 | `monthly_streams` | Streams of the track |
| 5 | `next_title` | Title of the next track down, or NULL |
| 6 | `next_streams` | Streams of the next track down, or NULL |
| 7 | `streams_drop` | `monthly_streams - next_streams`, or NULL |
| 8 | `pct_of_label` | Share of the label's total streams in %, 2 decimals |

**Sorting:** Not required (rows can be in any order).

## Example output on the sample data (15/15 rows)

| track_id | track_title | label | monthly_streams | next_title | next_streams | streams_drop | pct_of_label |
|---|---|---|---|---|---|---|---|
| 2 | Paper Satellites | Brightline Records | 2400000 | Golden Static | 1250000 | 1150000 | 45.34 |
| 1 | Golden Static | Brightline Records | 1250000 | Night Bus Home | 980000 | 270000 | 23.62 |
| 3 | Night Bus Home | Brightline Records | 980000 | Rain on Carver Street | 455000 | 525000 | 18.52 |
| 8 | Rain on Carver Street | Brightline Records | 455000 | Slow Lanterns | 120000 | 335000 | 8.60 |
| 9 | Slow Lanterns | Brightline Records | 120000 | Lemon Sky Motel | 88000 | 32000 | 2.27 |
| 10 | Lemon Sky Motel | Brightline Records | 88000 | NULL | NULL | NULL | 1.66 |
| 15 | Aurora Loop | Little Harbor | 720000 | Cardboard Kingdom | 610000 | 110000 | 32.80 |
| 4 | Cardboard Kingdom | Little Harbor | 610000 | Lighthouse Static | 455000 | 155000 | 27.79 |
| 5 | Lighthouse Static | Little Harbor | 455000 | Fjord Pulse | 260000 | 195000 | 20.73 |
| 14 | Fjord Pulse | Little Harbor | 260000 | Harbor Lights Again | 150000 | 110000 | 11.85 |
| 20 | Harbor Lights Again | Little Harbor | 150000 | NULL | NULL | NULL | 6.83 |
| 18 | Neon Persimmon | Northvale Music | 3100000 | Concrete Psalm | 1900000 | 1200000 | 45.99 |
| 11 | Concrete Psalm | Northvale Music | 1900000 | Midnight Ledger | 1100000 | 800000 | 28.19 |
| 12 | Midnight Ledger | Northvale Music | 1100000 | Blue Receipt | 640000 | 460000 | 16.32 |
| 13 | Blue Receipt | Northvale Music | 640000 | NULL | NULL | NULL | 9.50 |

## Notes

- Only `SELECT` / `WITH` statements are allowed (one statement).
- Your query is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
