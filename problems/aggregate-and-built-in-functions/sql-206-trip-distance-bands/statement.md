# Group Trips into Distance Bands

> Topic: **Aggregation & Built-in Functions** · Difficulty: **medium** · Dialect: **PostgreSQL**

## Context

You are a Data Analyst at ZipRide, a fictional ride-hailing company. The `trips` table holds every ride request, including requests that were cancelled or where the rider never showed up. The pricing team wants to see how many completed trips fall into each distance band and what riders pay on average in each band.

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

- Only **completed** trips (`status = 'completed'`).
- Put every completed trip into a `distance_band` (boundaries are exact, in km):
  - `'Short'`: `distance_km < 3`
  - `'Medium'`: `3 <= distance_km <= 8`
  - `'Long'`: `8 < distance_km <= 15`
  - `'Very Long'`: `distance_km > 15`
  - `'Unknown'`: `distance_km` is NULL (GPS lost)
- For each band that has at least one completed trip:
  - `trip_count`: number of completed trips in the band.
  - `avg_fare`: average `fare`, rounded to **2 decimals**.
  - `avg_duration_min`: average `duration_min`, rounded to **1 decimal**.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `distance_band` | Short / Medium / Long / Very Long / Unknown |
| 2 | `trip_count` | Completed trips in the band |
| 3 | `avg_fare` | Average fare, 2 decimals |
| 4 | `avg_duration_min` | Average duration, 1 decimal |

**Sorting:** Not required (rows can be in any order).

## Example output on the sample data (5/5 rows)

| distance_band | trip_count | avg_fare | avg_duration_min |
|---|---|---|---|
| Long | 5 | 21.10 | 29.0 |
| Medium | 7 | 13.56 | 15.7 |
| Short | 3 | 3.20 | 7.3 |
| Unknown | 1 | 12.60 | 16.0 |
| Very Long | 1 | 22.40 | 30.0 |

## Notes

- Group by the CASE expression (or its position / alias).
- The order of `WHEN` branches matters: the first true branch wins.
- Only `SELECT` / `WITH` statements are allowed (one statement).
- Your query is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
