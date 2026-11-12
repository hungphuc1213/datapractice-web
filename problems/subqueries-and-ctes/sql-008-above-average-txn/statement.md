# Transactions Above the Average

> Topic: **Subqueries & CTEs** · Difficulty: **easy** · Dialect: **PostgreSQL**

## Context

You are a Data Analyst at a digital wallet company. The data contains users, merchants and payment transactions. The Risk team wants to look at transactions whose value is higher than the norm.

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

- Find the successful transactions whose `amount` is **greater than** (>) the average amount of **all successful transactions**.
- A **successful** transaction is one with `status = 'success'`. Failed / refunded transactions are not part of the average.
- Keep transactions whose `user_id` is NULL.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `txn_id` | Transaction ID |
| 2 | `user_id` | Paying user |
| 3 | `amount` | Amount |

**Sorting:** Not required (rows can be in any order).

## Example output on the sample data (2/2 rows)

| txn_id | user_id | amount |
|---|---|---|
| 1004 | 3 | 4500 |
| 1011 | 2 | 2990 |

## Notes

- Only `SELECT` / `WITH` statements are allowed (one statement).
- Your query is also graded on hidden datasets that differ from the sample data; do not hardcode values.
