# Monthly Cohort Retention

> Topic: **Cohort & RFM Analysis** · Difficulty: **hard** · Dialect: **PostgreSQL**

## Context

You are a Data Analyst at a digital wallet company. The data contains users, merchants and payment transactions. The Product team wants to measure retention by **acquisition cohort**: users are grouped by the month of their first successful transaction.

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

- A **successful** transaction is one with `status = 'success'`. Ignore transactions whose `user_id` is NULL.
- `cohort_month`: month of the user's **first** successful transaction, formatted as `'YYYY-MM'`. (Failed / refunded transactions do not count, even when they happened earlier.)
- `month_number`: number of calendar months between the cohort month and the activity month (same month = 0, next month = 1, ...). Use **calendar months**: 2026-01-31 → 2026-02-01 is `month_number = 1`.
- `active_users`: number of **distinct** users of the cohort with at least one successful transaction in that month.
- `cohort_size`: number of users in the cohort. `retention_pct = ROUND(active_users * 100.0 / cohort_size, 2)`.
- Only output (cohort_month, month_number) pairs with `active_users > 0`.
- Useful PostgreSQL functions: `DATE_TRUNC('month', d)`, `EXTRACT(YEAR FROM d)`, `EXTRACT(MONTH FROM d)`, `AGE(end, start)`, `TO_CHAR(d, 'YYYY-MM')`.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `cohort_month` | `'YYYY-MM'` |
| 2 | `month_number` | 0, 1, 2, ... |
| 3 | `cohort_size` | Number of users in the cohort |
| 4 | `active_users` | Number of active users |
| 5 | `retention_pct` | Percentage, rounded to 2 decimals |

**Sorting:** Not required (rows can be in any order).

## Example output on the sample data (5/9 rows)

| cohort_month | month_number | cohort_size | active_users | retention_pct |
|---|---|---|---|---|
| 2025-11 | 0 | 3 | 3 | 100.00 |
| 2025-11 | 1 | 3 | 3 | 100.00 |
| 2025-11 | 2 | 3 | 2 | 66.67 |
| 2025-11 | 3 | 3 | 3 | 100.00 |
| 2025-12 | 0 | 2 | 2 | 100.00 |

## Notes

- Only `SELECT` / `WITH` statements are allowed (one statement).
- Your query is also graded on hidden datasets that differ from the sample data; do not hardcode values.
