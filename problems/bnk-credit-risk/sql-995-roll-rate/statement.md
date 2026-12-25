# Roll Rate Between Buckets

> Course: **Banking & Fintech Analytics** · Topic: **Credit Risk & Loan Quality** · Difficulty: **hard** · Dialect: **PostgreSQL**

## Context

You are a Data Analyst at **Sen Bank**, a (fictional) retail bank. The collection team wants an early warning: which share of each bucket gets worse during the following month?

## Data

**`loan_status`**

| Column | Type | Description |
|---|---|---|
| `loan_id` | INTEGER | loan |
| `month_end` | DATE | month end; consecutive until the loan is closed |
| `dpd` | INTEGER | days past due |
| `outstanding` | BIGINT | outstanding (VND) |

## Requirements

- Buckets: `0 current` (0), `1 1-30`, `2 31-60`, `3 61-90`. Loans above 90 days cannot roll further: leave them out.
- Keep only the loan-months that have a **next month** in the data.
- `rolled_balance` = outstanding of the loans in a worse bucket next month (0 when none). `roll_rate_pct` = `rolled_balance` / `balance` × 100, 2 decimals, on the balance of the **starting** month.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `bucket` | starting bucket |
| 2 | `balance` | outstanding observed |
| 3 | `rolled_balance` | outstanding that got worse |
| 4 | `roll_rate_pct` | roll rate |

**Sorting:** By `bucket` ascending.

## Example output on the sample data (4/4 rows)

| bucket | balance | rolled_balance | roll_rate_pct |
|---|---|---|---|
| 0 current | 1198000000 | 223000000 | 18.61 |
| 1 1-30 | 872000000 | 180000000 | 20.64 |
| 2 31-60 | 742000000 | 244000000 | 32.88 |
| 3 61-90 | 392000000 | 66000000 | 16.84 |

## Notes

- Only `SELECT` / `WITH` statements are allowed (one statement).
- Your query is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
