# Current Address per Customer

> Course: **Intermediate SQL** · Topic: **Advanced Window Functions** · Difficulty: **medium** · Dialect: **PostgreSQL**

## Context

You are a Data Analyst at FreshBox, a fictional meal-kit delivery company with kitchens in several cities. Every address change is stored as a new row of `address_changes`; the delivery app needs the **current** address.

## Data

**`address_changes`**

| Column | Type | Description |
|---|---|---|
| `change_id` | INTEGER | change id (increases with every change) |
| `customer_id` | INTEGER | customer |
| `address` | TEXT | delivery address |
| `updated_at` | TIMESTAMP | time of the change (two changes can share a timestamp) |

## Requirements

- The current address of a customer is the change with the latest `updated_at`; when two changes share that timestamp, the one with the larger `change_id` wins.
- Exactly one row per customer. `changes`: number of rows of that customer.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `customer_id` | customer id |
| 2 | `address` | current address |
| 3 | `updated_at` | time of that change |
| 4 | `changes` | number of changes |

**Sorting:** By `customer_id` ascending.

## Example output on the sample data (5/5 rows)

| customer_id | address | updated_at | changes |
|---|---|---|---|
| 1 | 45 Tran Hung Dao | 2025-07-24 15:00:00 | 4 |
| 2 | 88 Hai Ba Trung | 2025-02-08 19:00:00 | 4 |
| 3 | 21 Pasteur | 2026-02-01 12:00:00 | 4 |
| 4 | 21 Pasteur | 2025-11-09 09:00:00 | 4 |
| 5 | 12 Le Loi | 2025-06-13 17:00:00 | 4 |

## Notes

- Only `SELECT` / `WITH` statements are allowed (one statement).
- Your query is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
