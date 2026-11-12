# Merchants With Above-Average Revenue

> Topic: **Subqueries & CTEs** · Difficulty: **medium** · Dialect: **PostgreSQL**

## Context

You are a Data Analyst at a digital wallet company. The data contains users, merchants and payment transactions. The Partnerships team wants to pick standout merchants to negotiate special deals with.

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

- Step 1: compute the revenue (sum of successful `amount`) of every merchant **that exists in `merchants`** and has at least one successful transaction.
- Step 2: keep only the merchants whose revenue is **greater than** (>) the average revenue of the merchants from step 1.
- A **successful** transaction is one with `status = 'success'`.
- Hint: use a CTE for step 1.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `merchant_id` | Merchant ID |
| 2 | `merchant_name` | Merchant name |
| 3 | `revenue` | Revenue |

**Sorting:** Not required (rows can be in any order).

## Example output on the sample data (1/1 rows)

| merchant_id | merchant_name | revenue |
|---|---|---|
| 104 | Star Electronics | 7490 |

## Notes

- Only `SELECT` / `WITH` statements are allowed (one statement).
- Your query is also graded on hidden datasets that differ from the sample data; do not hardcode values.
