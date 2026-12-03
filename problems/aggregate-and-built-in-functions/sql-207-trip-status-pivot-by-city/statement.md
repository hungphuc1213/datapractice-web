# Completed, Cancelled and No-Show Trips per City

> Topic: **Master Aggregate & Built-in Functions** · Difficulty: **medium** · Dialect: **PostgreSQL**

## Context

You are a Data Analyst at ZipRide, a fictional ride-hailing company. The `trips` table holds every ride request, including requests that were cancelled or where the rider never showed up. Operations wants one row per city with the request outcomes side by side, plus how often riders tip.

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

- One row per `city` present in the table (all tiers; cities where nothing has been completed yet must still appear).
- `total_requests`: all trips of the city.
- `completed_trips` / `cancelled_trips` / `no_show_trips`: trips with `status` `'completed'` / `'cancelled'` / `'no_show'`. Show 0 when there are none.
- A trip is **tipped** when `tip > 0` (a tip of `0.00` is not a tip).
- `tipped_pct`: `100 * tipped trips / completed_trips`, computed with decimals and rounded to **1 decimal** (`ROUND(x::numeric, 1)`). When `completed_trips = 0` return **NULL** (never divide by zero).

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `city` | City |
| 2 | `total_requests` | All requests |
| 3 | `completed_trips` | Completed |
| 4 | `cancelled_trips` | Cancelled |
| 5 | `no_show_trips` | No-shows |
| 6 | `tipped_pct` | % of completed trips with a tip, 1 decimal, NULL when nothing completed |

**Sorting:** `city` ascending.

## Example output on the sample data (3/3 rows)

| city | total_requests | completed_trips | cancelled_trips | no_show_trips | tipped_pct |
|---|---|---|---|---|---|
| Brightwater | 9 | 6 | 2 | 1 | 66.7 |
| Kessel Bay | 6 | 4 | 1 | 1 | 25.0 |
| Lumora | 10 | 7 | 2 | 1 | 57.1 |

## Notes

- `COUNT(*) FILTER (WHERE ...)` and `SUM(CASE WHEN ... THEN 1 ELSE 0 END)` are both fine.
- `7 / 2` is `3` for integers in PostgreSQL; multiply by `100.0` to keep decimals.
- `NULLIF(x, 0)` returns NULL when `x = 0`, which makes the division return NULL.
- Only `SELECT` / `WITH` statements are allowed (one statement).
- Your query is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
