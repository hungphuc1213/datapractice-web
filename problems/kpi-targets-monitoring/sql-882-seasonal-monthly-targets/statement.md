# Monthly Targets from Last Year's Seasonality

> Course: **KPI Metrics** · Topic: **Setting Targets & Monitoring KPIs** · Difficulty: **medium** · Dialect: **PostgreSQL**

## Context

You are a Data Analyst at Bếp Nhà, a fictional grocery chain with stores in several regions. Management wants to understand why this month's numbers moved.

## Data

**`sales_2025`**

| Column | Type | Description |
|---|---|---|
| `month` | DATE | first day of a 2025 month |
| `revenue` | BIGINT | revenue (VND) |

**`annual_target`**

| Column | Type | Description |
|---|---|---|
| `year` | INTEGER | 2026 |
| `target` | BIGINT | revenue target for the whole year (VND) |

## Requirements

- Split the 2026 annual target over the 12 months in proportion to each month's share of 2025 revenue.
- `share_pct` = month revenue / 2025 total × 100 (2 decimals); `target` = annual target × share (0 decimals, from the unrounded share).
- `month_2026` = the same month in 2026.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `month_2026` | first day of the 2026 month |
| 2 | `share_pct` | share of the year (%) |
| 3 | `target` | monthly target (VND) |

**Sorting:** By `month_2026` ascending.

## Example output on the sample data (12/12 rows)

| month_2026 | share_pct | target |
|---|---|---|
| 2026-01-01 | 9.7 | 1590762125 |
| 2026-02-01 | 8.78 | 1439260970 |
| 2026-03-01 | 12.78 | 2095765974 |
| 2026-04-01 | 8.7 | 1426635874 |
| 2026-05-01 | 7.62 | 1249884527 |
| 2026-06-01 | 6.77 | 1111008468 |
| 2026-07-01 | 6.77 | 1111008468 |
| 2026-08-01 | 7.7 | 1262509623 |
| 2026-09-01 | 7.78 | 1275134719 |
| 2026-10-01 | 7.08 | 1161508853 |
| 2026-11-01 | 6.7 | 1098383372 |
| 2026-12-01 | 9.62 | 1578137028 |

## Notes

- Only `SELECT` / `WITH` statements are allowed (one statement).
- Your query is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
