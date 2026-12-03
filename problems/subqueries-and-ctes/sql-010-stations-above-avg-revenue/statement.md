# Stations Above the Average Revenue

> Topic: **Subqueries & CTEs** · Difficulty: **medium** · Dialect: **PostgreSQL**

## Context

You are a Data Analyst at **PedalGo**, a city bike-sharing company. Riders unlock bikes at docking stations with the PedalGo app; every ride is logged with its fare. The Network team wants to find standout stations to add more docks to.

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

- Step 1: compute the revenue (sum of completed `fare`) of every station **that exists in `stations`** and has at least one completed ride.
- Step 2: keep only the stations whose revenue is **greater than** (>) the average revenue of the stations from step 1.
- A **completed** ride is one with `ride_status = 'completed'`.
- Hint: use a CTE for step 1.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `station_id` | Station ID |
| 2 | `station_name` | Station name |
| 3 | `revenue` | Revenue |

**Sorting:** Not required (rows can be in any order).

## Example output on the sample data (1/1 rows)

| station_id | station_name | revenue |
|---|---|---|
| 104 | Elm Street | 7490 |

## Notes

- Only `SELECT` / `WITH` statements are allowed (one statement).
- Your query is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
