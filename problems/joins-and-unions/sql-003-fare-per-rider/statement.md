# Total Fare for Every Rider

> Topic: **Combining Tables: JOIN & UNION** · Difficulty: **medium** · Dialect: **PostgreSQL**

## Context

You are a Data Analyst at **PedalGo**, a city bike-sharing company. Riders unlock bikes at docking stations with the PedalGo app; every ride is logged with its fare. Finance needs a fare summary for **every** rider, including people who have not paid a single cent yet.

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

- For each rider in `riders`, compute the total fare and the number of completed rides.
- A **completed** ride is one with `ride_status = 'completed'`.
- Riders without completed rides: `total_fare = 0` and `completed_ride_count = 0` (not NULL).
- Include rides whose `station_id` does not exist in `stations` (this problem does not need the stations table).

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `rider_id` | Rider ID |
| 2 | `rider_name` | Rider name |
| 3 | `home_district` | Home district |
| 4 | `total_fare` | Sum of completed `fare`, 0 if none |
| 5 | `completed_ride_count` | Number of completed rides, 0 if none |

**Sorting:** Not required (rows can be in any order).

## Example output on the sample data (5/10 rows)

| rider_id | rider_name | home_district | total_fare | completed_ride_count |
|---|---|---|---|---|
| 1 | Alice Carter | Old Quarter | 1000 | 5 |
| 2 | Ben Thompson | Riverbend | 3560 | 4 |
| 3 | Chloe Lee | Old Quarter | 4739 | 3 |
| 4 | Daniel Price | Hillcrest | 292 | 2 |
| 5 | Grace Hall | Riverbend | 210 | 1 |

## Notes

- Only `SELECT` / `WITH` statements are allowed (one statement).
- Your query is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
