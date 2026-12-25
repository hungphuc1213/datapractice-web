# The Biggest Downtime Reason per Line

> Course: **Manufacturing & Quality Analytics** · Topic: **Production & OEE** · Difficulty: **medium** · Dialect: **PostgreSQL**

## Context

You are a Data Analyst at **Kova Works**, a (fictional) bicycle factory. The maintenance team can work on one topic per line this month. Which reason costs the most minutes?

## Data

**`stops`**

| Column | Type | Description |
|---|---|---|
| `stop_id` | INTEGER | stop |
| `line` | TEXT | line |
| `reason` | TEXT | reason |
| `stop_date` | DATE | date |
| `minutes` | INTEGER | duration |

## Requirements

- Ignore `Planned maintenance`: it is not a loss to repair.
- `top_reason` = the reason with the most **minutes** on the line. Equal minutes: the first in alphabetical order.
- `share_pct` = its minutes / all counted minutes of the line × 100, 1 decimal.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `line` | line |
| 2 | `top_reason` | biggest reason |
| 3 | `stops` | number of stops |
| 4 | `minutes` | minutes lost |
| 5 | `share_pct` | share of the line |

**Sorting:** By `line` A→Z.

## Example output on the sample data (3/3 rows)

| line | top_reason | stops | minutes | share_pct |
|---|---|---|---|---|
| Line 1 | Changeover | 3 | 67 | 33.8 |
| Line 2 | Breakdown | 3 | 145 | 35.6 |
| Line 3 | Changeover | 4 | 270 | 79.2 |

## Notes

- Only `SELECT` / `WITH` statements are allowed (one statement).
- Your query is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
