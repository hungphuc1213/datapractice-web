# RFM Scores per Customer

> Topic: **Cohort & RFM Analysis** · Difficulty: **hard** · Dialect: **PostgreSQL**

## Context

You are a Data Analyst at a digital wallet company. The data contains users, merchants and payment transactions. The CRM team wants to segment customers with RFM to run a win-back campaign.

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

- **Cleaning**: only use transactions with `status = 'success'` and a non-NULL `user_id`.
- `snapshot_date` = the **latest valid transaction date in the data + 1 day** (do not use `CURRENT_DATE`).
- `recency_days` = number of days from the user's latest valid transaction to `snapshot_date`. `frequency` = number of distinct `txn_id`. `monetary` = sum of `amount`.
- Score 1–5 with `NTILE(5)` (5 is best):
  - `r_score`: `NTILE(5) OVER (ORDER BY recency_days DESC, user_id ASC)`
  - `f_score`: `NTILE(5) OVER (ORDER BY frequency ASC, user_id ASC)`
  - `m_score`: `NTILE(5) OVER (ORDER BY monetary ASC, user_id ASC)`
  - (`user_id ASC` is required as a tie-breaker, otherwise NTILE results are not deterministic.)
- `rfm_code` = the 3 scores concatenated, e.g. `'545'`.
- Useful PostgreSQL facts: `date + 1` adds one day to a DATE, and `date_a - date_b` returns the number of days as an INTEGER.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `user_id` | User ID |
| 2 | `recency_days` | Number of days |
| 3 | `frequency` | Number of transactions |
| 4 | `monetary` | Total amount |
| 5 | `r_score` | 1–5 |
| 6 | `f_score` | 1–5 |
| 7 | `m_score` | 1–5 |
| 8 | `rfm_code` | TEXT, e.g. `'545'` |

**Sorting:** Not required (rows can be in any order).

## Example output on the sample data (5/8 rows)

| user_id | recency_days | frequency | monetary | r_score | f_score | m_score | rfm_code |
|---|---|---|---|---|---|---|---|
| 1 | 3 | 5 | 1000 | 4 | 5 | 3 | 453 |
| 2 | 4 | 4 | 3560 | 3 | 4 | 4 | 344 |
| 3 | 7 | 3 | 4739 | 3 | 3 | 5 | 335 |
| 4 | 25 | 2 | 292 | 2 | 2 | 2 | 222 |
| 5 | 71 | 1 | 210 | 1 | 1 | 2 | 112 |

## Notes

- Only `SELECT` / `WITH` statements are allowed (one statement).
- Your query is also graded on hidden datasets that differ from the sample data; do not hardcode values.
