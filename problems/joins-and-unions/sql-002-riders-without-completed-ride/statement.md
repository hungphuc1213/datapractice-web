# Riders Without a Completed Ride

> Topic: **Combining Tables: JOIN & UNION** · Difficulty: **easy** · Dialect: **PostgreSQL**

## Context

You are a Data Analyst at **PedalGo**, a city bike-sharing company. Riders unlock bikes at docking stations with the PedalGo app; every ride is logged with its fare. The CRM team wants to send a free-ride voucher to people who joined PedalGo but never finished a ride.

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

- List the riders who have **no completed ride at all**.
- A **completed** ride is one with `ride_status = 'completed'`.
- Riders who only have `cancelled` / `refunded` rides have still never completed a ride → they must appear.
- Note: `rides.rider_id` can be NULL.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `rider_id` | Rider ID |
| 2 | `rider_name` | Rider name |

**Sorting:** Not required (rows can be in any order).

## Example output on the sample data (2/2 rows)

| rider_id | rider_name |
|---|---|
| 8 | Laura Bell |
| 10 | Nina Patel |

## Notes

- Only `SELECT` / `WITH` statements are allowed (one statement).
- Your query is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
