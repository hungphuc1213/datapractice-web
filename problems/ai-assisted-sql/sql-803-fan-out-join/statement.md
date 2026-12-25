# Revenue Doubled Overnight

> Course: **AI for Data Analyst** · Topic: **AI-assisted SQL** · Difficulty: **medium** · Dialect: **PostgreSQL**

## Context

The assistant at Kite Commerce was asked for the ordered value and the paid amount per channel. The dashboard now shows far more revenue than the accounting system. An order can have several items **and** several payments.

You were in a hurry and sent the AI assistant one sentence:

```prompt-bad
Give me the number of orders, the ordered value and the paid amount per channel.
```

The query it wrote is already in the editor. It runs without an error, but **the result is not right yet**. Find the mistake and repair it. You do not have to start again from zero.

## Data

**`orders`**

| Column | Type | Description |
|---|---|---|
| `order_id` | INTEGER | order |
| `channel` | TEXT | sales channel |

**`order_items`**

| Column | Type | Description |
|---|---|---|
| `item_id` | INTEGER | order line |
| `order_id` | INTEGER | order |
| `quantity` | INTEGER | units |
| `unit_price` | INTEGER | price per unit (VND) |

**`payments`**

| Column | Type | Description |
|---|---|---|
| `payment_id` | INTEGER | payment |
| `order_id` | INTEGER | order |
| `amount` | INTEGER | paid amount (VND) |

## Requirements

- Per `channel`: `orders` = number of orders.
- `ordered_value` = sum of `quantity × unit_price`, each item counted once.
- `paid_amount` = sum of `amount`, each payment counted once.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `channel` | sales channel |
| 2 | `orders` | number of orders |
| 3 | `ordered_value` | value of the items |
| 4 | `paid_amount` | amount paid |

**Sorting:** By `ordered_value` descending, then `channel` A→Z.

## Example output on the sample data (3/3 rows)

| channel | orders | ordered_value | paid_amount |
|---|---|---|---|
| App | 3 | 7800000 | 7800000 |
| Website | 6 | 6950000 | 6950000 |
| Marketplace | 5 | 3570000 | 3570000 |

## Need a hint?

> [!HINT] Hint 1
>
> Take one order with 2 items and 3 payments. How many rows does it have after the two joins, and what does `SUM` do with them?

> [!HINT] Hint 2 (close to the answer)
>
> Write two CTEs, one for `order_items` and one for `payments`, each with `GROUP BY order_id`. Both then have one row per order and can be joined to `orders` safely.

## Notes

- Only `SELECT` / `WITH` statements are allowed (one statement).
- Your query is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
