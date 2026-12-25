# How Many Buyers Did the Campaign Really Add?

> Course: **Marketing & Growth Analytics** · Topic: **Attribution & Incrementality** · Difficulty: **easy** · Dialect: **PostgreSQL**

## Context

You are a Data Analyst at **Mira Beauty**, a (fictional) online cosmetics shop. For each campaign, a random part of the customers received nothing (the holdout). Compare both groups to see what the campaign added.

## Data

**`campaign_customers`**

| Column | Type | Description |
|---|---|---|
| `customer_id` | INTEGER | customer |
| `campaign` | TEXT | campaign |
| `grp` | TEXT | 'exposed' or 'holdout' |
| `bought` | INTEGER | 1 = bought during the campaign, 0 = did not |

## Requirements

- `reached` and `buyers` count the exposed group only.
- Both rates = buyers / customers of the group × 100, 1 decimal.
- `incremental_buyers` = reached × (exposed rate − holdout rate), using the unrounded rates, 1 decimal.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `campaign` | campaign |
| 2 | `reached` | customers reached |
| 3 | `buyers` | buyers among them |
| 4 | `exposed_rate_pct` | rate of the exposed group |
| 5 | `holdout_rate_pct` | rate of the holdout |
| 6 | `incremental_buyers` | buyers added |

**Sorting:** By `campaign` A→Z.

## Example output on the sample data (3/3 rows)

| campaign | reached | buyers | exposed_rate_pct | holdout_rate_pct | incremental_buyers |
|---|---|---|---|---|---|
| Birthday voucher | 44 | 26 | 59.1 | 35 | 10.6 |
| Free shipping | 49 | 28 | 57.1 | 32 | 12.3 |
| Win-back mail | 53 | 11 | 20.8 | 4.5 | 8.6 |

## Notes

- Only `SELECT` / `WITH` statements are allowed (one statement).
- Your query is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
