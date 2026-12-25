# Three Attribution Models Side by Side

> Course: **Marketing & Growth Analytics** · Topic: **Attribution & Incrementality** · Difficulty: **hard** · Dialect: **PostgreSQL**

## Context

You are a Data Analyst at **Mira Beauty**, a (fictional) online cosmetics shop. Each channel manager uses the model that flatters the own channel. Show last click, first click and linear in one table, so that everybody talks about the same numbers.

## Data

**`orders`**

| Column | Type | Description |
|---|---|---|
| `order_id` | INTEGER | order |
| `customer_id` | INTEGER | customer (one order each) |
| `ordered_at` | TIMESTAMP | time of the order |
| `amount` | INTEGER | order value (VND) |

**`touchpoints`**

| Column | Type | Description |
|---|---|---|
| `touch_id` | INTEGER | contact |
| `customer_id` | INTEGER | customer |
| `channel` | TEXT | channel |
| `touched_at` | TIMESTAMP | time of the contact |

## Requirements

- A contact counts if it happened **before or at** the order and **less than 7 days** before it.
- `last_click` and `first_click` give the whole amount to one contact, `linear` shares it equally between all contacts of the order (0 decimals at the end). 0 when a channel receives nothing.
- Orders without a counted contact go to the channel `Direct`.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `channel` | channel or Direct |
| 2 | `last_click` | revenue, last click |
| 3 | `first_click` | revenue, first click |
| 4 | `linear` | revenue, linear |

**Sorting:** By `channel` A→Z.

## Example output on the sample data (5/5 rows)

| channel | last_click | first_click | linear |
|---|---|---|---|
| Direct | 5244000 | 5244000 | 5244000 |
| E-mail | 300000 | 300000 | 300000 |
| Search | 1020000 | 2640000 | 1720000 |
| Social | 1116000 | 936000 | 870000 |
| Video | 4164000 | 2724000 | 3710000 |

## Notes

- Only `SELECT` / `WITH` statements are allowed (one statement).
- Your query is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
