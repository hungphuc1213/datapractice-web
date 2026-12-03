# High-Earning Car Drivers (WHERE vs HAVING)

> Topic: **Master Aggregate & Built-in Functions** · Difficulty: **medium** · Dialect: **PostgreSQL**

## Context

You are a Data Analyst at ZipRide, a fictional ride-hailing company. The `trips` table holds every ride request, including requests that were cancelled or where the rider never showed up. The driver-success team wants to invite busy, high-earning **car** drivers to a premium programme.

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

- Only consider **completed** trips (`status = 'completed'`) of the car tiers (`service_tier` is `'Car'` or `'Car XL'`), in all cities. Filter these rows **before** grouping.
- Group by `driver_id`.
- `car_trips`: number of such trips; `total_fare`: sum of `fare`; `avg_fare`: average `fare`, rounded to **2 decimals** (`ROUND(x::numeric, 2)`).
- Keep only drivers with **at least 3** such trips **and** an average fare of **at least 12.00** (compare the **unrounded** average; `>= 12` includes exactly 12.00).

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `driver_id` | Driver |
| 2 | `car_trips` | Completed car trips |
| 3 | `total_fare` | Total fare |
| 4 | `avg_fare` | Average fare, 2 decimals |

**Sorting:** Not required (rows can be in any order).

## Example output on the sample data (2/2 rows)

| driver_id | car_trips | total_fare | avg_fare |
|---|---|---|---|
| 101 | 4 | 58.00 | 14.50 |
| 104 | 3 | 36.00 | 12.00 |

## Notes

- `WHERE` filters rows before grouping; `HAVING` filters groups after aggregation.
- An average of 11.996 is displayed as 12.00 after rounding but is still below 12.
- Only `SELECT` / `WITH` statements are allowed (one statement).
- Your query is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
