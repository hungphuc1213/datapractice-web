# The Pay Gap: Per Level and Overall

> Course: **HR & People Analytics** · Topic: **Performance & Pay** · Difficulty: **hard** · Dialect: **PostgreSQL**

## Context

You are a People Analyst at **Orion Tech**, a (fictional) software company. A newspaper asks for the pay gap. One number would mislead. Prepare the gap per level and, in the last row, for the whole company.

## Data

**`employees`**

| Column | Type | Description |
|---|---|---|
| `employee_id` | INTEGER | employee code |
| `level` | TEXT | level |
| `gender` | TEXT | 'F' or 'M' |
| `salary` | INTEGER | monthly salary (VND) |

## Requirements

- `gap_pct` = (average of men − average of women) / average of men × 100, from the unrounded averages, 1 decimal.
- NULL for `avg_women` and `gap_pct` when a level has no women.
- The last row is `All levels` and is calculated from **all employees**, not from the averages of the levels.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `level` | level or All levels |
| 2 | `women` | number of women |
| 3 | `men` | number of men |
| 4 | `avg_women` | average salary, women |
| 5 | `avg_men` | average salary, men |
| 6 | `gap_pct` | pay gap |

**Sorting:** Levels A→Z, `All levels` last.

## Example output on the sample data (5/5 rows)

| level | women | men | avg_women | avg_men | gap_pct |
|---|---|---|---|---|---|
| Analyst | 11 | 10 | 26090909 | 26140000 | 0.2 |
| Junior | 14 | 7 | 20078571 | 20142857 | 0.3 |
| Lead | 0 | 5 | NULL | 50720000 | NULL |
| Senior | 8 | 14 | 35412500 | 37964286 | 6.7 |
| All levels | 33 | 36 | 25800000 | 32986111 | 21.8 |

## Notes

- Only `SELECT` / `WITH` statements are allowed (one statement).
- Your query is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
