# Ordered Funnel

> Course: **Intermediate SQL** · Topic: **Funnel & Conversion Analysis** · Difficulty: **hard** · Dialect: **PostgreSQL**

## Context

You are a Data Analyst at Bloomly, a fictional online florist. The website logs every step a visitor takes in `events`; the funnel is `visit` → `view_product` → `add_to_cart` → `checkout` → `purchase`. A step only counts if it happened **after** the previous step (a cart added from a saved link before any visit does not count).

## Data

**`events`**

| Column | Type | Description |
|---|---|---|
| `user_id` | INTEGER | user |
| `event_time` | TIMESTAMP | time of the event |
| `event` | TEXT | 'visit', 'view_product', 'add_to_cart', 'checkout' or 'purchase' |

## Requirements

- Use the **first** time each user logged each event (`MIN(event_time)` per event).
- `visited`: users with a visit. `viewed`: users whose first view_product is at or after their first visit. `carted`: users counted in `viewed` whose first add_to_cart is at or after their first view_product.
- Return one row with the three counts.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `visited` | users who visited |
| 2 | `viewed` | users who viewed after visiting |
| 3 | `carted` | users who added to cart after viewing |

**Sorting:** Not required (rows can be in any order).

## Example output on the sample data (1/1 rows)

| visited | viewed | carted |
|---|---|---|
| 11 | 9 | 2 |

## Notes

- Only `SELECT` / `WITH` statements are allowed (one statement).
- Your query is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
