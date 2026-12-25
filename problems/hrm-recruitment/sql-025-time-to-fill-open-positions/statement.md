# Time to Fill Without Hiding Open Positions

> Course: **HR & People Analytics** · Topic: **Recruitment Analytics** · Difficulty: **medium** · Dialect: **PostgreSQL**

## Context

You are a People Analyst at **Orion Tech**, a (fictional) software company. The last report praised a short time to fill. It did not mention the positions that nobody can fill. Show both sides, as of 30 June 2026.

## Data

**`positions`**

| Column | Type | Description |
|---|---|---|
| `position_id` | INTEGER | position |
| `department` | TEXT | department |
| `opened_on` | DATE | opened |
| `accepted_on` | DATE | offer accepted, NULL = still open |

## Requirements

- `median_days_to_fill` = median of `accepted_on` − `opened_on` over the filled positions, 1 decimal.
- `still_open` = positions without `accepted_on`. `oldest_open_days` = age of the oldest of them on 2026-06-30, NULL when none is open.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `department` | department |
| 2 | `filled` | positions filled |
| 3 | `median_days_to_fill` | median time to fill |
| 4 | `still_open` | positions open |
| 5 | `oldest_open_days` | age of the oldest one |

**Sorting:** By `department` A→Z.

## Example output on the sample data (4/4 rows)

| department | filled | median_days_to_fill | still_open | oldest_open_days |
|---|---|---|---|---|
| Engineering | 3 | 28 | 2 | 117 |
| Finance | 6 | 31.5 | 1 | 135 |
| Sales | 3 | 52 | 2 | 149 |
| Support | 5 | 34 | 2 | 158 |

## Notes

- Only `SELECT` / `WITH` statements are allowed (one statement).
- Your query is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
