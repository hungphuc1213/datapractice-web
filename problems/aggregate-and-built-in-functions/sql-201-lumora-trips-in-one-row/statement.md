# Lumora Trips in One Row

> Topic: **Master Aggregate & Built-in Functions** · Difficulty: **easy** · Dialect: **PostgreSQL**

## Context

You are a Data Analyst at ZipRide, a fictional ride-hailing company. The `trips` table holds every ride request, including requests that were cancelled or where the rider never showed up. The city manager of **Lumora** wants a one-line summary of all trip requests in her city for the monthly report.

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

- Only use trips with `city = 'Lumora'` (all tiers, all statuses).
- A trip is **completed** when `fare` is not NULL (`fare` is NULL exactly for cancelled and no-show trips). A trip is **rated** when `rating` is not NULL.
- Return exactly **one row** with:
  - `total_trips`: number of trip requests (any status).
  - `completed_trips`: number of completed trips.
  - `rated_trips`: number of trips with a rating.
  - `total_fare`: sum of `fare` of completed trips.
  - `avg_fare`: average `fare` over **completed trips only**, rounded to **2 decimals** (`ROUND(x::numeric, 2)`).
  - `avg_rating`: average `rating` over **rated trips only**, rounded to **2 decimals**.
  - `max_distance_km`: the longest `distance_km` of a single trip.
  - `first_request_at` / `last_request_at`: earliest and latest `requested_at` (all statuses included).

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `total_trips` | All requests in Lumora |
| 2 | `completed_trips` | Trips with a fare |
| 3 | `rated_trips` | Trips with a rating |
| 4 | `total_fare` | Sum of fares |
| 5 | `avg_fare` | Average fare of completed trips, 2 decimals |
| 6 | `avg_rating` | Average rating of rated trips, 2 decimals |
| 7 | `max_distance_km` | Longest distance |
| 8 | `first_request_at` | Earliest request |
| 9 | `last_request_at` | Latest request |

**Sorting:** Not required (rows can be in any order).

## Example output on the sample data (1/1 rows)

| total_trips | completed_trips | rated_trips | total_fare | avg_fare | avg_rating | max_distance_km | first_request_at | last_request_at |
|---|---|---|---|---|---|---|---|---|
| 10 | 7 | 6 | 93.60 | 13.37 | 4.33 | 15.00 | 2026-01-03 08:15:00 | 2026-03-31 13:00:00 |

## Notes

- `COUNT(*)` counts rows, `COUNT(column)` skips NULLs - choose deliberately.
- `AVG`, `SUM`, `MIN`, `MAX` ignore NULL values.
- Only `SELECT` / `WITH` statements are allowed (one statement).
- Your query is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
