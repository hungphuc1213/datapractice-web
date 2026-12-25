# The Loan Application Funnel

> Course: **Banking & Fintech Analytics** · Topic: **Lending Decisions & Scorecards** · Difficulty: **easy** · Dialect: **PostgreSQL**

## Context

You are a Data Analyst at **Sen Bank**, a (fictional) retail bank. Sales says the approval rules are too strict. Risk says customers leave after approval because the process is slow. The funnel shows who is right in each channel.

## Data

**`applications`**

| Column | Type | Description |
|---|---|---|
| `application_id` | INTEGER | application |
| `channel` | TEXT | channel |
| `applied_date` | DATE | application day |
| `decision` | TEXT | 'approved', 'rejected' or 'pending' |
| `amount` | BIGINT | amount requested (VND) |
| `disbursed_date` | DATE | day the money was paid out, NULL if not |

## Requirements

- `approval_rate_pct` = approved / **decided** applications (approved + rejected) × 100, 2 decimals. Pending files are not decided yet.
- `take_up_rate_pct` = disbursed / **approved** × 100, 2 decimals.
- `avg_days_to_cash` = average number of days from application to disbursement, 1 decimal.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `channel` | channel |
| 2 | `applications` | applications received |
| 3 | `approval_rate_pct` | approval rate |
| 4 | `take_up_rate_pct` | take-up rate |
| 5 | `avg_days_to_cash` | days to disbursement |

**Sorting:** By `channel` A→Z.

## Example output on the sample data (3/3 rows)

| channel | applications | approval_rate_pct | take_up_rate_pct | avg_days_to_cash |
|---|---|---|---|---|
| Branch | 20 | 66.67 | 90 | 5.3 |
| Mobile app | 25 | 77.78 | 85.71 | 4.3 |
| Partner | 19 | 58.33 | 71.43 | 4.6 |

## Notes

- Only `SELECT` / `WITH` statements are allowed (one statement).
- Your query is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
