# Learner RFM Segment Summary

> Topic: **Cohort & RFM Analysis** · Difficulty: **hard** · Dialect: **PostgreSQL**

## Context

You are a Data Analyst at Fluentio, a language-learning mobile app. The `purchases` table logs every plan purchase attempt: Monthly and Annual subscriptions, Lifetime access and one-off Booster Packs. It also contains failed and refunded payments, gift-code redemptions without a learner, free promo codes recorded with amount `0.00` and chargebacks recorded as negative amounts. The CRM team maps every paying learner's RFM scores to a named **segment** and wants a one-page summary: how many learners and how much revenue each segment holds - including segments that are currently empty, so the dashboard always shows all 7 segments.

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
- Map each learner to **exactly one** segment with the rules below, checked **from top to bottom**; the first rule that matches wins (`r`, `f`, `m` = `r_score`, `f_score`, `m_score`):

  | Priority | Segment | Rule |
  |---|---|---|
  | 1 | `Champions` | `r >= 4 AND f >= 4 AND m >= 4` |
  | 2 | `Loyal Learners` | `f >= 4` |
  | 3 | `Potential Loyalist` | `r >= 4 AND f BETWEEN 2 AND 3` |
  | 4 | `New Learners` | `r >= 4 AND f = 1` |
  | 5 | `At Risk` | `r <= 2 AND f >= 3` |
  | 6 | `Lost` | `r <= 2 AND f <= 2` |
  | 7 | `Need Attention` | every other learner |

- For each of the **7 segments** output `learner_count` (number of learners) and `total_monetary` (sum of their `monetary`). A segment with no learner must still appear with `0` and `0` (not NULL).
- Segment names must be spelled exactly as in the table.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `segment` | Segment name |
| 2 | `learner_count` | Number of learners in the segment |
| 3 | `total_monetary` | Sum of `monetary` of those learners, 0 if none |

**Sorting:** `learner_count` descending, then `segment` ascending.

## Example output on the sample data (7/7 rows)

| segment | learner_count | total_monetary |
|---|---|---|
| Loyal Learners | 4 | 473.90 |
| Potential Loyalist | 2 | 115.97 |
| At Risk | 1 | 25.98 |
| Lost | 1 | 9.99 |
| Need Attention | 1 | 20.98 |
| New Learners | 1 | 12.99 |
| Champions | 0 | 0 |

## Notes

- Only `SELECT` / `WITH` statements are allowed (one statement).
- Your query is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
