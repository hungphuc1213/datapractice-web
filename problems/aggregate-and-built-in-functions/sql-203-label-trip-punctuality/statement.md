# Label Trips as On-Time or Late

> Topic: **Aggregation & Built-in Functions** · Difficulty: **easy** · Dialect: **PostgreSQL**

## Context

You are a Data Analyst at ZipRide, a fictional ride-hailing company. The `trips` table holds every ride request, including requests that were cancelled or where the rider never showed up. The rider app shows a punctuality badge next to every trip in **Brightwater**, comparing the promised duration with the actual one.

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

- Only use trips with `city = 'Brightwater'` (all tiers, all statuses).
- `punctuality`:
  - `'Early'` when `duration_min < eta_min`
  - `'Late'` when `duration_min > eta_min`
  - `'On Time'` when `duration_min = eta_min`
  - `'Not Completed'` when `duration_min` is NULL
- `eta_gap_min`: the absolute difference `|duration_min - eta_min|` (0 when on time, NULL when not completed).

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `trip_id` | Trip ID |
| 2 | `service_tier` | Service tier |
| 3 | `status` | Trip status |
| 4 | `punctuality` | 'Early' / 'Late' / 'On Time' / 'Not Completed' |
| 5 | `eta_gap_min` | Absolute difference in minutes |

**Sorting:** Not required (rows can be in any order).

## Example output on the sample data (9/9 rows)

| trip_id | service_tier | status | punctuality | eta_gap_min |
|---|---|---|---|---|
| 11 | Car | completed | On Time | 0 |
| 12 | Car | completed | Late | 3 |
| 13 | Bike | completed | Early | 1 |
| 14 | Car | completed | Early | 3 |
| 15 | Car | cancelled | Not Completed | NULL |
| 16 | Car | completed | On Time | 0 |
| 17 | Car XL | no_show | Not Completed | NULL |
| 18 | Car XL | completed | Late | 6 |
| 19 | Bike | cancelled | Not Completed | NULL |

## Notes

- Any comparison with NULL is neither true nor false - an `ELSE` branch catches it.
- Only `SELECT` / `WITH` statements are allowed (one statement).
- Your query is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
