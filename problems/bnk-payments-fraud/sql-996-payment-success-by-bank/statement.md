# Payment Success Rate by Bank

> Course: **Banking & Fintech Analytics** · Topic: **Payments & Fraud** · Difficulty: **easy** · Dialect: **PostgreSQL**

## Context

You are a Data Analyst at **Sen Bank**, a (fictional) retail bank. Payments fail for two very different reasons: the customer (no money, wrong code) or the system (timeout, error). Only the second one is ours to repair.

## Data

**`payments`**

| Column | Type | Description |
|---|---|---|
| `payment_id` | INTEGER | payment attempt |
| `order_id` | INTEGER | order; can be tried several times |
| `bank` | TEXT | bank |
| `status` | TEXT | 'success' or 'failed' |
| `failure_reason` | TEXT | 'timeout', 'system_error', 'insufficient_funds', 'wrong_otp'; NULL on success |

## Requirements

- `success_rate_pct` = successful attempts / **all attempts** × 100, 2 decimals.
- `technical_fail_pct` = attempts failed with `timeout` or `system_error` / **all attempts** × 100, 2 decimals.
- `order_success_pct` = different orders with at least one success at this bank / different orders tried at this bank × 100, 2 decimals.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `bank` | bank |
| 2 | `attempts` | attempts |
| 3 | `success_rate_pct` | success per attempt |
| 4 | `technical_fail_pct` | our failures |
| 5 | `order_success_pct` | success per order |

**Sorting:** By `success_rate_pct` ascending (worst first), then `bank` A→Z.

## Example output on the sample data (3/3 rows)

| bank | attempts | success_rate_pct | technical_fail_pct | order_success_pct |
|---|---|---|---|---|
| Bank B | 27 | 59.26 | 25.93 | 66.67 |
| Bank C | 20 | 90 | 10 | 93.75 |
| Bank A | 28 | 96.43 | 3.57 | 95.24 |

## Notes

- Only `SELECT` / `WITH` statements are allowed (one statement).
- Your query is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
