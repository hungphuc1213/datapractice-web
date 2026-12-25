# The Last Day Is Missing

> Course: **AI for Data Analyst** · Topic: **AI-assisted SQL** · Difficulty: **medium** · Dialect: **PostgreSQL**

## Context

Finance closes the month at Kite Commerce with a payment report. The total from the draft is lower than the bank statement every month, and the gap is always about one day of sales.

You were in a hurry and sent the AI assistant one sentence:

```prompt-bad
Total payments per method for the reporting period.
```

The query it wrote is already in the editor. It runs without an error, but **the result is not right yet**. Find the mistake and repair it. You do not have to start again from zero.

## Data

**`payments`**

| Column | Type | Description |
|---|---|---|
| `payment_id` | INTEGER | payment |
| `paid_at` | TIMESTAMP | date and time of payment |
| `method` | TEXT | payment method |
| `amount` | INTEGER | amount (VND) |

**`report_period`**

| Column | Type | Description |
|---|---|---|
| `start_date` | DATE | first day of the period (one row) |
| `end_date` | DATE | last day of the period, included |

## Requirements

- Include every payment from the start of `start_date` to the end of `end_date`, at any time of day.
- A payment at 00:00:00 on the day after `end_date` is **not** in the period.
- Per `method`: `payments`, `amount` (total) and `share` = % of the total amount (2 decimals).

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `method` | payment method |
| 2 | `payments` | number of payments |
| 3 | `amount` | total amount |
| 4 | `share` | % of the total |

**Sorting:** By `amount` descending, then `method` A→Z.

## Example output on the sample data (3/3 rows)

| method | payments | amount | share |
|---|---|---|---|
| Card | 8 | 3910000 | 36.2 |
| Cash | 11 | 3460000 | 32.04 |
| E-wallet | 8 | 3430000 | 31.76 |

## Need a hint?

> [!HINT] Hint 1
>
> `end_date` is a DATE, so in a comparison it means 00:00 on that day. Does a payment made at 15:00 on the last day pass the `BETWEEN`?

> [!HINT] Hint 2 (close to the answer)
>
> Replace `BETWEEN` with two conditions: `>=` the first day and `<` the day after the last day. In PostgreSQL, a DATE plus 1 is the next day.

## Notes

- Only `SELECT` / `WITH` statements are allowed (one statement).
- Your query is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
