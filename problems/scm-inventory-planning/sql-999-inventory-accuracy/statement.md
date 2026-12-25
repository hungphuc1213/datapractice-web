# Can You Trust the Stock Figures?

> Course: **Supply Chain & Logistics Analytics** · Topic: **Inventory Planning** · Difficulty: **easy** · Dialect: **PostgreSQL**

## Context

You are a Data Analyst at **Vela Express**, a (fictional) logistics company. The warehouse was counted by hand last night. The manager is happy because the net difference is almost zero. Pluses and minuses may simply cancel out.

## Data

**`stock_count`**

| Column | Type | Description |
|---|---|---|
| `location_id` | INTEGER | shelf location |
| `zone` | TEXT | zone |
| `sku` | TEXT | product |
| `system_units` | INTEGER | units in the system |
| `counted_units` | INTEGER | units counted |
| `unit_cost` | INTEGER | cost of one unit (VND) |

## Requirements

- `accuracy_pct` = locations where both numbers are **equal** / all locations × 100, 2 decimals.
- `net_variance` = sum of (counted − system) × `unit_cost`. It can be negative.
- `gross_variance` = sum of the **absolute** differences × `unit_cost`.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `zone` | zone |
| 2 | `locations` | locations counted |
| 3 | `accuracy_pct` | locations without error |
| 4 | `net_variance` | net value (VND) |
| 5 | `gross_variance` | absolute value (VND) |

**Sorting:** By `gross_variance` descending, then `zone` A→Z.

## Example output on the sample data (3/3 rows)

| zone | locations | accuracy_pct | net_variance | gross_variance |
|---|---|---|---|---|
| Zone A | 10 | 30 | 6990000 | 7830000 |
| Zone C | 9 | 66.67 | 5310000 | 6930000 |
| Zone B | 11 | 54.55 | -1610000 | 2510000 |

## Notes

- Only `SELECT` / `WITH` statements are allowed (one statement).
- Your query is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
