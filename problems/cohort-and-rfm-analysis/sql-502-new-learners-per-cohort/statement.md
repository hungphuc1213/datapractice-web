# New Paying Learners per Cohort Month

> Topic: **Cohort & RFM Analysis** · Difficulty: **easy** · Dialect: **PostgreSQL**

## Context

You are a Data Analyst at Fluentio, a language-learning mobile app. The `purchases` table logs every plan purchase attempt: Monthly and Annual subscriptions, Lifetime access and one-off Booster Packs. It also contains failed and refunded payments, gift-code redemptions without a learner, free promo codes recorded with amount `0.00` and chargebacks recorded as negative amounts. The Growth team wants the **cohort size** of every acquisition cohort: how many new learners made their first real paid purchase in each month.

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
- A learner's `cohort_month` is the month (`'YYYY-MM'`) of their **first valid purchase**.
- `new_learners` = number of learners whose `cohort_month` is that month. Each learner is counted **once**, in exactly one cohort, no matter how many purchases they made later.
- Only output months that have at least one new learner.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `cohort_month` | TEXT `'YYYY-MM'` |
| 2 | `new_learners` | Number of learners acquired in that month |

**Sorting:** `cohort_month` ascending.

## Example output on the sample data (5/5 rows)

| cohort_month | new_learners |
|---|---|
| 2025-10 | 2 |
| 2025-11 | 3 |
| 2025-12 | 2 |
| 2026-01 | 1 |
| 2026-02 | 2 |

## Notes

- Only `SELECT` / `WITH` statements are allowed (one statement).
- Your query is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
