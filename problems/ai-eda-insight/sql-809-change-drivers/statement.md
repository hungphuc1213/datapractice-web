# What Drives the Change?

> Course: **AI for Data Analyst** · Topic: **EDA & Insight with AI** · Difficulty: **medium** · Dialect: **PostgreSQL**

## Context

The assistant explained the revenue change between two quarters at Kite Commerce by category. Its contributions do not add up to the total change: one category was discontinued and another one was launched.

You were in a hurry and sent the AI assistant one sentence:

```prompt-bad
Compute how much each category contributes to the revenue change between the two quarters.
```

The query it wrote is already in the editor. It runs without an error, but **the result is not right yet**. Find the mistake and repair it. You do not have to start again from zero.

## Data

**`category_revenue`**

| Column | Type | Description |
|---|---|---|
| `quarter` | TEXT | two quarters, e.g. '2026-Q1' |
| `category` | TEXT | category |
| `revenue` | BIGINT | revenue (VND). No row = no sales |

## Requirements

- Compare the later quarter with the earlier one, for **every** category sold in either quarter. A missing quarter counts as 0.
- `change` = later revenue − earlier revenue.
- `contribution_pp` = change / total revenue of the **earlier** quarter × 100 (2 decimals).

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `category` | category |
| 2 | `revenue_before` | earlier quarter |
| 3 | `revenue_after` | later quarter |
| 4 | `change` | change (VND) |
| 5 | `contribution_pp` | points of total growth |

**Sorting:** By `change` ascending, then `category` A→Z.

## Example output on the sample data (6/6 rows)

| category | revenue_before | revenue_after | change | contribution_pp |
|---|---|---|---|---|
| Toys | 321000000 | 0 | -321000000 | -23.78 |
| Beauty | 273000000 | 216000000 | -57000000 | -4.22 |
| Fashion | 241000000 | 189000000 | -52000000 | -3.85 |
| Audio | 352000000 | 320000000 | -32000000 | -2.37 |
| Sports | 163000000 | 154000000 | -9000000 | -0.67 |
| Home | 0 | 205000000 | 205000000 | 15.19 |

## Need a hint?

> [!HINT] Hint 1
>
> Compare the number of rows with the example output. Which categories are missing, and in which quarter were they sold?

> [!HINT] Hint 2 (close to the answer)
>
> The table does not have to be joined to itself. Group by `category`, take each quarter with `SUM(revenue) FILTER (WHERE quarter = ...)` and wrap it in `COALESCE(..., 0)`. A `FULL JOIN` works as well.

## Notes

- Only `SELECT` / `WITH` statements are allowed (one statement).
- Your query is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
