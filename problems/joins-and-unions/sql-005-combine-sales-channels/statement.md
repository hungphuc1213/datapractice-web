# Combine Online and Offline Orders

> Topic: **Joins & Unions** · Difficulty: **easy** · Dialect: **PostgreSQL**

## Context

A sneaker retail chain has two order sources with the same structure: orders placed on the app (`orders_online`) and purchases at the store counter (`orders_offline`). The tables have no order ID; two different orders can share exactly the same store, date and amount.

## Data

**`orders_online`**

| Column | Type | Description |
|---|---|---|
| `store_id` | INTEGER | Store ID |
| `order_date` | DATE | Order date |
| `amount` | INTEGER | Order value in USD |

**`orders_offline`**

| Column | Type | Description |
|---|---|---|
| `store_id` | INTEGER | Store ID |
| `order_date` | DATE | Order date |
| `amount` | INTEGER | Order value in USD |

## Requirements

- Combine both tables into a single list of orders and add a `channel` column that tells the source: `'online'` or `'offline'`.
- **Keep every order**, including identical rows (each row is a real order).

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `store_id` | Store ID |
| 2 | `order_date` | Order date |
| 3 | `amount` | Order value |
| 4 | `channel` | `'online'` or `'offline'` |

**Sorting:** Not required (rows can be in any order).

## Example output on the sample data (5/11 rows)

| store_id | order_date | amount | channel |
|---|---|---|---|
| 1 | 2026-01-03 | 85 | offline |
| 1 | 2026-01-03 | 85 | online |
| 1 | 2026-01-03 | 120 | online |
| 1 | 2026-02-02 | 99 | online |
| 2 | 2026-01-05 | 45 | offline |

## Notes

- Only `SELECT` / `WITH` statements are allowed (one statement).
- Your query is also graded on hidden datasets that differ from the sample data; do not hardcode values.
