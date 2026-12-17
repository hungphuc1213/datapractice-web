# Daily Purchases with a Calendar

> Course: **Intermediate SQL** · Topic: **Funnel & Conversion Analysis** · Difficulty: **medium** · Dialect: **PostgreSQL**

## Context

You are a Data Analyst at Bloomly, a fictional online florist. The website logs every step a visitor takes in `events`; the funnel is `visit` → `view_product` → `add_to_cart` → `checkout` → `purchase`. The daily chart must show every day of 2026-03-01 … 2026-03-14, including days without any purchase.

## Data

**`events`**

| Column | Type | Description |
|---|---|---|
| `user_id` | INTEGER | user |
| `event_time` | TIMESTAMP | time of the event |
| `event` | TEXT | 'visit', 'view_product', 'add_to_cart', 'checkout' or 'purchase' |

## Requirements

- One row per day from **2026-03-01 to 2026-03-14** (14 rows), built with `generate_series`.
- `purchases`: number of purchase events that day (0 when none); `buyers`: distinct users who purchased that day (0 when none).

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `day` | calendar day |
| 2 | `purchases` | purchase events |
| 3 | `buyers` | distinct buyers |

**Sorting:** By `day` ascending.

## Example output on the sample data (14/14 rows)

| day | purchases | buyers |
|---|---|---|
| 2026-03-01 | 0 | 0 |
| 2026-03-02 | 0 | 0 |
| 2026-03-03 | 0 | 0 |
| 2026-03-04 | 0 | 0 |
| 2026-03-05 | 0 | 0 |
| 2026-03-06 | 0 | 0 |
| 2026-03-07 | 0 | 0 |
| 2026-03-08 | 0 | 0 |
| 2026-03-09 | 0 | 0 |
| 2026-03-10 | 2 | 1 |
| 2026-03-11 | 0 | 0 |
| 2026-03-12 | 2 | 1 |
| 2026-03-13 | 0 | 0 |
| 2026-03-14 | 0 | 0 |

## Notes

- Only `SELECT` / `WITH` statements are allowed (one statement).
- Your query is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
