# Learner RFM Code with Deterministic NTILE Scores

> Topic: **Cohort & RFM Analysis** · Difficulty: **medium** · Dialect: **PostgreSQL**

## Context

You are a Data Analyst at Fluentio, a language-learning mobile app. The `purchases` table logs every plan purchase attempt: Monthly and Annual subscriptions, Lifetime access and one-off Booster Packs. It also contains failed and refunded payments, gift-code redemptions without a learner, free promo codes recorded with amount `0.00` and chargebacks recorded as negative amounts. The CRM team turns raw RFM values into 1-5 scores and a 3-character **RFM code** such as `'545'`, then sends the list (best codes first) to the push-notification tool.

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
- Score each learner from 1 to 5 with `NTILE(5)` (5 is best). Use exactly these window orderings (the trailing columns are tie-breakers that make the result deterministic):
  - `r_score = NTILE(5) OVER (ORDER BY recency_days DESC, learner_id ASC)` (the most recent learners get 5)
  - `f_score = NTILE(5) OVER (ORDER BY frequency ASC, monetary ASC, learner_id ASC)`
  - `m_score = NTILE(5) OVER (ORDER BY monetary ASC, learner_id ASC)`
- `rfm_code` = `r_score`, `f_score` and `m_score` concatenated as TEXT, e.g. `'545'`.
- Output one row per learner with at least one valid purchase.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `learner_id` | Learner ID |
| 2 | `r_score` | 1-5 |
| 3 | `f_score` | 1-5 |
| 4 | `m_score` | 1-5 |
| 5 | `rfm_code` | TEXT, e.g. `'545'` |

**Sorting:** `rfm_code` descending, then `learner_id` ascending.

## Example output on the sample data (10/10 rows)

| learner_id | r_score | f_score | m_score | rfm_code |
|---|---|---|---|---|
| 1001 | 5 | 5 | 3 | 553 |
| 1007 | 5 | 3 | 3 | 533 |
| 1010 | 4 | 2 | 4 | 424 |
| 1009 | 4 | 1 | 1 | 411 |
| 1004 | 3 | 4 | 5 | 345 |
| 1008 | 3 | 2 | 2 | 322 |
| 1006 | 2 | 4 | 5 | 245 |
| 1003 | 2 | 3 | 2 | 232 |
| 1002 | 1 | 5 | 4 | 154 |
| 1005 | 1 | 1 | 1 | 111 |

## Notes

- Only `SELECT` / `WITH` statements are allowed (one statement).
- Your query is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
