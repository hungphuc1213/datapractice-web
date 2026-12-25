# MRR on 30 June

> Course: **SaaS & Product Analytics** · Topic: **Subscription Revenue & MRR** · Difficulty: **easy** · Dialect: **PostgreSQL**

## Context

You are a Product Analyst at **Nodara**, a (fictional) project-management app sold by subscription. The board asks one question every month: how much recurring revenue do we have today? Some customers pay monthly, others pay a whole year in advance.

## Data

**`subscriptions`**

| Column | Type | Description |
|---|---|---|
| `sub_id` | INTEGER | subscription |
| `account` | TEXT | customer account (one subscription each) |
| `plan` | TEXT | 'Starter', 'Team' or 'Business' |
| `billing` | TEXT | 'monthly' or 'yearly' |
| `seats` | INTEGER | seats paid for |
| `price_per_seat` | INTEGER | price per seat for one billing period (VND) |
| `start_date` | DATE | first day |
| `end_date` | DATE | first day without access, NULL when no end is known |

## Requirements

- Count subscriptions that are active on **2026-06-30**: started on or before that day, and `end_date` is empty or **after** it.
- MRR of a yearly subscription = seats × price / 12.
- `arpa` = MRR / accounts. `mrr` and `arpa` with 0 decimals.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `plan` | plan |
| 2 | `accounts` | active accounts |
| 3 | `mrr` | monthly recurring revenue (VND) |
| 4 | `arpa` | average MRR per account (VND) |

**Sorting:** By `plan` A→Z.

## Example output on the sample data (3/3 rows)

| plan | accounts | mrr | arpa |
|---|---|---|---|
| Business | 5 | 28280000 | 5656000 |
| Starter | 11 | 14660000 | 1332727 |
| Team | 11 | 16100000 | 1463636 |

## Notes

- Only `SELECT` / `WITH` statements are allowed (one statement).
- Your query is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
