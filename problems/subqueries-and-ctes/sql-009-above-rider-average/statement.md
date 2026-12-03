# Rides Above the Rider's Own Average

> Topic: **Subqueries & CTEs** · Difficulty: **medium** · Dialect: **PostgreSQL**

## Context

You are a Data Analyst at **PedalGo**, a city bike-sharing company. Riders unlock bikes at docking stations with the PedalGo app; every ride is logged with its fare. The Pricing team wants to spot rides that are unusual compared with **that rider's own habits**.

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

## Requirements

- Find the completed rides whose `fare` is **greater than** (>) the average `fare` of the completed rides **of the same rider**.
- A **completed** ride is one with `ride_status = 'completed'`.
- Ignore rides whose `rider_id` is NULL.
- Column `rider_avg_fare` = that average, rounded with `ROUND(..., 2)`.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `ride_id` | Ride ID |
| 2 | `rider_id` | Rider |
| 3 | `fare` | Fare |
| 4 | `rider_avg_fare` | The rider's average completed fare, rounded to 2 decimals |

**Sorting:** Not required (rows can be in any order).

## Example output on the sample data (5/7 rows)

| ride_id | rider_id | fare | rider_avg_fare |
|---|---|---|---|
| 1002 | 1 | 320 | 200.00 |
| 1004 | 3 | 4500 | 1579.67 |
| 1008 | 4 | 250 | 146.00 |
| 1011 | 2 | 2990 | 890.00 |
| 1013 | 1 | 410 | 200.00 |

## Notes

- Only `SELECT` / `WITH` statements are allowed (one statement).
- Your query is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
