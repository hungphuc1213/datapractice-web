# Time to First Purchase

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

- For each user who purchased: hours from their **first visit** to their **first purchase** (`EXTRACT(EPOCH FROM …) / 3600`).
- Per acquisition `channel` (from `users`): `buyers`, `median_hours` (`PERCENTILE_CONT(0.5)`), rounded to 1 decimal.
- Channels without buyers do not appear.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `channel` | acquisition channel |
| 2 | `buyers` | users who purchased |
| 3 | `median_hours` | median hours from first visit to first purchase, 1 decimal |

**Sorting:** By `channel` ascending.

## Example output on the sample data (2/2 rows)

| channel | buyers | median_hours |
|---|---|---|
| Referral | 3 | 19.2 |
| Search | 2 | 22.5 |

## Notes

- Only `SELECT` / `WITH` statements are allowed (one statement).
- Your query is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
