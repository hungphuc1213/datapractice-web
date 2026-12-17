# Monthly Cohort Retention of Riders

> Topic: **Cohort & RFM Analysis** · Difficulty: **hard** · Dialect: **PostgreSQL**

## Context

You are a Data Analyst at **PedalGo**, a city bike-sharing company. Riders unlock bikes at docking stations with the PedalGo app; every ride is logged with its fare. The Product team wants to measure retention by **acquisition cohort**: riders are grouped by the month of their first completed ride.

## Data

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

- A **completed** ride is one with `ride_status = 'completed'`. Ignore rides whose `rider_id` is NULL.
- `cohort_month`: month of the rider's **first** completed ride, formatted as `'YYYY-MM'`. (Cancelled / refunded rides do not count, even when they happened earlier.)
- `month_number`: number of calendar months between the cohort month and the activity month (same month = 0, next month = 1, ...). Use **calendar months**: 2026-01-31 → 2026-02-01 is `month_number = 1`.
- `active_riders`: number of **distinct** riders of the cohort with at least one completed ride in that month.
- `cohort_size`: number of riders in the cohort. `retention_pct = ROUND(active_riders * 100.0 / cohort_size, 2)`.
- Only output (cohort_month, month_number) pairs with `active_riders > 0`.
- Useful PostgreSQL functions: `DATE_TRUNC('month', d)`, `EXTRACT(YEAR FROM d)`, `EXTRACT(MONTH FROM d)`, `AGE(end, start)`, `TO_CHAR(d, 'YYYY-MM')`.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `cohort_month` | `'YYYY-MM'` |
| 2 | `month_number` | 0, 1, 2, ... |
| 3 | `cohort_size` | Number of riders in the cohort |
| 4 | `active_riders` | Number of active riders |
| 5 | `retention_pct` | Percentage, rounded to 2 decimals |

**Sorting:** Not required (rows can be in any order).

## Example output on the sample data (5/9 rows)

| cohort_month | month_number | cohort_size | active_riders | retention_pct |
|---|---|---|---|---|
| 2025-11 | 0 | 3 | 3 | 100.00 |
| 2025-11 | 1 | 3 | 3 | 100.00 |
| 2025-11 | 2 | 3 | 2 | 66.67 |
| 2025-11 | 3 | 3 | 3 | 100.00 |
| 2025-12 | 0 | 2 | 2 | 100.00 |

## Notes

- Only `SELECT` / `WITH` statements are allowed (one statement).
- Your query is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
