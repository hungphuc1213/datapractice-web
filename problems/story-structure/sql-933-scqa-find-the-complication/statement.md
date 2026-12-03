# SCQA: Find the Complication

> Course: **Data Storytelling** · Topic: **Story Structure: SCQA & Pyramid** · Difficulty: **medium** · Dialect: **PostgreSQL**

## Context

You are a Data Analyst at Green Basket, a fictional grocery-delivery company in five regions. You are writing the monthly review with the SCQA structure, and you need the Complication: which regions are both behind target and shrinking?

## Data

**`monthly_kpi`**

| Column | Type | Description |
|---|---|---|
| `month_start` | DATE | first day of the month |
| `region` | TEXT | region |
| `revenue` | BIGINT | revenue (VND) |
| `target` | BIGINT | revenue target (VND) |

## Requirements

- Look only at the **latest** month. Per region: `attainment` = revenue / target × 100 (2 decimals).
- `mom_change` = % change of revenue versus the **previous** month of the same region (2 decimals).
- `verdict` = 'complication' when attainment < 95 **and** revenue fell versus the previous month; 'watch' when only attainment < 95; otherwise 'on track'.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `region` | region |
| 2 | `attainment` | % of target reached |
| 3 | `mom_change` | % change vs previous month |
| 4 | `verdict` | 'complication', 'watch' or 'on track' |

**Sorting:** By `attainment` ascending, then `region` A→Z.

## Example output on the sample data (5/5 rows)

| region | attainment | mom_change | verdict |
|---|---|---|---|
| North | 95 | 6.86 | on track |
| Mekong | 102.62 | -14.95 | on track |
| Central | 102.83 | -14.51 | on track |
| South | 105.19 | -6.63 | on track |
| Highlands | 106.74 | 9.36 | on track |

## Notes

- Only `SELECT` / `WITH` statements are allowed (one statement).
- Your query is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
