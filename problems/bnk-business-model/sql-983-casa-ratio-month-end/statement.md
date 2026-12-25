# CASA Ratio at Month End

> Course: **Banking & Fintech Analytics** · Topic: **How a Bank Makes Money** · Difficulty: **medium** · Dialect: **PostgreSQL**

## Context

You are a Data Analyst at **Sen Bank**, a (fictional) retail bank. CASA (current account, savings account) is money customers can withdraw at any time. It costs the bank very little interest, so management watches its share of total deposits every month.

## Data

**`daily_balances`**

| Column | Type | Description |
|---|---|---|
| `balance_date` | DATE | snapshot day (not every day exists) |
| `account_id` | INTEGER | account; absent after it is closed |
| `product` | TEXT | 'current', 'demand_savings' or 'term' |
| `balance` | BIGINT | balance that day (VND) |

## Requirements

- For each month use only the **last snapshot day available** in that month, the same day for all accounts.
- `casa_balance` = `current` + `demand_savings`; `total_deposits` = all products.
- `casa_ratio_pct` = `casa_balance` / `total_deposits` × 100, 2 decimals. `month` = first day of the month.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `month` | first day of the month |
| 2 | `casa_balance` | demand deposits |
| 3 | `total_deposits` | all deposits |
| 4 | `casa_ratio_pct` | CASA ratio |

**Sorting:** By `month` ascending.

## Example output on the sample data (3/3 rows)

| month | casa_balance | total_deposits | casa_ratio_pct |
|---|---|---|---|
| 2026-01-01 | 431000000 | 524000000 | 82.25 |
| 2026-02-01 | 400000000 | 474000000 | 84.39 |
| 2026-03-01 | 420000000 | 490000000 | 85.71 |

## Notes

- Only `SELECT` / `WITH` statements are allowed (one statement).
- Your query is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
