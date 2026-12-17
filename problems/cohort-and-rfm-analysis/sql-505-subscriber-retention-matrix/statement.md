# Cohort Retention Matrix of Paying Learners (Month 0-3)

> Topic: **Cohort & RFM Analysis** · Difficulty: **medium** · Dialect: **PostgreSQL**

## Context

You are a Data Analyst at Fluentio, a language-learning mobile app. The `purchases` table logs every plan purchase attempt: Monthly and Annual subscriptions, Lifetime access and one-off Booster Packs. It also contains failed and refunded payments, gift-code redemptions without a learner, free promo codes recorded with amount `0.00` and chargebacks recorded as negative amounts. Management wants the classic **cohort table**: one row per acquisition cohort and one column per month number, each cell showing the share of the cohort that paid again in that month.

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
- `cohort_month` = month (`'YYYY-MM'`) of the learner's first valid purchase. `cohort_size` = number of learners in the cohort.
- A learner is **active in month N** if they have at least one valid purchase in the calendar month that is N months after their cohort month (`month_number = (year diff) * 12 + (month diff)`, so 2025-12 -> 2026-01 is month 1).
- Retention of month N = `active learners in month N / cohort_size * 100`, i.e. `ROUND(active_N * 100.0 / cohort_size, 2)`. Month 0 is therefore always `100.00`.
- Output columns for N = 0, 1, 2, 3 only (activity in month 4 or later is ignored). If no learner of the cohort was active in month N (including months after the end of the data), the value is `0.00` - **not** NULL.
- One row per cohort.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `cohort_month` | TEXT `'YYYY-MM'` |
| 2 | `cohort_size` | Number of learners in the cohort |
| 3 | `m0_pct` | Retention % in month 0 (always 100.00) |
| 4 | `m1_pct` | Retention % in month 1, 2 decimals |
| 5 | `m2_pct` | Retention % in month 2, 2 decimals |
| 6 | `m3_pct` | Retention % in month 3, 2 decimals |

**Sorting:** `cohort_month` ascending.

## Example output on the sample data (5/5 rows)

| cohort_month | cohort_size | m0_pct | m1_pct | m2_pct | m3_pct |
|---|---|---|---|---|---|
| 2025-10 | 2 | 100.00 | 50.00 | 50.00 | 50.00 |
| 2025-11 | 3 | 100.00 | 33.33 | 0.00 | 33.33 |
| 2025-12 | 2 | 100.00 | 50.00 | 50.00 | 0.00 |
| 2026-01 | 1 | 100.00 | 0.00 | 0.00 | 0.00 |
| 2026-02 | 2 | 100.00 | 0.00 | 0.00 | 0.00 |

## Notes

- Only `SELECT` / `WITH` statements are allowed (one statement).
- Your query is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
