# Revenue by Station Type

> Topic: **Combining Tables: JOIN & UNION** · Difficulty: **easy** · Dialect: **PostgreSQL**

## Context

You are a Data Analyst at **PedalGo**, a city bike-sharing company. Riders unlock bikes at docking stations with the PedalGo app; every ride is logged with its fare. The Network team wants to know how much revenue each **type of station** brings in.

## Data

**`rides`**

| Column | Type | Description |
|---|---|---|
| `ride_id` | INTEGER | Ride ID (primary key, unique) |
| `rider_id` | INTEGER | Rider (FK → `riders.rider_id`), may be NULL (ride paid with a one-off guest pass) |
| `station_id` | INTEGER | Start station (FK → `stations.station_id`), may point to a station that does not exist |
| `ride_date` | DATE | Ride date |
| `fare` | INTEGER | Fare in US cents, always > 0 |
| `ride_status` | TEXT | `'completed'` / `'cancelled'` / `'refunded'` |

**`stations`**

| Column | Type | Description |
|---|---|---|
| `station_id` | INTEGER | Station ID (primary key) |
| `station_name` | TEXT | Station name |
| `station_type` | TEXT | Type of area the station serves |

## Requirements

- Compute the total revenue and the number of completed rides for each `station_type`.
- A **completed** ride is one with `ride_status = 'completed'`.
- Only count rides whose `station_id` exists in `stations` (rides from an unknown station are ignored).
- Station types without any completed ride must **not** appear.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `station_type` | Station type |
| 2 | `total_revenue` | Sum of `fare` |
| 3 | `ride_count` | Number of completed rides |

**Sorting:** Not required (rows can be in any order).

## Example output on the sample data (4/4 rows)

| station_type | total_revenue | ride_count |
|---|---|---|
| Food Court | 817 | 10 |
| Market Street | 1620 | 5 |
| Residential | 7490 | 2 |
| Stadium | 540 | 3 |

## Notes

- Only `SELECT` / `WITH` statements are allowed (one statement).
- Your query is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
