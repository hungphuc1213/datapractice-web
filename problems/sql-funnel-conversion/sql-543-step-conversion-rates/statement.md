# Step and Overall Conversion

> Course: **Intermediate SQL** · Topic: **Funnel & Conversion Analysis** · Difficulty: **medium** · Dialect: **PostgreSQL**

## Context

You are a Data Analyst at Bloomly, a fictional online florist. The website logs every step a visitor takes in `events`; the funnel is `visit` → `view_product` → `add_to_cart` → `checkout` → `purchase`.

## Data

**`events`**

| Column | Type | Description |
|---|---|---|
| `user_id` | INTEGER | user |
| `event_time` | TIMESTAMP | time of the event |
| `event` | TEXT | 'visit', 'view_product', 'add_to_cart', 'checkout' or 'purchase' |

## Requirements

- Distinct users per step as in the funnel count (every step appears, 0 if nobody).
- `step_rate`: users / users of the **previous** step × 100, rounded to 1 decimal; NULL for step 1 (and when the previous step has 0 users).
- `overall_rate`: users / users of step 1 (`visit`) × 100, rounded to 1 decimal.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `step_no` | 1-5 |
| 2 | `step` | event |
| 3 | `users` | distinct users |
| 4 | `step_rate` | % of the previous step, 1 decimal |
| 5 | `overall_rate` | % of visitors, 1 decimal |

**Sorting:** By `step_no` ascending.

## Example output on the sample data (5/5 rows)

| step_no | step | users | step_rate | overall_rate |
|---|---|---|---|---|
| 1 | visit | 9 | NULL | 100 |
| 2 | view_product | 6 | 66.7 | 66.7 |
| 3 | add_to_cart | 5 | 83.3 | 55.6 |
| 4 | checkout | 2 | 40 | 22.2 |
| 5 | purchase | 2 | 100 | 22.2 |

## Notes

- Only `SELECT` / `WITH` statements are allowed (one statement).
- Your query is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
