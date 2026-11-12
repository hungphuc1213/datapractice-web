# Total Spending for Every User

> Topic: **Joins & Unions** · Difficulty: **medium** · Dialect: **PostgreSQL**

## Context

You are a Data Analyst at a digital wallet company. The data contains users, merchants and payment transactions. You need a spending summary for **every** user, including people who have not spent a single dollar yet.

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

- For each user in `users`, compute the total amount and the number of successful transactions.
- A **successful** transaction is one with `status = 'success'`.
- Users without successful transactions: `total_spent = 0` and `success_txn_count = 0` (not NULL).
- Include transactions whose `merchant_id` does not exist in `merchants` (this problem does not need the merchants table).

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `user_id` | User ID |
| 2 | `full_name` | Full name |
| 3 | `city` | City |
| 4 | `total_spent` | Sum of successful `amount`, 0 if none |
| 5 | `success_txn_count` | Number of successful transactions, 0 if none |

**Sorting:** Not required (rows can be in any order).

## Example output on the sample data (5/10 rows)

| user_id | full_name | city | total_spent | success_txn_count |
|---|---|---|---|---|
| 1 | Alice Carter | New York | 1000 | 5 |
| 2 | Ben Thompson | Chicago | 3560 | 4 |
| 3 | Chloe Lee | New York | 4739 | 3 |
| 4 | Daniel Price | Seattle | 292 | 2 |
| 5 | Grace Hall | Chicago | 210 | 1 |

## Notes

- Only `SELECT` / `WITH` statements are allowed (one statement).
- Your query is also graded on hidden datasets that differ from the sample data; do not hardcode values.
