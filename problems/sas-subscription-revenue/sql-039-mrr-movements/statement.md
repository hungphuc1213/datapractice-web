# Where Did the MRR Come From?

> Course: **SaaS & Product Analytics** · Topic: **Subscription Revenue & MRR** · Difficulty: **hard** · Dialect: **PostgreSQL**

## Context

You are a Product Analyst at **Nodara**, a (fictional) project-management app sold by subscription. MRR went up a little. Behind the same net number there can be a healthy month or a month in which many customers left. Split every monthly change into its five movements.

## Data

**`account_mrr`**

| Column | Type | Description |
|---|---|---|
| `month` | DATE | first day of the month |
| `account` | TEXT | customer account |
| `mrr` | INTEGER | MRR in that month (thousand VND); there is no row when the account does not pay |

## Requirements

- One row for each month from February to June 2026, compared with the month before. Show 0 when a movement did not happen.
- `new_mrr`: the account pays for the **first time ever**. `reactivation_mrr`: it paid earlier, not in the month before, and pays again.
- `expansion_mrr` / `contraction_mrr`: it paid in both months and the amount rose / fell. `churned_mrr`: it paid the month before and does not pay now. All of them are positive numbers.
- `net_new_mrr` = new + reactivation + expansion − contraction − churned.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `month` | month |
| 2 | `new_mrr` | from first-time customers |
| 3 | `reactivation_mrr` | from returning customers |
| 4 | `expansion_mrr` | increase of existing customers |
| 5 | `contraction_mrr` | decrease of existing customers |
| 6 | `churned_mrr` | MRR of customers who left |
| 7 | `net_new_mrr` | net change |

**Sorting:** By `month`.

## Example output on the sample data (5/5 rows)

| month | new_mrr | reactivation_mrr | expansion_mrr | contraction_mrr | churned_mrr | net_new_mrr |
|---|---|---|---|---|---|---|
| 2026-02-01 | 2500 | 0 | 500 | 4500 | 6600 | -8100 |
| 2026-03-01 | 7700 | 3500 | 4100 | 1900 | 0 | 13400 |
| 2026-04-01 | 7800 | 0 | 2600 | 1900 | 8400 | 100 |
| 2026-05-01 | 11500 | 3600 | 1400 | 2200 | 0 | 14300 |
| 2026-06-01 | 5400 | 3000 | 8800 | 300 | 4800 | 12100 |

## Notes

- Only `SELECT` / `WITH` statements are allowed (one statement).
- Your query is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
