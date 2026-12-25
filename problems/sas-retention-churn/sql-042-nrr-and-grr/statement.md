# Net and Gross Revenue Retention

> Course: **SaaS & Product Analytics** · Topic: **Retention & Churn** · Difficulty: **medium** · Dialect: **PostgreSQL**

## Context

You are a Product Analyst at **Nodara**, a (fictional) project-management app sold by subscription. An investor asks: if you stopped selling to new customers today, would revenue grow or shrink? Answer with the customers of one year ago.

## Data

**`account_mrr`**

| Column | Type | Description |
|---|---|---|
| `month` | DATE | 2025-06-01 or 2026-06-01 |
| `account` | TEXT | customer account |
| `segment` | TEXT | customer segment |
| `mrr` | INTEGER | MRR in that month (thousand VND); no row when the account does not pay |

## Requirements

- Base group: accounts with MRR in June 2025. Accounts that joined later do **not** count.
- `logo_retention_pct` = accounts of the group that still pay in June 2026 / accounts of the group × 100.
- `nrr_pct` = MRR of the group in June 2026 / its MRR in June 2025 × 100.
- `grr_pct`: the same, but each account counts at most its MRR of June 2025. All rates with 1 decimal.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `segment` | segment |
| 2 | `accounts` | accounts in the base group |
| 3 | `logo_retention_pct` | customers kept |
| 4 | `grr_pct` | gross revenue retention |
| 5 | `nrr_pct` | net revenue retention |

**Sorting:** By `segment` A→Z.

## Example output on the sample data (3/3 rows)

| segment | accounts | logo_retention_pct | grr_pct | nrr_pct |
|---|---|---|---|---|
| Enterprise | 6 | 66.7 | 80.1 | 90.3 |
| Mid-market | 6 | 66.7 | 58 | 66.2 |
| Small business | 20 | 60 | 59.2 | 71.2 |

## Notes

- Only `SELECT` / `WITH` statements are allowed (one statement).
- Your query is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
