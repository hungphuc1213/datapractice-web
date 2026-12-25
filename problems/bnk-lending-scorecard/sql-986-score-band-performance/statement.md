# Does the Credit Score Work?

> Course: **Banking & Fintech Analytics** · Topic: **Lending Decisions & Scorecards** · Difficulty: **hard** · Dialect: **PostgreSQL**

## Context

You are a Data Analyst at **Sen Bank**, a (fictional) retail bank. The risk team approves loans with a credit score. A good score separates borrowers: the higher the band, the lower the bad rate. Prepare the monitoring table.

## Data

**`applications`**

| Column | Type | Description |
|---|---|---|
| `app_id` | INTEGER | loan application |
| `score` | INTEGER | credit score |
| `decision` | TEXT | 'approved' or 'rejected' |

**`loan_performance`**

| Column | Type | Description |
|---|---|---|
| `app_id` | INTEGER | approved application |
| `months_on_book` | INTEGER | months since disbursement |
| `max_dpd` | INTEGER | worst days past due in the first 12 months |

## Requirements

- `score_band`: `A 700+`, `B 650-699`, `C 600-649`, `D 550-599`, `E below 550`.
- `approval_rate_pct` = approved / all applications × 100, 2 decimals.
- `mature_loans` = approved loans with at least **12** months on book. Younger loans have not had time to go bad.
- `bad_rate_pct` = mature loans with `max_dpd` ≥ 90 / `mature_loans` × 100, 2 decimals, NULL without mature loans.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `score_band` | score band |
| 2 | `applications` | applications |
| 3 | `approval_rate_pct` | approval rate |
| 4 | `mature_loans` | loans old enough to judge |
| 5 | `bad_rate_pct` | bad rate |

**Sorting:** By `score_band` A→Z.

## Example output on the sample data (5/5 rows)

| score_band | applications | approval_rate_pct | mature_loans | bad_rate_pct |
|---|---|---|---|---|
| A 700+ | 15 | 80 | 11 | 9.09 |
| B 650-699 | 18 | 72.22 | 10 | 40 |
| C 600-649 | 10 | 70 | 6 | 33.33 |
| D 550-599 | 11 | 63.64 | 3 | 66.67 |
| E below 550 | 9 | 22.22 | 2 | 0 |

## Notes

- Only `SELECT` / `WITH` statements are allowed (one statement).
- Your query is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
