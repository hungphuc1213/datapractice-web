# CTR, CPA and ROAS by Channel

> Course: **KPI Metrics** · Topic: **KPIs by Business Model** · Difficulty: **medium** · Dialect: **PostgreSQL**

## Context

You are a Data Analyst at AdSpark, a fictional performance-marketing agency. The client wants to know which channel delivers the cheapest conversions and the best return on ad spend.

## Data

**`ad_daily`**

| Column | Type | Description |
|---|---|---|
| `day` | DATE | day |
| `channel` | TEXT | ad channel |
| `impressions` | INTEGER | ad impressions |
| `clicks` | INTEGER | clicks |
| `spend` | INTEGER | ad spend (VND) |
| `conversions` | INTEGER | purchases attributed |
| `revenue` | INTEGER | revenue of those purchases (VND) |

## Requirements

- One row per channel over the whole period.
- `ctr` = clicks / impressions × 100, 2 decimals, computed on the **totals** (not an average of daily CTRs).
- `cpa` = spend / conversions, 0 decimals; NULL for a channel without conversions.
- `roas` = revenue / spend, 2 decimals.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `channel` | channel |
| 2 | `spend` | total spend |
| 3 | `ctr` | click-through rate (%) |
| 4 | `cpa` | cost per acquisition |
| 5 | `roas` | revenue per đồng spent |

**Sorting:** By `roas` descending, then `channel` A→Z.

## Example output on the sample data (3/3 rows)

| channel | spend | ctr | cpa | roas |
|---|---|---|---|---|
| TikTok | 10300000 | 1.37 | 28771 | 16.22 |
| Facebook | 10500000 | 2.08 | 58333 | 6.91 |
| Google | 15900000 | 1.53 | 95210 | 4.73 |

## Notes

- Only `SELECT` / `WITH` statements are allowed (one statement).
- Your query is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
