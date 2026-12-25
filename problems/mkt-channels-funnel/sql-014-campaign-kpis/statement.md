# Campaign KPIs in One Table

> Course: **Marketing & Growth Analytics** · Topic: **Channels & Funnel** · Difficulty: **easy** · Dialect: **PostgreSQL**

## Context

You are a Data Analyst at **Mira Beauty**, a (fictional) online cosmetics shop. Four campaigns ran in June. The team wants one row per campaign with the metrics everybody discusses in the weekly meeting.

## Data

**`ad_days`**

| Column | Type | Description |
|---|---|---|
| `day` | DATE | day |
| `campaign` | TEXT | campaign |
| `impressions` | INTEGER | times the ad was shown |
| `clicks` | INTEGER | clicks |
| `spend` | INTEGER | advertising cost (VND) |
| `orders` | INTEGER | orders |
| `revenue` | INTEGER | revenue (VND) |

## Requirements

- `ctr_pct` = clicks / impressions × 100 and `cvr_pct` = orders / clicks × 100, both from the **totals** of the campaign, 2 decimals.
- `cpa` = spend / orders, 0 decimals. NULL when the campaign has no order.
- `roas` = revenue / spend, 2 decimals.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `campaign` | campaign |
| 2 | `spend` | total cost |
| 3 | `ctr_pct` | click-through rate |
| 4 | `cvr_pct` | conversion rate |
| 5 | `cpa` | cost per order |
| 6 | `roas` | revenue per VND spent |

**Sorting:** By `campaign` A→Z.

## Example output on the sample data (4/4 rows)

| campaign | spend | ctr_pct | cvr_pct | cpa | roas |
|---|---|---|---|---|---|
| Banner | 7250000 | 0.28 | 0 | NULL | 0 |
| Influencer | 10850000 | 1.35 | 1.04 | 241111 | 1.78 |
| Search | 7500000 | 5.58 | 2.48 | 21368 | 20.07 |
| Video | 10750000 | 2.94 | 0.46 | 219388 | 2.11 |

## Notes

- Only `SELECT` / `WITH` statements are allowed (one statement).
- Your query is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
