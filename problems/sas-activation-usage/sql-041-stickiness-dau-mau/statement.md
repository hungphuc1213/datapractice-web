# How Often Do They Come Back? DAU / MAU

> Course: **SaaS & Product Analytics** · Topic: **Activation & Product Usage** · Difficulty: **medium** · Dialect: **PostgreSQL**

## Context

You are a Product Analyst at **Nodara**, a (fictional) project-management app sold by subscription. Monthly active users look great in every plan. The product team wants to know how much of a month a typical user really spends in the app.

## Data

**`activity`**

| Column | Type | Description |
|---|---|---|
| `user_id` | INTEGER | user |
| `plan` | TEXT | plan of the user |
| `activity_date` | DATE | day in June 2026 |
| `area` | TEXT | part of the app; one user can have several rows per day |

## Requirements

- `mau` = different users active in June.
- `avg_dau` = average number of different users per day over **all 30 days** of June, 2 decimals. A day without activity counts as 0.
- `stickiness_pct` = average DAU (unrounded) / MAU × 100, 1 decimal.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `plan` | plan |
| 2 | `mau` | monthly active users |
| 3 | `avg_dau` | average daily active users |
| 4 | `stickiness_pct` | DAU / MAU |

**Sorting:** By `stickiness_pct` from high to low, then `plan`.

## Example output on the sample data (3/3 rows)

| plan | mau | avg_dau | stickiness_pct |
|---|---|---|---|
| Business | 7 | 3.83 | 54.8 |
| Team | 13 | 5.8 | 44.6 |
| Free | 16 | 1.8 | 11.3 |

## Notes

- Only `SELECT` / `WITH` statements are allowed (one statement).
- Your query is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
