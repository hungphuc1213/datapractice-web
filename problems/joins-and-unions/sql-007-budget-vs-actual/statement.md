# Budget vs Actual Spend

> Topic: **Joins & Unions** · Difficulty: **medium** · Dialect: **PostgreSQL**

## Context

The Finance department has two tables: the approved budget (`dept_budget`) and the actual spend (`dept_actual`), with at most one row per department in each table. Some departments have a budget but no spend yet, and some have spend even though they never received a budget.

## Data

**`dept_budget`**

| Column | Type | Description |
|---|---|---|
| `department` | TEXT | Department name (at most one row per department) |
| `budget` | INTEGER | Approved budget in USD |

**`dept_actual`**

| Column | Type | Description |
|---|---|---|
| `department` | TEXT | Department name (at most one row per department) |
| `actual_spend` | INTEGER | Actual spend in USD |

## Requirements

- Build a reconciliation table for **all** departments that appear in at least one of the two tables.
- When a department is missing from a table, the corresponding value is 0 (not NULL).
- `variance = actual_spend - budget`.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `department` | Department name (never NULL) |
| 2 | `budget` | Budget, 0 if none |
| 3 | `actual_spend` | Actual spend, 0 if none |
| 4 | `variance` | `actual_spend - budget` |

**Sorting:** Not required (rows can be in any order).

## Example output on the sample data (5/6 rows)

| department | budget | actual_spend | variance |
|---|---|---|---|
| Customer Service | 0 | 60000 | 60000 |
| HR | 120000 | 95000 | -25000 |
| IT | 450000 | 450000 | 0 |
| Legal | 80000 | 0 | -80000 |
| Marketing | 500000 | 560000 | 60000 |

## Notes

- Only `SELECT` / `WITH` statements are allowed (one statement).
- Your query is also graded on hidden datasets that differ from the sample data; do not hardcode values.
