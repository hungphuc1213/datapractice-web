# Funnel Step Counts

> Course: **Intermediate SQL** · Topic: **Funnel & Conversion Analysis** · Difficulty: **easy** · Dialect: **PostgreSQL**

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

- One row per funnel step, in funnel order, with `step_no` 1-5.
- `users`: number of **different users** who logged that event at least once (a user can log an event several times).
- A step nobody reached still appears with 0.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `step_no` | 1-5 |
| 2 | `step` | event name |
| 3 | `users` | distinct users |

**Sorting:** By `step_no` ascending.

## Example output on the sample data (5/5 rows)

| step_no | step | users |
|---|---|---|
| 1 | visit | 9 |
| 2 | view_product | 6 |
| 3 | add_to_cart | 5 |
| 4 | checkout | 2 |
| 5 | purchase | 2 |

## Notes

- Only `SELECT` / `WITH` statements are allowed (one statement).
- Your query is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
