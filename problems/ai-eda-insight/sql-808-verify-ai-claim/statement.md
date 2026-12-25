# Verify the Claim: Conversion Fell

> Course: **AI for Data Analyst** · Topic: **EDA & Insight with AI** · Difficulty: **medium** · Dialect: **PostgreSQL**

## Context

The assistant summarised a new checkout page at Kite Commerce: *“Conversion improved on every device, so the average conversion improved.”* The product lead sees the opposite in the overall figure.

You were in a hurry and sent the AI assistant one sentence:

```prompt-bad
Compare conversion before and after for each device and add a Total row.
```

The query it wrote is already in the editor. It runs without an error, but **the result is not right yet**. Find the mistake and repair it. You do not have to start again from zero.

## Data

**`funnel`**

| Column | Type | Description |
|---|---|---|
| `period` | TEXT | 'before' or 'after' the new page |
| `device` | TEXT | device |
| `sessions` | INTEGER | sessions |
| `orders` | INTEGER | orders |

## Requirements

- One row per `device` plus one row `Total`.
- `cr_before`, `cr_after` = orders / sessions × 100 (2 decimals). For `Total`, use the sum of orders over the sum of sessions.
- `change_pp` = after − before in percentage points, computed on unrounded rates, then rounded to 2 decimals.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `device` | device or 'Total' |
| 2 | `cr_before` | conversion before (%) |
| 3 | `cr_after` | conversion after (%) |
| 4 | `change_pp` | change in points |

**Sorting:** Devices A→Z, then `Total` last.

## Example output on the sample data (3/3 rows)

| device | cr_before | cr_after | change_pp |
|---|---|---|---|
| Desktop | 6.2 | 6.67 | 0.47 |
| Mobile | 1.94 | 2.11 | 0.17 |
| Total | 5.03 | 3.49 | -1.54 |

## Need a hint?

> [!HINT] Hint 1
>
> The device rows are right, only `Total` differs. Which function does the draft use to compute it?

> [!HINT] Hint 2 (close to the answer)
>
> First add up `sessions` and `orders` of all devices (a `UNION ALL` that adds a `'Total'` device), and only then divide.

## Notes

- Only `SELECT` / `WITH` statements are allowed (one statement).
- Your query is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
