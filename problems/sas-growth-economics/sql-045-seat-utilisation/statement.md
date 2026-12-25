# Paid Seats Nobody Uses

> Course: **SaaS & Product Analytics** · Topic: **Growth Economics & Pricing** · Difficulty: **medium** · Dialect: **PostgreSQL**

## Context

You are a Product Analyst at **Nodara**, a (fictional) project-management app sold by subscription. Contracts are renewed next month. Customers notice when they pay for seats nobody uses. Find these accounts before they ask for a smaller contract.

## Data

**`accounts`**

| Column | Type | Description |
|---|---|---|
| `account` | TEXT | customer account |
| `seats` | INTEGER | seats paid for |
| `price_per_seat` | INTEGER | monthly price per seat (thousand VND) |

**`logins`**

| Column | Type | Description |
|---|---|---|
| `account` | TEXT | customer account |
| `user_id` | INTEGER | user |
| `login_date` | DATE | day of the login; a user can have many rows |

## Requirements

- `seats_used` = **different** users who logged in during the last 30 days (2026-06-01 to 2026-06-30).
- `utilisation_pct` = seats used / seats × 100, 1 decimal. An account without logins has 0.
- `action`: at least 90% → `Offer more seats`; below 50% → `Downgrade risk`; otherwise `Healthy`.
- `unused_mrr` = unused seats × price per seat.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `account` | account |
| 2 | `seats` | seats paid for |
| 3 | `seats_used` | seats used |
| 4 | `utilisation_pct` | seat utilisation |
| 5 | `action` | recommended action |
| 6 | `unused_mrr` | MRR of unused seats (thousand VND) |

**Sorting:** By `unused_mrr` from high to low, then `account`.

## Example output on the sample data (11/11 rows)

| account | seats | seats_used | utilisation_pct | action | unused_mrr |
|---|---|---|---|---|---|
| A03 | 16 | 0 | 0 | Downgrade risk | 2560 |
| A08 | 17 | 3 | 17.6 | Downgrade risk | 1400 |
| A05 | 22 | 17 | 77.3 | Healthy | 1050 |
| A01 | 15 | 12 | 80 | Healthy | 600 |
| A06 | 10 | 6 | 60 | Healthy | 480 |
| A11 | 14 | 11 | 78.6 | Healthy | 480 |
| A02 | 14 | 12 | 85.7 | Healthy | 420 |
| A09 | 16 | 12 | 75 | Healthy | 400 |
| A10 | 6 | 4 | 66.7 | Healthy | 200 |
| A04 | 5 | 4 | 80 | Healthy | 90 |
| A07 | 7 | 7 | 100 | Offer more seats | 0 |

## Notes

- Only `SELECT` / `WITH` statements are allowed (one statement).
- Your query is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
