# Revenue by Category

> Topic: **Joins & Unions** · Difficulty: **easy** · Dialect: **PostgreSQL**

## Context

You are a Data Analyst at a digital wallet company. The data contains users, merchants and payment transactions. The Business team wants to know how much revenue each business category brings in.

## Data

**`transactions`**

| Column | Type | Description |
|---|---|---|
| `txn_id` | INTEGER | Transaction ID (primary key, unique) |
| `user_id` | INTEGER | Paying user (FK → `users.user_id`), may be NULL |
| `merchant_id` | INTEGER | Merchant (FK → `merchants.merchant_id`), may point to a merchant that does not exist |
| `txn_date` | DATE | Transaction date |
| `amount` | INTEGER | Amount in USD, always > 0 |
| `status` | TEXT | `'success'` / `'failed'` / `'refunded'` |

**`merchants`**

| Column | Type | Description |
|---|---|---|
| `merchant_id` | INTEGER | Merchant ID (primary key) |
| `merchant_name` | TEXT | Merchant name |
| `category` | TEXT | Business category |

## Requirements

- Compute the total revenue and the number of successful transactions for each `category`.
- A **successful** transaction is one with `status = 'success'`.
- Only count transactions whose `merchant_id` exists in `merchants` (transactions with an unknown merchant are ignored).
- Categories without any successful transaction must **not** appear.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `category` | Business category |
| 2 | `total_revenue` | Sum of `amount` |
| 3 | `txn_count` | Number of successful transactions |

**Sorting:** Not required (rows can be in any order).

## Example output on the sample data (4/4 rows)

| category | total_revenue | txn_count |
|---|---|---|
| Electronics | 7490 | 2 |
| Entertainment | 540 | 3 |
| F&B | 817 | 10 |
| Grocery | 1620 | 5 |

## Notes

- Only `SELECT` / `WITH` statements are allowed (one statement).
- Your query is also graded on hidden datasets that differ from the sample data; do not hardcode values.
