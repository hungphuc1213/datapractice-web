# Raw RFM Values of Paying Learners

> Topic: **Cohort & RFM Analysis** · Difficulty: **easy** · Dialect: **PostgreSQL**

## Context

You are a Data Analyst at Fluentio, a language-learning mobile app. The `purchases` table logs every plan purchase attempt: Monthly and Annual subscriptions, Lifetime access and one-off Booster Packs. It also contains failed and refunded payments, gift-code redemptions without a learner, free promo codes recorded with amount `0.00` and chargebacks recorded as negative amounts. The CRM team is starting an RFM analysis. Step 1 is to compute the raw **Recency, Frequency and Monetary** values of every paying learner, measured from a fixed snapshot date.

## Data

**`purchases`**

| Column | Type | Description |
|---|---|---|
| `purchase_id` | INTEGER | Purchase ID (primary key, unique) |
| `learner_id` | INTEGER | Learner who bought the plan; NULL for gift-code redemptions that are not linked to a learner account |
| `plan` | TEXT | `'Monthly'` / `'Annual'` / `'Lifetime'` / `'Booster Pack'` |
| `purchased_at` | DATE | Purchase date |
| `amount` | NUMERIC(10,2) | Amount charged in USD; `0.00` for free promo codes, negative for chargebacks |
| `payment_status` | TEXT | `'paid'` / `'refunded'` / `'failed'` |

## Requirements

- **Cleaning** - a **valid purchase** has `payment_status = 'paid'`, a non-NULL `learner_id` and `amount > 0`. Ignore every other row everywhere in this problem. This includes the snapshot date: it is based on valid purchases only.
- `snapshot_date` = the **latest valid purchase date + 1 day** (do not use `CURRENT_DATE`).
- `recency_days` = `snapshot_date` minus the learner's latest valid purchase date (in days, so always >= 1).
- `frequency` = number of distinct valid purchases (`purchase_id`) of the learner. Two purchases on the same day count as 2.
- `monetary` = total `amount` of the learner's valid purchases.
- Output one row per learner with at least one valid purchase.
- Useful PostgreSQL facts: `date + 1` adds one day to a DATE; `date_a - date_b` returns the number of days as an INTEGER.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `learner_id` | Learner ID |
| 2 | `recency_days` | INTEGER days (lower is better) |
| 3 | `frequency` | Number of valid purchases |
| 4 | `monetary` | Total valid amount in USD |

**Sorting:** Not required (rows can be in any order).

## Example output on the sample data (10/10 rows)

| learner_id | recency_days | frequency | monetary |
|---|---|---|---|
| 1001 | 1 | 4 | 51.96 |
| 1002 | 81 | 3 | 72.97 |
| 1003 | 78 | 2 | 25.98 |
| 1004 | 18 | 2 | 94.98 |
| 1005 | 83 | 1 | 9.99 |
| 1006 | 50 | 2 | 253.99 |
| 1007 | 7 | 2 | 25.98 |
| 1008 | 27 | 2 | 20.98 |
| 1009 | 11 | 1 | 12.99 |
| 1010 | 13 | 1 | 89.99 |

## Notes

- Only `SELECT` / `WITH` statements are allowed (one statement).
- Your query is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
