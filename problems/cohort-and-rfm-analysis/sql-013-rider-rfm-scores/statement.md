# Rider RFM Scores

> Topic: **Cohort & RFM Analysis** · Difficulty: **hard** · Dialect: **PostgreSQL**

## Context

You are a Data Analyst at **PedalGo**, a city bike-sharing company. Riders unlock bikes at docking stations with the PedalGo app; every ride is logged with its fare. The CRM team wants to segment riders with RFM to run a win-back campaign.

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

- **Cleaning**: only use rides with `ride_status = 'completed'` and a non-NULL `rider_id`.
- `snapshot_date` = the **latest valid ride date in the data + 1 day** (do not use `CURRENT_DATE`).
- `recency_days` = number of days from the rider's latest valid ride to `snapshot_date`. `frequency` = number of distinct `ride_id`. `monetary` = sum of `fare`.
- Score 1–5 with `NTILE(5)` (5 is best):
  - `r_score`: `NTILE(5) OVER (ORDER BY recency_days DESC, rider_id ASC)`
  - `f_score`: `NTILE(5) OVER (ORDER BY frequency ASC, rider_id ASC)`
  - `m_score`: `NTILE(5) OVER (ORDER BY monetary ASC, rider_id ASC)`
  - (`rider_id ASC` is required as a tie-breaker, otherwise NTILE results are not deterministic.)
- `rfm_code` = the 3 scores concatenated, e.g. `'545'`.
- Useful PostgreSQL facts: `date + 1` adds one day to a DATE, and `date_a - date_b` returns the number of days as an INTEGER.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `rider_id` | Rider ID |
| 2 | `recency_days` | Number of days |
| 3 | `frequency` | Number of rides |
| 4 | `monetary` | Total fare |
| 5 | `r_score` | 1–5 |
| 6 | `f_score` | 1–5 |
| 7 | `m_score` | 1–5 |
| 8 | `rfm_code` | TEXT, e.g. `'545'` |

**Sorting:** Not required (rows can be in any order).

## Example output on the sample data (5/8 rows)

| rider_id | recency_days | frequency | monetary | r_score | f_score | m_score | rfm_code |
|---|---|---|---|---|---|---|---|
| 1 | 3 | 5 | 1000 | 4 | 5 | 3 | 453 |
| 2 | 4 | 4 | 3560 | 3 | 4 | 4 | 344 |
| 3 | 7 | 3 | 4739 | 3 | 3 | 5 | 335 |
| 4 | 25 | 2 | 292 | 2 | 2 | 2 | 222 |
| 5 | 71 | 1 | 210 | 1 | 1 | 2 | 112 |

## Notes

- Only `SELECT` / `WITH` statements are allowed (one statement).
- Your query is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
