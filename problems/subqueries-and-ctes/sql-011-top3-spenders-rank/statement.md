# Top 3 Spenders (With Ties)

> Topic: **Subqueries & CTEs** · Difficulty: **medium** · Dialect: **PostgreSQL**

## Context

You are a Data Analyst at a digital wallet company. The data contains users, merchants and payment transactions. The Loyalty team wants to give a gift to the top 3 users who spent the most. If there is a tie, everyone tied receives a gift.

## Data

**`users`**

| Column | Type | Description |
|---|---|---|
| `user_id` | INTEGER | User ID (primary key) |
| `full_name` | TEXT | Full name |
| `city` | TEXT | City |
| `signup_date` | DATE | Wallet sign-up date |
| `referrer_id` | INTEGER | `user_id` of the person who referred this user (FK → `users.user_id`), may be NULL or point to a user that does not exist |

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

- Compute the total amount of successful transactions of each user (ignore NULL `user_id`).
- Rank users with **`RANK()`** by total amount, highest first (equal totals → same rank and the next rank is skipped, e.g. 1, 2, 2, 4).
- Keep every user with `spending_rank <= 3` (there can be more than 3 rows when there are ties).
- A **successful** transaction is one with `status = 'success'`.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `user_id` | User ID |
| 2 | `full_name` | Full name |
| 3 | `total_spent` | Total successful amount |
| 4 | `spending_rank` | Rank from `RANK()` |

**Sorting:** Not required (rows can be in any order).

## Example output on the sample data (3/3 rows)

| user_id | full_name | total_spent | spending_rank |
|---|---|---|---|
| 1 | Alice Carter | 1000 | 3 |
| 2 | Ben Thompson | 3560 | 2 |
| 3 | Chloe Lee | 4739 | 1 |

## Notes

- Only `SELECT` / `WITH` statements are allowed (one statement).
- Your query is also graded on hidden datasets that differ from the sample data; do not hardcode values.
