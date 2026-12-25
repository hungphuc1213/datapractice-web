# Retry or Return?

> Course: **Supply Chain & Logistics Analytics** · Topic: **Transport Cost & COD** · Difficulty: **medium** · Dialect: **PostgreSQL**

## Context

You are a Data Analyst at **Vela Express**, a (fictional) logistics company. A parcel gets at most 3 delivery attempts, then it goes back to the seller. Each morning the hub needs three piles: delivered, to try again, to send back.

## Data

**`attempts`**

| Column | Type | Description |
|---|---|---|
| `attempt_id` | INTEGER | attempt |
| `parcel_id` | INTEGER | parcel |
| `hub` | TEXT | hub |
| `attempt_no` | INTEGER | 1, 2 or 3 |
| `outcome` | TEXT | 'delivered' or 'failed' |
| `fail_reason` | TEXT | reason, NULL when delivered |

## Requirements

- The status of a parcel is the outcome of its **last** attempt.
- `to_return` = last attempt failed and it was attempt 3; `to_retry` = last attempt failed before attempt 3.
- `attempts_per_parcel` = attempts / parcels, 2 decimals.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `hub` | hub |
| 2 | `parcels` | parcels |
| 3 | `delivered` | delivered |
| 4 | `to_return` | send back |
| 5 | `to_retry` | try again |
| 6 | `attempts_per_parcel` | attempts per parcel |

**Sorting:** By `hub` A→Z.

## Example output on the sample data (3/3 rows)

| hub | parcels | delivered | to_return | to_retry | attempts_per_parcel |
|---|---|---|---|---|---|
| Da Nang | 12 | 10 | 0 | 2 | 1.42 |
| Ha Noi | 13 | 12 | 0 | 1 | 1.38 |
| Ho Chi Minh | 10 | 10 | 0 | 0 | 1.4 |

## Notes

- Only `SELECT` / `WITH` statements are allowed (one statement).
- Your query is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
