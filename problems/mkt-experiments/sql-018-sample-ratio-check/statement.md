# Did the 50/50 Split Work?

> Course: **Marketing & Growth Analytics** · Topic: **Marketing Experiments** · Difficulty: **easy** · Dialect: **PostgreSQL**

## Context

You are a Data Analyst at **Mira Beauty**, a (fictional) online cosmetics shop. Before anyone reads a test result, the group sizes must be checked. All four experiments were planned as 50/50.

## Data

**`experiment_groups`**

| Column | Type | Description |
|---|---|---|
| `experiment` | TEXT | experiment |
| `variant` | TEXT | 'A' or 'B' |
| `visitors` | INTEGER | visitors assigned |

## Requirements

- `z_score` = (visitors in B − half of all visitors) / √(all visitors × 0.25), 2 decimals.
- `status` = `Broken split` when the **size** of `z_score` is above 3, otherwise `OK`.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `experiment` | experiment |
| 2 | `visitors_a` | visitors in A |
| 3 | `visitors_b` | visitors in B |
| 4 | `z_score` | distance from a fair split |
| 5 | `status` | OK or Broken split |

**Sorting:** By `experiment` A→Z.

## Example output on the sample data (4/4 rows)

| experiment | visitors_a | visitors_b | z_score | status |
|---|---|---|---|---|
| Checkout text | 1663 | 1737 | 1.27 | OK |
| Free gift | 2516 | 2784 | 3.68 | Broken split |
| Homepage banner | 2168 | 1932 | -3.69 | Broken split |
| Product video | 3544 | 3756 | 2.48 | OK |

## Notes

- Only `SELECT` / `WITH` statements are allowed (one statement).
- Your query is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
