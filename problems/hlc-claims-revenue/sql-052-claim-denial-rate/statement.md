# Which Insurer Refuses to Pay?

> Course: **Healthcare Analytics** · Topic: **Insurance Claims and Revenue** · Difficulty: **easy** · Dialect: **PostgreSQL**

## Context

You are a Data Analyst at **Lam Giang Hospital**, a (fictional) general hospital. The hospital treats first and sends the bill to the insurer afterwards. Finance wants the denial rate by number of claims and by value.

## Data

**`claims`**

| Column | Type | Description |
|---|---|---|
| `claim_id` | INTEGER | claim |
| `insurer` | TEXT | insurer |
| `amount` | INTEGER | amount claimed (thousand VND) |
| `status` | TEXT | 'paid', 'denied' or 'pending' |
| `denial_reason` | TEXT | reason, NULL unless denied |

## Requirements

- A claim is decided when it is paid or denied. Pending claims are not in the rates.
- `denial_pct` = denied / decided claims × 100. `denied_value_pct` = denied amount / decided amount × 100. Both with 1 decimal.
- `pending_amount` = amount still waiting for a decision.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `insurer` | insurer |
| 2 | `decided` | claims with a decision |
| 3 | `denied` | denied claims |
| 4 | `denial_pct` | denial rate by number |
| 5 | `denied_value_pct` | denial rate by value |
| 6 | `pending_amount` | amount without a decision |

**Sorting:** By `insurer` A→Z.

## Example output on the sample data (3/3 rows)

| insurer | decided | denied | denial_pct | denied_value_pct | pending_amount |
|---|---|---|---|---|---|
| Alpha Care | 21 | 5 | 23.8 | 17.7 | 60600 |
| Beta Life | 15 | 6 | 40 | 29.3 | 20900 |
| Public fund | 37 | 7 | 18.9 | 23.8 | 67100 |

## Notes

- Only `SELECT` / `WITH` statements are allowed (one statement).
- Your query is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
