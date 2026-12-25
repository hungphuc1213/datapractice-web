# A Velocity Rule for Card Fraud

> Course: **Banking & Fintech Analytics** · Topic: **Payments & Fraud** · Difficulty: **hard** · Dialect: **PostgreSQL**

## Context

You are a Data Analyst at **Sen Bank**, a (fictional) retail bank. Fraudsters test a stolen card with many small payments in a few minutes. The fraud team wants a velocity rule: too many attempts on one card in a short time.

## Data

**`card_payments`**

| Column | Type | Description |
|---|---|---|
| `payment_id` | INTEGER | payment attempt |
| `card_id` | INTEGER | card |
| `paid_at` | TIMESTAMP | time of the attempt (unique per card) |
| `amount` | INTEGER | amount (VND) |
| `status` | TEXT | 'approved' or 'declined' |

## Requirements

- For each payment, count the attempts of the **same card** in the 10 minutes before it, itself included (exactly 10 minutes counts).
- A payment is **flagged** when that count is **4 or more**. Declined attempts count too: they are part of the attack.
- Return only cards with at least one flagged payment. `flagged_amount` = amount of the flagged payments.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `card_id` | card |
| 2 | `flagged_payments` | payments flagged |
| 3 | `first_flagged_at` | first alert |
| 4 | `flagged_amount` | amount flagged (VND) |

**Sorting:** By `flagged_payments` descending, then `card_id` ascending.

## Example output on the sample data (5/5 rows)

| card_id | flagged_payments | first_flagged_at | flagged_amount |
|---|---|---|---|
| 101 | 6 | 2026-05-04 10:42:32 | 2360000 |
| 106 | 6 | 2026-05-04 11:19:22 | 2460000 |
| 105 | 5 | 2026-05-04 09:02:13 | 1780000 |
| 102 | 3 | 2026-05-04 10:55:33 | 1540000 |
| 103 | 1 | 2026-05-04 12:25:52 | 810000 |

## Notes

- Only `SELECT` / `WITH` statements are allowed (one statement).
- Your query is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
