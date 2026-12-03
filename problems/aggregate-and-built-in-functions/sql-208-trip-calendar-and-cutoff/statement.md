# Trip Calendar and Bonus Cut-off

> Topic: **Master Aggregate & Built-in Functions** · Difficulty: **medium** · Dialect: **PostgreSQL**

## Context

You are a Data Analyst at ZipRide, a fictional ride-hailing company. The `trips` table holds every ride request, including requests that were cancelled or where the rider never showed up. The finance team builds a calendar of all **Lumora** requests. The driver bonus programme closes on **2026-03-15** (a fixed reference date - do not use `CURRENT_DATE`).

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

- Only trips with `city = 'Lumora'` (all tiers, all statuses).
- `request_date`: the calendar date of `requested_at`, as a **DATE**.
- `iso_weekday`: ISO day of the week of `requested_at` (Monday = 1 … Sunday = 7), as an integer.
- `day_type`: `'Weekend'` for Saturday or Sunday, otherwise `'Weekday'`.
- `request_hour`: hour of `requested_at` (0-23), as an integer.
- `month_start`: the first day of the month of `request_date`, as a **DATE**.
- `is_month_end`: `'Yes'` if `request_date` is the last day of its month (mind 28/30/31-day months), else `'No'`.
- `payout_date`: `request_date` plus **14 days**, as a **DATE**.
- `days_to_cutoff`: `DATE '2026-03-15' - request_date` in days (0 on the cut-off day, negative after it).
- `weeks_to_cutoff`: `days_to_cutoff / 7` rounded **down** to an integer (`FLOOR`), e.g. 10 days → 1, -5 days → -1.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `trip_id` | Trip ID |
| 2 | `request_date` | Date of the request (DATE) |
| 3 | `iso_weekday` | 1 = Monday … 7 = Sunday |
| 4 | `day_type` | 'Weekend' / 'Weekday' |
| 5 | `request_hour` | Hour 0-23 |
| 6 | `month_start` | First day of the month (DATE) |
| 7 | `is_month_end` | 'Yes' / 'No' |
| 8 | `payout_date` | request_date + 14 days (DATE) |
| 9 | `days_to_cutoff` | Days until 2026-03-15 |
| 10 | `weeks_to_cutoff` | FLOOR(days / 7) |

**Sorting:** `requested_at` ascending, then `trip_id` ascending.

## Example output on the sample data (10/10 rows)

| trip_id | request_date | iso_weekday | day_type | request_hour | month_start | is_month_end | payout_date | days_to_cutoff | weeks_to_cutoff |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 2026-01-03 | 6 | Weekend | 8 | 2026-01-01 | No | 2026-01-17 | 71 | 10 |
| 2 | 2026-01-04 | 7 | Weekend | 18 | 2026-01-01 | No | 2026-01-18 | 70 | 10 |
| 3 | 2026-01-31 | 6 | Weekend | 23 | 2026-01-01 | Yes | 2026-02-14 | 43 | 6 |
| 4 | 2026-02-02 | 1 | Weekday | 7 | 2026-02-01 | No | 2026-02-16 | 41 | 5 |
| 5 | 2026-02-14 | 6 | Weekend | 12 | 2026-02-01 | No | 2026-02-28 | 29 | 4 |
| 6 | 2026-02-28 | 6 | Weekend | 9 | 2026-02-01 | Yes | 2026-03-14 | 15 | 2 |
| 7 | 2026-03-02 | 1 | Weekday | 0 | 2026-03-01 | No | 2026-03-16 | 13 | 1 |
| 8 | 2026-03-15 | 7 | Weekend | 17 | 2026-03-01 | No | 2026-03-29 | 0 | 0 |
| 9 | 2026-03-20 | 5 | Weekday | 19 | 2026-03-01 | No | 2026-04-03 | -5 | -1 |
| 10 | 2026-03-31 | 2 | Weekday | 13 | 2026-03-01 | Yes | 2026-04-14 | -16 | -3 |

## Notes

- `EXTRACT(DOW ...)` uses Sunday = 0, `EXTRACT(ISODOW ...)` uses Sunday = 7.
- `requested_at::date` drops the time part; `DATE_TRUNC` and `date + INTERVAL` return a TIMESTAMP, cast with `::date`.
- `DATE - DATE` returns an INTEGER number of days; integer `/` truncates toward zero.
- Only `SELECT` / `WITH` statements are allowed (one statement).
- Your query is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
