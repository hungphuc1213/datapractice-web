# Trips by City and Service Tier

> Topic: **Master Aggregate & Built-in Functions** · Difficulty: **easy** · Dialect: **PostgreSQL**

## Context

You are a Data Analyst at ZipRide, a fictional ride-hailing company. The `trips` table holds every ride request, including requests that were cancelled or where the rider never showed up. The pricing team wants to compare demand, completed trips, fares and tips for every service tier in every city.

## Data

**`trips`**

| Column | Type | Description |
|---|---|---|
| `trip_id` | INTEGER | Trip ID (primary key) |
| `city` | TEXT | City where the trip was requested (clean values, e.g. `'Lumora'`, `'Brightwater'`) |
| `service_tier` | TEXT | `'Bike'` / `'Car'` / `'Car XL'` |
| `driver_id` | INTEGER | Assigned driver ID; NULL when a trip was cancelled before a driver was assigned |
| `requested_at` | TIMESTAMP | Date and time the rider requested the trip |
| `status` | TEXT | `'completed'` / `'cancelled'` / `'no_show'` (rider never showed up) |
| `distance_km` | NUMERIC(8,2) | Distance driven in km; NULL for trips that were not completed, and for a few completed trips (GPS lost) |
| `eta_min` | INTEGER | Trip duration in minutes promised to the rider at booking, never NULL |
| `duration_min` | INTEGER | Actual trip duration in minutes; NULL exactly when the trip was not completed |
| `fare` | NUMERIC(8,2) | Fare paid in USD; NULL exactly when the trip was not completed |
| `tip` | NUMERIC(8,2) | Tip in USD (`0.00` when no tip); NULL exactly when the trip was not completed |
| `rating` | INTEGER | Rider rating 1-5; NULL when not completed or when the rider did not rate |
| `promo_code` | TEXT | Promo code used, NULL if none |

## Requirements

- Group the trips by `city` **and** `service_tier` (one row per combination that exists in the table, all statuses).
- A trip is **completed** when `status = 'completed'` (then `fare` and `tip` are not NULL).
- `trips_requested`: number of trips in the group (any status).
- `trips_completed`: number of completed trips in the group.
- `total_fare`: sum of `fare`; `total_tips`: sum of `tip`. If no trip of the group was completed, show **0** (not NULL) for both.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `city` | City |
| 2 | `service_tier` | Service tier |
| 3 | `trips_requested` | All requests of the group |
| 4 | `trips_completed` | Completed trips of the group |
| 5 | `total_fare` | Sum of fares, 0 if none |
| 6 | `total_tips` | Sum of tips, 0 if none |

**Sorting:** Not required (rows can be in any order).

## Example output on the sample data (9/9 rows)

| city | service_tier | trips_requested | trips_completed | total_fare | total_tips |
|---|---|---|---|---|---|
| Kessel Bay | Car XL | 1 | 0 | 0 | 0 |
| Brightwater | Bike | 2 | 1 | 3.80 | 0.00 |
| Lumora | Car XL | 2 | 1 | 24.00 | 0.00 |
| Kessel Bay | Bike | 3 | 2 | 7.30 | 0.00 |
| Brightwater | Car XL | 2 | 1 | 33.50 | 5.00 |
| Brightwater | Car | 5 | 4 | 67.60 | 4.50 |
| Kessel Bay | Car | 2 | 2 | 39.20 | 1.20 |
| Lumora | Car | 6 | 5 | 66.40 | 6.50 |
| Lumora | Bike | 2 | 1 | 3.20 | 0.00 |

## Notes

- `SUM` over only NULL values returns NULL, not 0.
- Filtering `status = 'completed'` in `WHERE` would also remove the requests you need to count.
- Only `SELECT` / `WITH` statements are allowed (one statement).
- Your query is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
