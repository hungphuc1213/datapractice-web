# Funnel Drop-off Report

> Course: **Intermediate SQL** · Topic: **Funnel & Conversion Analysis** · Difficulty: **hard** · Dialect: **PostgreSQL**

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

- For steps 1-4 (visit … checkout): `users` = distinct users with that event, `reached_next` = those of them who also logged the **next** step (any time), `dropped` = users − reached_next, `drop_rate` = dropped / users × 100, rounded to 1 decimal (NULL when users = 0).
- `biggest_drop`: `'yes'` on the step(s) with the highest drop_rate, otherwise `'no'`.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `step_no` | 1-4 |
| 2 | `step` | event |
| 3 | `users` | distinct users |
| 4 | `reached_next` | also reached the next step |
| 5 | `dropped` | users − reached_next |
| 6 | `drop_rate` | % dropped, 1 decimal |
| 7 | `biggest_drop` | 'yes' / 'no' |

**Sorting:** By `step_no` ascending.

## Example output on the sample data (4/4 rows)

| step_no | step | users | reached_next | dropped | drop_rate | biggest_drop |
|---|---|---|---|---|---|---|
| 1 | visit | 11 | 9 | 2 | 18.2 | no |
| 2 | view_product | 9 | 7 | 2 | 22.2 | no |
| 3 | add_to_cart | 8 | 5 | 3 | 37.5 | no |
| 4 | checkout | 5 | 2 | 3 | 60 | yes |

## Notes

- Only `SELECT` / `WITH` statements are allowed (one statement).
- Your query is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
