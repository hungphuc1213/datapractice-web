# Months Since First Payment (Cohort Index)

> Topic: **Cohort & RFM Analysis** · Difficulty: **easy** · Dialect: **PostgreSQL**

## Context

You are a Data Analyst at Fluentio, a language-learning mobile app. The `purchases` table logs every plan purchase attempt: Monthly and Annual subscriptions, Lifetime access and one-off Booster Packs. It also contains failed and refunded payments, gift-code redemptions without a learner, free promo codes recorded with amount `0.00` and chargebacks recorded as negative amounts. To build a cohort table, every month in which a learner paid must be expressed as a **month number** relative to the learner's cohort month (month 0, month 1, ...).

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
- `cohort_month` = month of the learner's **first valid purchase**.
- An **active month** of a learner is a calendar month in which the learner has at least one valid purchase. Output **one row per (learner, active month)**, even if the learner made several purchases that month.
- `month_number` = number of **calendar months** from `cohort_month` to `activity_month`: `(activity year - cohort year) * 12 + (activity month - cohort month)`. The cohort month itself is `0`. Examples: 2025-12 -> 2026-01 is `1`; 2026-01-31 -> 2026-02-01 is `1` (calendar months, not days / 30).
- `month_number` must be an INTEGER.
- Useful PostgreSQL functions: `DATE_TRUNC('month', d)`, `EXTRACT(YEAR FROM d)`, `EXTRACT(MONTH FROM d)`, `TO_CHAR(d, 'YYYY-MM')`.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `learner_id` | Learner ID |
| 2 | `cohort_month` | TEXT `'YYYY-MM'` |
| 3 | `activity_month` | TEXT `'YYYY-MM'` |
| 4 | `month_number` | INTEGER, 0, 1, 2, ... |

**Sorting:** Not required (rows can be in any order).

## Example output on the sample data (18/18 rows)

| learner_id | cohort_month | activity_month | month_number |
|---|---|---|---|
| 1001 | 2025-10 | 2025-10 | 0 |
| 1001 | 2025-10 | 2025-11 | 1 |
| 1001 | 2025-10 | 2026-01 | 3 |
| 1001 | 2025-10 | 2026-02 | 4 |
| 1002 | 2025-10 | 2025-10 | 0 |
| 1002 | 2025-10 | 2025-12 | 2 |
| 1003 | 2025-11 | 2025-11 | 0 |
| 1003 | 2025-11 | 2025-12 | 1 |
| 1004 | 2025-11 | 2025-11 | 0 |
| 1004 | 2025-11 | 2026-02 | 3 |
| 1005 | 2025-11 | 2025-11 | 0 |
| 1006 | 2025-12 | 2025-12 | 0 |
| 1006 | 2025-12 | 2026-01 | 1 |
| 1007 | 2025-12 | 2025-12 | 0 |
| 1007 | 2025-12 | 2026-02 | 2 |
| 1008 | 2026-01 | 2026-01 | 0 |
| 1009 | 2026-02 | 2026-02 | 0 |
| 1010 | 2026-02 | 2026-02 | 0 |

## Notes

- Only `SELECT` / `WITH` statements are allowed (one statement).
- Your query is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
