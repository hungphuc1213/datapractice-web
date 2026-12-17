# Purchase Within 7 Days of Sign-up

> Course: **Intermediate SQL** · Topic: **Funnel & Conversion Analysis** · Difficulty: **hard** · Dialect: **PostgreSQL**

## Context

You are a Data Analyst at Bloomly, a fictional online florist. The website logs every step a visitor takes in `events`; the funnel is `visit` → `view_product` → `add_to_cart` → `checkout` → `purchase`. Growth tracks how many new accounts buy during their **first 7 days**.

## Data

**`users`**

| Column | Type | Description |
|---|---|---|
| `user_id` | INTEGER | user id |
| `signup_date` | DATE | day the account was created |
| `channel` | TEXT | acquisition channel |

**`events`**

| Column | Type | Description |
|---|---|---|
| `user_id` | INTEGER | user |
| `event_time` | TIMESTAMP | time of the event |
| `event` | TEXT | 'visit', 'view_product', 'add_to_cart', 'checkout' or 'purchase' |

## Requirements

- Cohort = the week of `signup_date`: `signup_week` = `DATE_TRUNC('week', signup_date)::date` (weeks start on Monday).
- A user converts if they have a purchase event with `event_time` **before** `signup_date + 7 days` (signed up on 2026-02-02 → any time up to 2026-02-08 23:59:59).
- Per cohort: `signups`, `converted`, `conversion_7d` = converted / signups × 100, rounded to 1 decimal.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `signup_week` | Monday of the sign-up week |
| 2 | `signups` | new accounts |
| 3 | `converted` | bought within 7 days |
| 4 | `conversion_7d` | % converted, 1 decimal |

**Sorting:** By `signup_week` ascending.

## Example output on the sample data (4/4 rows)

| signup_week | signups | converted | conversion_7d |
|---|---|---|---|
| 2026-02-02 | 3 | 1 | 33.3 |
| 2026-02-09 | 3 | 0 | 0 |
| 2026-02-16 | 2 | 0 | 0 |
| 2026-02-23 | 2 | 0 | 0 |

## Notes

- Only `SELECT` / `WITH` statements are allowed (one statement).
- Your query is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
