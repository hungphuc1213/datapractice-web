# Actual vs Target vs Last Month

> Course: **KPI Metrics** · Topic: **Explaining KPI Changes** · Difficulty: **easy** · Dialect: **PostgreSQL**

## Context

You are a Data Analyst at Bếp Nhà, a fictional grocery chain with stores in several regions. Management wants to understand why this month's numbers moved.

## Data

**`monthly_revenue`**

| Column | Type | Description |
|---|---|---|
| `month` | DATE | first day of the month |
| `region` | TEXT | region |
| `revenue` | BIGINT | revenue (VND) |

**`targets`**

| Column | Type | Description |
|---|---|---|
| `month` | DATE | first day of the month |
| `region` | TEXT | region |
| `target` | BIGINT | revenue target (VND) |

## Requirements

- Report only the **latest month** in `monthly_revenue`, one row per region.
- `vs_target_pct` = (revenue - target) / target × 100; `vs_last_month_pct` = (revenue - last month's revenue of the same region) / that revenue × 100.
- Both 2 decimals.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `region` | region |
| 2 | `revenue` | revenue of the latest month |
| 3 | `target` | target |
| 4 | `vs_target_pct` | % above (+) or below (-) target |
| 5 | `vs_last_month_pct` | % change vs last month |

**Sorting:** By `vs_target_pct` descending, then `region` A→Z.

## Example output on the sample data (3/3 rows)

| region | revenue | target | vs_target_pct | vs_last_month_pct |
|---|---|---|---|---|
| South | 8202539566 | 8473000000 | -3.19 | 22.64 |
| North | 5404394588 | 6138000000 | -11.95 | -0.62 |
| Central | 3984461259 | 5160000000 | -22.78 | -23.83 |

## Notes

- Only `SELECT` / `WITH` statements are allowed (one statement).
- Your query is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
