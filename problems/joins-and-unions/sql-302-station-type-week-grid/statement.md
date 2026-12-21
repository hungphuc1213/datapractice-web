# Weekly Revenue by Station Type (Pivot)

> Topic: **Combining Tables: JOIN & UNION** · Difficulty: **hard** · Dialect: **PostgreSQL**

## Context

You are a Data Analyst at **PedalGo**, a city bike-sharing company. Riders unlock bikes at docking stations with the PedalGo app; every ride is logged with its fare. The Growth team tracks weekly ride revenue per station type on a heatmap. The heatmap needs a **complete grid**: one cell for every station type and every report week, with `0` where a station type had no completed ride, so that quiet weeks are visible instead of silently disappearing.

## Data

**`stations`**

| Column | Type | Description |
|---|---|---|
| `station_id` | INTEGER | Station ID (primary key) |
| `station_name` | TEXT | Station name |
| `station_type` | TEXT | Type of area the station serves |

**`report_weeks`**

| Column | Type | Description |
|---|---|---|
| `week_start` | DATE | Monday of a report week (DATE) |

**`rides`**

| Column | Type | Description |
|---|---|---|
| `ride_id` | INTEGER | Ride ID (primary key, unique) |
| `rider_id` | INTEGER | Rider (FK → `riders.rider_id`), may be NULL (ride paid with a one-off guest pass) |
| `station_id` | INTEGER | Start station (FK → `stations.station_id`), may be NULL or point to a station that does not exist |
| `ride_date` | DATE | Ride date |
| `fare` | INTEGER | Fare in US cents, always > 0 |
| `ride_status` | TEXT | `'completed'` / `'cancelled'` / `'refunded'` |

## Requirements

- The station types are the distinct values of `stations.station_type`. Build every combination of a station type and a week in `report_weeks` (if there are `t` distinct station types and `w` weeks, the result has exactly `t x w` rows), including station types whose stations never had a completed ride.
- Weeks run from **Monday to Sunday**: a ride belongs to the week with `week_start <= ride_date < week_start + 7 days`. For example, Sunday `2026-03-08` belongs to week `2026-03-02`, and Monday `2026-03-09` belongs to week `2026-03-09` only.
- Only **completed** rides count: `ride_status = 'completed'`. A ride belongs to the station type of its start station.
- `ride_count` = number of completed rides in the cell; `total_revenue` = sum of their `fare`. Cells without completed rides show `0` for both (not NULL). Rides that look identical but have different `ride_id` are separate rides.
- Rides whose week is not in `report_weeks`, and rides with a NULL or unknown `station_id`, are ignored.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `station_type` | Station type |
| 2 | `week_start` | Week (DATE, the Monday) |
| 3 | `ride_count` | Number of completed rides in that station type and week |
| 4 | `total_revenue` | Sum of `fare`, 0 if none |

**Sorting:** `station_type` ascending, then `week_start` ascending.

## Example output on the sample data (12/12 rows)

| station_type | week_start | ride_count | total_revenue |
|---|---|---|---|
| Business District | 2026-03-02 | 0 | 0 |
| Business District | 2026-03-09 | 0 | 0 |
| Business District | 2026-03-16 | 2 | 55 |
| Office Park | 2026-03-02 | 0 | 0 |
| Office Park | 2026-03-09 | 0 | 0 |
| Office Park | 2026-03-16 | 0 | 0 |
| Shopping Street | 2026-03-02 | 0 | 0 |
| Shopping Street | 2026-03-09 | 1 | 80 |
| Shopping Street | 2026-03-16 | 0 | 0 |
| Transit Hub | 2026-03-02 | 2 | 24 |
| Transit Hub | 2026-03-09 | 0 | 0 |
| Transit Hub | 2026-03-16 | 2 | 22 |

## Notes

- `CROSS JOIN` returns every pair of rows from two tables. Build the grid from the **distinct** station types, then `LEFT JOIN` the rides onto it to keep the empty cells.
- In PostgreSQL, `DATE_TRUNC('week', d)` returns the Monday of that week as a TIMESTAMP; cast it with `::date` if you want a DATE. Be careful with ranges: `BETWEEN` includes both ends.
- Only `SELECT` / `WITH` statements are allowed (one statement).
- Your query is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
