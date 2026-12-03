# Success Rate without Test and Retry Noise

> Course: **KPI Metrics** · Topic: **Defining Metrics Precisely** · Difficulty: **medium** · Dialect: **PostgreSQL**

## Context

You are a Data Analyst at ZipPay, a fictional e-wallet. The payments team reports the success rate of each merchant integration every day.

## Data

**`payment_attempts`**

| Column | Type | Description |
|---|---|---|
| `attempt_id` | INTEGER | attempt id |
| `request_id` | TEXT | payment request; a retry reuses the same id |
| `merchant` | TEXT | merchant |
| `status` | TEXT | 'success' or 'failed' |
| `is_test` | BOOLEAN | internal test transaction |

## Requirements

- Exclude test transactions.
- Count **payment requests**, not attempts: a request is successful if any of its attempts succeeded.
- Per merchant: `requests`, `successful`, `success_rate` = successful / requests × 100 (2 decimals).

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `merchant` | merchant |
| 2 | `requests` | payment requests |
| 3 | `successful` | successful requests |
| 4 | `success_rate` | % successful |

**Sorting:** By `merchant` A→Z.

## Example output on the sample data (3/3 rows)

| merchant | requests | successful | success_rate |
|---|---|---|---|
| BookHub | 9 | 9 | 100 |
| CoffeeKing | 6 | 4 | 66.67 |
| GoRide | 6 | 4 | 66.67 |

## Notes

- Only `SELECT` / `WITH` statements are allowed (one statement).
- Your query is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
