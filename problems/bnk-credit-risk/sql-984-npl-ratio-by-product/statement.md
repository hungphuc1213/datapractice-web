# NPL Ratio with the Customer Rule

> Course: **Banking & Fintech Analytics** · Topic: **Credit Risk & Loan Quality** · Difficulty: **hard** · Dialect: **PostgreSQL**

## Context

You are a Data Analyst at **Sen Bank**, a (fictional) retail bank. A loan becomes non-performing (NPL) when it is more than 90 days past due. Sen Bank also applies a customer rule: when one loan of a customer is non-performing, **all** loans of that customer are.

## Data

**`loans`**

| Column | Type | Description |
|---|---|---|
| `loan_id` | INTEGER | loan |
| `customer_id` | INTEGER | borrower |
| `product` | TEXT | loan product |
| `outstanding` | BIGINT | principal still owed (VND) |
| `days_past_due` | INTEGER | days past due today |

## Requirements

- A loan is non-performing when **any** loan of the same customer has `days_past_due` **greater than 90** (exactly 90 is not).
- `npl_outstanding` = principal of the non-performing loans.
- `npl_ratio_pct` = `npl_outstanding` / `outstanding` × 100, on **money**, not on number of loans, 2 decimals.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `product` | loan product |
| 2 | `outstanding` | total principal |
| 3 | `npl_outstanding` | non-performing principal |
| 4 | `npl_ratio_pct` | NPL ratio |

**Sorting:** By `npl_ratio_pct` descending, then `product` A→Z.

## Example output on the sample data (3/3 rows)

| product | outstanding | npl_outstanding | npl_ratio_pct |
|---|---|---|---|
| Consumer loan | 2291000000 | 654000000 | 28.55 |
| Credit card | 2467000000 | 679000000 | 27.52 |
| Mortgage | 2048000000 | 111000000 | 5.42 |

## Notes

- Only `SELECT` / `WITH` statements are allowed (one statement).
- Your query is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
