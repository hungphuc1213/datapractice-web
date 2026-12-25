# Waiting Time in the Emergency Room

> Course: **Healthcare Analytics** · Topic: **Appointments and Waiting Time** · Difficulty: **medium** · Dialect: **PostgreSQL**

## Context

You are a Data Analyst at **Lam Giang Hospital**, a (fictional) general hospital. The average waiting time is on target, and the complaints keep coming. Report what a typical patient and an unlucky patient experience, for each triage level.

## Data

**`visits`**

| Column | Type | Description |
|---|---|---|
| `visit_id` | INTEGER | visit |
| `level` | TEXT | triage level, 1 = most urgent |
| `arrived_at` | TIMESTAMP | arrival |
| `seen_at` | TIMESTAMP | first contact with a doctor, NULL when the patient left before |

**`targets`**

| Column | Type | Description |
|---|---|---|
| `level` | TEXT | triage level |
| `target_min` | INTEGER | longest acceptable wait in minutes |

## Requirements

- Waiting time = minutes from arrival to the doctor. `median_wait` and `p90_wait` use `PERCENTILE_CONT` over patients who were seen, 1 decimal.
- `within_target_pct` = patients seen within the target / **all arrivals** × 100, 1 decimal. Someone who gave up was not treated in time.
- `left_without_being_seen` = arrivals without `seen_at`.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `level` | triage level |
| 2 | `arrivals` | arrivals |
| 3 | `median_wait` | median wait in minutes |
| 4 | `p90_wait` | 90th percentile in minutes |
| 5 | `within_target_pct` | seen within the target |
| 6 | `left_without_being_seen` | left before seeing a doctor |

**Sorting:** By `level`.

## Example output on the sample data (3/3 rows)

| level | arrivals | median_wait | p90_wait | within_target_pct | left_without_being_seen |
|---|---|---|---|---|---|
| 1 Emergency | 25 | 6 | 8 | 96 | 0 |
| 2 Urgent | 21 | 27 | 43 | 61.9 | 0 |
| 3 Standard | 51 | 84.5 | 248.5 | 47.1 | 9 |

## Notes

- Only `SELECT` / `WITH` statements are allowed (one statement).
- Your query is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
