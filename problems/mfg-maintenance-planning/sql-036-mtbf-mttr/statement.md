# MTBF and MTTR per Machine

> Course: **Manufacturing & Quality Analytics** · Topic: **Maintenance & Planning** · Difficulty: **easy** · Dialect: **PostgreSQL**

## Context

You are a Data Analyst at **Kova Works**, a (fictional) bicycle factory. One maintenance team, four machines. Which one fails often, and which one takes long to repair?

## Data

**`machines`**

| Column | Type | Description |
|---|---|---|
| `machine` | TEXT | machine |
| `run_hours` | INTEGER | hours of running in June |

**`maintenance`**

| Column | Type | Description |
|---|---|---|
| `job_id` | INTEGER | job |
| `machine` | TEXT | machine |
| `kind` | TEXT | 'failure' or 'planned' |
| `minutes` | INTEGER | duration in minutes |

## Requirements

- Count `failure` jobs only. Planned maintenance is not a failure.
- `mtbf_hours` = run hours / failures, 1 decimal. `mttr_hours` = average failure duration in **hours**, 2 decimals. Both NULL without a failure.
- `availability_pct` = run hours / (run hours + repair hours) × 100, 1 decimal (100 without a failure).

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `machine` | machine |
| 2 | `failures` | failures |
| 3 | `mtbf_hours` | hours between failures |
| 4 | `mttr_hours` | hours per repair |
| 5 | `availability_pct` | technical availability |

**Sorting:** By `machine` A→Z.

## Example output on the sample data (4/4 rows)

| machine | failures | mtbf_hours | mttr_hours | availability_pct |
|---|---|---|---|---|
| Conveyor | 0 | NULL | NULL | 100 |
| Paint robot | 3 | 132 | 2.38 | 98.2 |
| Press | 10 | 32.4 | 0.88 | 97.4 |
| Welder | 2 | 195.5 | 8.97 | 95.6 |

## Notes

- Only `SELECT` / `WITH` statements are allowed (one statement).
- Your query is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
