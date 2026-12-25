# Three Stores Disappeared

> Course: **AI for Data Analyst** · Topic: **AI-assisted SQL** · Difficulty: **easy** · Dialect: **PostgreSQL**

## Context

The operations director of Kite Commerce wants every store in the monthly report, **including stores without a completed order**. The draft uses a LEFT JOIN, yet some stores are missing.

You were in a hurry and sent the AI assistant one sentence:

```prompt-bad
Report completed orders and revenue per store. Use a LEFT JOIN so that no store is lost.
```

The query it wrote is already in the editor. It runs without an error, but **the result is not right yet**. Find the mistake and repair it. You do not have to start again from zero.

## Data

**`stores`**

| Column | Type | Description |
|---|---|---|
| `store_id` | INTEGER | store |
| `store_name` | TEXT | name |
| `region` | TEXT | region |

**`orders`**

| Column | Type | Description |
|---|---|---|
| `order_id` | INTEGER | order |
| `store_id` | INTEGER | store |
| `amount` | INTEGER | order value (VND) |
| `status` | TEXT | 'completed' or 'cancelled' |

## Requirements

- One row per store, for every store in `stores`.
- `completed_orders` = number of completed orders, 0 if none.
- `revenue` = sum of `amount` of completed orders, 0 if none (not NULL).

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `store_name` | store |
| 2 | `region` | region |
| 3 | `completed_orders` | completed orders |
| 4 | `revenue` | completed revenue |

**Sorting:** By `revenue` descending, then `store_name` A→Z.

## Example output on the sample data (8/8 rows)

| store_name | region | completed_orders | revenue |
|---|---|---|---|
| Store 06 | North | 3 | 2110000 |
| Store 01 | Central | 3 | 1440000 |
| Store 02 | South | 2 | 1330000 |
| Store 08 | Central | 2 | 1310000 |
| Store 07 | North | 2 | 1060000 |
| Store 03 | Central | 0 | 0 |
| Store 04 | South | 0 | 0 |
| Store 05 | Central | 0 | 0 |

## Need a hint?

> [!HINT] Hint 1
>
> Count the rows: the draft returns fewer stores than the `stores` table holds. For a store without orders, what is `o.status`, and what does `WHERE` do with that row?

> [!HINT] Hint 2 (close to the answer)
>
> Move the condition on `status` from `WHERE` into the `ON` of the `LEFT JOIN`. The rest of the query can stay.

## Notes

- Only `SELECT` / `WITH` statements are allowed (one statement).
- Your query is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
