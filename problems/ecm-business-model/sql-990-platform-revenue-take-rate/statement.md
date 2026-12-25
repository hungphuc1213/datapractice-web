# Platform Revenue and Take Rate

> Course: **E-commerce & Retail Analytics** · Topic: **How Online Retail Makes Money** · Difficulty: **easy** · Dialect: **PostgreSQL**

## Context

You are a Data Analyst at **Lumo Mart**, a (fictional) online marketplace. Lumo Mart sells its own goods (1P) and hosts other sellers (3P). For 1P the whole price is revenue; for 3P only the commission is.

## Data

**`orders`**

| Column | Type | Description |
|---|---|---|
| `order_id` | INTEGER | order |
| `category` | TEXT | category |
| `model` | TEXT | '1P' or '3P' |
| `amount` | INTEGER | order value (VND) |
| `commission_pct` | INTEGER | commission in %, NULL for 1P |
| `status` | TEXT | 'delivered' or 'cancelled' |

## Requirements

- Use `delivered` orders only.
- `platform_revenue` = `amount` for 1P, `amount` × `commission_pct` / 100 for 3P, 0 decimals.
- `take_rate_pct` = 3P commission / **3P** amount × 100, 2 decimals. NULL when the category has no 3P order.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `category` | category |
| 2 | `gmv` | delivered value, 1P + 3P |
| 3 | `platform_revenue` | revenue of the platform |
| 4 | `take_rate_pct` | take rate on 3P |

**Sorting:** By `category` A→Z.

## Example output on the sample data (4/4 rows)

| category | gmv | platform_revenue | take_rate_pct |
|---|---|---|---|
| Beauty | 10300000 | 3321000 | 6.82 |
| Books | 6330000 | 4140100 | 10.62 |
| Electronics | 5140000 | 2107800 | 10.02 |
| Home | 6940000 | 1955900 | 10.84 |

## Notes

- Only `SELECT` / `WITH` statements are allowed (one statement).
- Your query is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
