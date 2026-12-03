# Rides Above the Average Fare

> Topic: **Subqueries & CTEs** · Difficulty: **easy** · Dialect: **PostgreSQL**

## Context

You are a Data Analyst at **PedalGo**, a city bike-sharing company. Riders unlock bikes at docking stations with the PedalGo app; every ride is logged with its fare. The Pricing team wants to look at rides whose fare is higher than the norm.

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

- Find the completed rides whose `fare` is **greater than** (>) the average fare of **all completed rides**.
- A **completed** ride is one with `ride_status = 'completed'`. Cancelled / refunded rides are not part of the average.
- Keep rides whose `rider_id` is NULL.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `ride_id` | Ride ID |
| 2 | `rider_id` | Rider |
| 3 | `fare` | Fare |

**Sorting:** Not required (rows can be in any order).

## Example output on the sample data (2/2 rows)

| ride_id | rider_id | fare |
|---|---|---|
| 1004 | 3 | 4500 |
| 1011 | 2 | 2990 |

## Notes

- Only `SELECT` / `WITH` statements are allowed (one statement).
- Your query is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
