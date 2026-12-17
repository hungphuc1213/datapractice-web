# Maintenance Budget vs Actual Spend

> Topic: **Combining Tables: JOIN & UNION** · Difficulty: **medium** · Dialect: **PostgreSQL**

## Context

The Operations team keeps two tables: the approved bike-maintenance budget per district (`maintenance_budget`) and the actual maintenance spend (`maintenance_spend`), with at most one row per district in each table. Some districts have a budget but no spend yet, and some have spend even though they never received a budget.

## Data

**`maintenance_budget`**

| Column | Type | Description |
|---|---|---|
| `district_name` | TEXT | District |
| `budget` | INTEGER | Approved maintenance budget in USD |

**`maintenance_spend`**

| Column | Type | Description |
|---|---|---|
| `district_name` | TEXT | District |
| `spend` | INTEGER | Actual maintenance spend in USD |

## Requirements

- Build a reconciliation table for **all** districts that appear in at least one of the two tables.
- When a district is missing from a table, the corresponding value is 0 (not NULL).
- `variance = spend - budget`.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `district_name` | District (never NULL) |
| 2 | `budget` | Budget, 0 if none |
| 3 | `spend` | Actual spend, 0 if none |
| 4 | `variance` | `spend - budget` |

**Sorting:** Not required (rows can be in any order).

## Example output on the sample data (5/6 rows)

| district_name | budget | spend | variance |
|---|---|---|---|
| Greenfield | 80000 | 0 | -80000 |
| Harbor Point | 120000 | 95000 | -25000 |
| Hillcrest | 450000 | 450000 | 0 |
| Old Quarter | 500000 | 560000 | 60000 |
| Riverbend | 300000 | 280000 | -20000 |

## Notes

- Only `SELECT` / `WITH` statements are allowed (one statement).
- Your query is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
