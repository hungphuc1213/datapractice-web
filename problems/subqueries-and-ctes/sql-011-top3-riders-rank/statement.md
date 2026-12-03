# Top 3 Riders by Fare (With Ties)

> Topic: **Subqueries & CTEs** · Difficulty: **medium** · Dialect: **PostgreSQL**

## Context

You are a Data Analyst at **PedalGo**, a city bike-sharing company. Riders unlock bikes at docking stations with the PedalGo app; every ride is logged with its fare. The Loyalty team wants to give a free yearly pass to the top 3 riders who paid the most. If there is a tie, everyone tied gets a pass.

## Data

**`riders`**

| Column | Type | Description |
|---|---|---|
| `rider_id` | INTEGER | Rider ID (primary key) |
| `rider_name` | TEXT | Rider name |
| `home_district` | TEXT | Home district |
| `joined_on` | DATE | Date the rider joined PedalGo |
| `invited_by` | INTEGER | `rider_id` of the rider who invited this rider (FK → `riders.rider_id`), may be NULL or point to a rider that does not exist |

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

- Compute the total fare of the completed rides of each rider (ignore NULL `rider_id`).
- Rank riders with **`RANK()`** by total fare, highest first (equal totals → same rank and the next rank is skipped, e.g. 1, 2, 2, 4).
- Keep every rider with `fare_rank <= 3` (there can be more than 3 rows when there are ties).
- A **completed** ride is one with `ride_status = 'completed'`.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `rider_id` | Rider ID |
| 2 | `rider_name` | Rider name |
| 3 | `total_fare` | Total completed fare |
| 4 | `fare_rank` | Rank from `RANK()` |

**Sorting:** Not required (rows can be in any order).

## Example output on the sample data (3/3 rows)

| rider_id | rider_name | total_fare | fare_rank |
|---|---|---|---|
| 1 | Alice Carter | 1000 | 3 |
| 2 | Ben Thompson | 3560 | 2 |
| 3 | Chloe Lee | 4739 | 1 |

## Notes

- Only `SELECT` / `WITH` statements are allowed (one statement).
- Your query is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
