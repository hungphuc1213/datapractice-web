# First Paid Month per Learner

> Topic: **Cohort & RFM Analysis** · Difficulty: **easy** · Dialect: **PostgreSQL**

## Context

You are a Data Analyst at Fluentio, a language-learning mobile app. The `purchases` table logs every plan purchase attempt: Monthly and Annual subscriptions, Lifetime access and one-off Booster Packs. It also contains failed and refunded payments, gift-code redemptions without a learner, free promo codes recorded with amount `0.00` and chargebacks recorded as negative amounts. Before building any cohort report, the Growth team needs every learner's **acquisition cohort**: the month of their first real paid purchase.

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

- **Cleaning** - a **valid purchase** has `payment_status = 'paid'`, a non-NULL `learner_id` and `amount > 0`. Ignore every other row everywhere in this problem.
- `first_paid_date` = date of the learner's **first valid purchase**. A failed or refunded payment, or a free promo code used earlier, does **not** count as the first purchase.
- `cohort_month` = the month of `first_paid_date`, formatted as `'YYYY-MM'` (e.g. `'2025-11'`).
- Output one row per learner that has at least one valid purchase (learners with only invalid rows do not appear).
- Useful PostgreSQL function: `TO_CHAR(d, 'YYYY-MM')`.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `learner_id` | Learner ID |
| 2 | `first_paid_date` | DATE of the first valid purchase |
| 3 | `cohort_month` | TEXT `'YYYY-MM'` |

**Sorting:** Not required (rows can be in any order).

## Example output on the sample data (10/10 rows)

| learner_id | first_paid_date | cohort_month |
|---|---|---|
| 1001 | 2025-10-03 | 2025-10 |
| 1002 | 2025-10-11 | 2025-10 |
| 1003 | 2025-11-05 | 2025-11 |
| 1004 | 2025-11-22 | 2025-11 |
| 1005 | 2025-11-30 | 2025-11 |
| 1006 | 2025-12-12 | 2025-12 |
| 1007 | 2025-12-28 | 2025-12 |
| 1008 | 2026-01-07 | 2026-01 |
| 1009 | 2026-02-10 | 2026-02 |
| 1010 | 2026-02-08 | 2026-02 |

## Notes

- Only `SELECT` / `WITH` statements are allowed (one statement).
- Your query is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
