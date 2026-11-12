# Transactions Above the User's Own Average

> Topic: **Subqueries & CTEs** · Difficulty: **medium** · Dialect: **PostgreSQL**

## Context

You are a Data Analyst at a digital wallet company. The data contains users, merchants and payment transactions. The Risk team wants to detect transactions that are unusual compared with **that user's own habits**.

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

## Requirements

- Find the successful transactions whose `amount` is **greater than** (>) the average `amount` of the successful transactions **of the same user**.
- A **successful** transaction is one with `status = 'success'`.
- Ignore transactions whose `user_id` is NULL.
- Column `user_avg_amount` = that average, rounded with `ROUND(..., 2)`.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `txn_id` | Transaction ID |
| 2 | `user_id` | Paying user |
| 3 | `amount` | Amount |
| 4 | `user_avg_amount` | The user's average successful amount, rounded to 2 decimals |

**Sorting:** Not required (rows can be in any order).

## Example output on the sample data (5/7 rows)

| txn_id | user_id | amount | user_avg_amount |
|---|---|---|---|
| 1002 | 1 | 320 | 200.00 |
| 1004 | 3 | 4500 | 1579.67 |
| 1008 | 4 | 250 | 146.00 |
| 1011 | 2 | 2990 | 890.00 |
| 1013 | 1 | 410 | 200.00 |

## Notes

- Only `SELECT` / `WITH` statements are allowed (one statement).
- Your query is also graded on hidden datasets that differ from the sample data; do not hardcode values.
