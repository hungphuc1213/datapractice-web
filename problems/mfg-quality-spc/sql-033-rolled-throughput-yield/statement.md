# The Hidden Rework: Rolled Yield

> Course: **Manufacturing & Quality Analytics** · Topic: **Quality & SPC** · Difficulty: **hard** · Dialect: **PostgreSQL**

## Context

You are a Data Analyst at **Kova Works**, a (fictional) bicycle factory. In the end every bicycle passes. But how many went through all three steps without rework?

## Data

**`inspections`**

| Column | Type | Description |
|---|---|---|
| `unit_id` | INTEGER | bicycle |
| `model` | TEXT | model |
| `step` | TEXT | 'Weld', 'Paint' or 'Assembly' |
| `attempt` | INTEGER | 1 = first check, 2 and more = after rework |
| `result` | TEXT | 'pass' or 'fail' |

## Requirements

- First-pass yield of a step = units passing at attempt 1 / units checked at the step.
- `rty_pct` = **product** of the three first-pass yields × 100, 1 decimal.
- `weakest_step` = step with the lowest first-pass yield (equal: alphabetically first), `weakest_fpy_pct` = its yield in %, 1 decimal.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `model` | model |
| 2 | `rty_pct` | rolled throughput yield |
| 3 | `weakest_step` | weakest step |
| 4 | `weakest_fpy_pct` | its first-pass yield |

**Sorting:** By `model` A→Z.

## Example output on the sample data (2/2 rows)

| model | rty_pct | weakest_step | weakest_fpy_pct |
|---|---|---|---|
| City | 79.5 | Paint | 87.5 |
| Mountain | 57.7 | Assembly | 74.3 |

## Notes

- Only `SELECT` / `WITH` statements are allowed (one statement).
- Your query is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
