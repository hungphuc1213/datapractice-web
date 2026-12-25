# How Old Is the Unpaid Money?

> Course: **Healthcare Analytics** · Topic: **Insurance Claims and Revenue** · Difficulty: **medium** · Dialect: **PostgreSQL**

## Context

You are a Data Analyst at **Lam Giang Hospital**, a (fictional) general hospital. The hospital earned the money months ago and still waits for part of it. An ageing report shows which payer is slow. Some invoices are paid in several parts.

## Data

**`invoices`**

| Column | Type | Description |
|---|---|---|
| `invoice_id` | INTEGER | invoice |
| `payer` | TEXT | who has to pay |
| `sent_on` | DATE | day the invoice was sent |
| `amount` | INTEGER | invoice amount (thousand VND) |

**`payments`**

| Column | Type | Description |
|---|---|---|
| `payment_id` | INTEGER | payment |
| `invoice_id` | INTEGER | invoice |
| `paid_on` | DATE | day of the payment |
| `amount` | INTEGER | amount paid (thousand VND) |

## Requirements

- As of 2026-06-30. Open amount = invoice amount − all payments. Ignore invoices that are fully paid.
- Age = days since the invoice was sent. Buckets: 0–30, 31–60, 61–90 and over 90 days, 0 when empty.
- `over_90_pct` = open amount over 90 days / total open amount × 100, 1 decimal.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `payer` | payer |
| 2 | `open_amount` | open amount |
| 3 | `days_0_30` | up to 30 days |
| 4 | `days_31_60` | 31 to 60 days |
| 5 | `days_61_90` | 61 to 90 days |
| 6 | `days_over_90` | over 90 days |
| 7 | `over_90_pct` | share over 90 days |

**Sorting:** By `payer` A→Z.

## Example output on the sample data (3/3 rows)

| payer | open_amount | days_0_30 | days_31_60 | days_61_90 | days_over_90 | over_90_pct |
|---|---|---|---|---|---|---|
| Patient | 79650 | 30900 | 24300 | 0 | 24450 | 30.7 |
| Private insurer | 89200 | 8200 | 34000 | 30200 | 16800 | 18.8 |
| Public fund | 109150 | 47400 | 9750 | 13050 | 38950 | 35.7 |

## Notes

- Only `SELECT` / `WITH` statements are allowed (one statement).
- Your query is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
