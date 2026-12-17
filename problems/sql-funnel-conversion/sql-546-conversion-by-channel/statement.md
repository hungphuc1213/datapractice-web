# Conversion by Channel

> Course: **Intermediate SQL** · Topic: **Funnel & Conversion Analysis** · Difficulty: **medium** · Dialect: **PostgreSQL**

## Context

You are a Data Analyst at Bloomly, a fictional online florist. The website logs every step a visitor takes in `events`; the funnel is `visit` → `view_product` → `add_to_cart` → `checkout` → `purchase`.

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

- One row per acquisition `channel` of `users`, including a channel whose users never purchased.
- `users`: users of the channel; `buyers`: those with at least one purchase event; `conversion` = buyers / users × 100, rounded to 1 decimal.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `channel` | channel |
| 2 | `users` | users |
| 3 | `buyers` | users who purchased |
| 4 | `conversion` | % buyers, 1 decimal |

**Sorting:** By `conversion` descending, then `channel`.

## Example output on the sample data (4/4 rows)

| channel | users | buyers | conversion |
|---|---|---|---|
| Social | 4 | 3 | 75 |
| Email | 5 | 1 | 20 |
| Referral | 1 | 0 | 0 |
| Search | 2 | 0 | 0 |

## Notes

- Only `SELECT` / `WITH` statements are allowed (one statement).
- Your query is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
