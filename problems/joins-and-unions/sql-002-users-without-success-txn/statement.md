# Users Without a Successful Payment

> Topic: **Joins & Unions** · Difficulty: **easy** · Dialect: **PostgreSQL**

## Context

You are a Data Analyst at a digital wallet company. The data contains users, merchants and payment transactions. The CRM team wants to send an activation voucher to people who opened a wallet but never completed a successful payment.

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

- List the users who have **no successful transaction at all**.
- A **successful** transaction is one with `status = 'success'`.
- Users who only have `failed` / `refunded` transactions have still never paid successfully → they must appear.
- Note: `transactions.user_id` can be NULL.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `user_id` | User ID |
| 2 | `full_name` | Full name |

**Sorting:** Not required (rows can be in any order).

## Example output on the sample data (2/2 rows)

| user_id | full_name |
|---|---|
| 8 | Laura Bell |
| 10 | Nina Patel |

## Notes

- Only `SELECT` / `WITH` statements are allowed (one statement).
- Your query is also graded on hidden datasets that differ from the sample data; do not hardcode values.
