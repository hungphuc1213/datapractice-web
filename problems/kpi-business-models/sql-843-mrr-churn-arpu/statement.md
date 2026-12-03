# MRR, Churn Rate and ARPU

> Course: **KPI Metrics** · Topic: **KPIs by Business Model** · Difficulty: **medium** · Dialect: **PostgreSQL**

## Context

You are a Data Analyst at FitBee, a fictional fitness app sold as a monthly subscription. Finance tracks recurring revenue and churn every month.

## Data

**`subscriptions`**

| Column | Type | Description |
|---|---|---|
| `sub_id` | INTEGER | subscription id |
| `user_id` | TEXT | subscriber |
| `monthly_price` | INTEGER | price per month (VND) |
| `start_date` | DATE | first active day |
| `end_date` | DATE | cancellation date: the first day it is no longer active; NULL = still active |

**`months`**

| Column | Type | Description |
|---|---|---|
| `month_start` | DATE | first day of a reporting month |

## Requirements

- A subscription is **active on day x** when `start_date <= x` and (`end_date` is NULL or `end_date > x`).
- For every month in `months`: `active_subs` = subscriptions active on `month_start`; `mrr` = sum of their `monthly_price`.
- `churned` = subscriptions active on `month_start` whose `end_date` falls inside that month (before the next month start).
- `churn_rate` = churned / active_subs × 100 (2 decimals); `arpu` = mrr / active_subs (0 decimals).

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `month_start` | month |
| 2 | `active_subs` | subscriptions active at the start |
| 3 | `mrr` | monthly recurring revenue |
| 4 | `churned` | subscriptions cancelled during the month |
| 5 | `churn_rate` | % of starting subscriptions that churned |
| 6 | `arpu` | average revenue per active subscription |

**Sorting:** By `month_start` ascending.

## Example output on the sample data (4/4 rows)

| month_start | active_subs | mrr | churned | churn_rate | arpu |
|---|---|---|---|---|---|
| 2026-01-01 | 4 | 696000 | 1 | 25 | 174000 |
| 2026-02-01 | 9 | 1591000 | 0 | 0 | 176778 |
| 2026-03-01 | 12 | 2288000 | 2 | 16.67 | 190667 |
| 2026-04-01 | 14 | 2336000 | 3 | 21.43 | 166857 |

## Notes

- Only `SELECT` / `WITH` statements are allowed (one statement).
- Your query is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
