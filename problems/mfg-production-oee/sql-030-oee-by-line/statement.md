# OEE by Line

> Course: **Manufacturing & Quality Analytics** · Topic: **Production & OEE** · Difficulty: **easy** · Dialect: **PostgreSQL**

## Context

You are a Data Analyst at **Kova Works**, a (fictional) bicycle factory. Some shifts last 450 minutes, others only 240. Calculate the OEE of each line for the whole week.

## Data

**`shifts`**

| Column | Type | Description |
|---|---|---|
| `shift_date` | DATE | date |
| `line` | TEXT | line |
| `planned_min` | INTEGER | planned minutes |
| `run_min` | INTEGER | minutes the line was running |
| `ideal_cycle_min` | NUMERIC(10,2) | ideal minutes per unit |
| `total_units` | INTEGER | units made |
| `good_units` | INTEGER | good units |

## Requirements

- Add up the shifts **first**, then divide. All results in %, 1 decimal.
- `availability_pct` = run / planned, `performance_pct` = total units × ideal cycle / run, `quality_pct` = good / total.
- `oee_pct` = good units × ideal cycle / planned.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `line` | line |
| 2 | `availability_pct` | availability |
| 3 | `performance_pct` | performance |
| 4 | `quality_pct` | quality |
| 5 | `oee_pct` | OEE |

**Sorting:** By `line` A→Z.

## Example output on the sample data (3/3 rows)

| line | availability_pct | performance_pct | quality_pct | oee_pct |
|---|---|---|---|---|
| Line 1 | 90.5 | 91 | 96.9 | 79.8 |
| Line 2 | 68.8 | 93.1 | 95.8 | 61.3 |
| Line 3 | 91.3 | 64.7 | 98.3 | 58.1 |

## Notes

- Only `SELECT` / `WITH` statements are allowed (one statement).
- Your query is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
