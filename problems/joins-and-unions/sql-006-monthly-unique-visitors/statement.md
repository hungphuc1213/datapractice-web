# Unique Visitors in January 2026

> Topic: **Joins & Unions** · Difficulty: **easy** · Dialect: **PostgreSQL**

## Context

The Growth team has visit logs from two channels: the app (`traffic_app`) and the website (`traffic_web`). A customer can visit several times a day and through both channels.

## Data

**`traffic_app`**

| Column | Type | Description |
|---|---|---|
| `customer_id` | INTEGER | Customer ID |
| `visit_date` | DATE | Visit date |

**`traffic_web`**

| Column | Type | Description |
|---|---|---|
| `customer_id` | INTEGER | Customer ID |
| `visit_date` | DATE | Visit date |

## Requirements

- List the **distinct** (`customer_id`, `visit_date`) pairs where the customer visited through at least one channel, only in **January 2026** (from 2026-01-01 to 2026-01-31, both ends included).
- Each pair appears only once, even if the customer visited several times or through both the app and the website.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `customer_id` | Customer ID |
| 2 | `visit_date` | Visit date |

**Sorting:** Not required (rows can be in any order).

## Example output on the sample data (5/6 rows)

| customer_id | visit_date |
|---|---|
| 11 | 2026-01-02 |
| 12 | 2026-01-02 |
| 12 | 2026-01-31 |
| 13 | 2026-01-15 |
| 13 | 2026-01-16 |

## Notes

- Only `SELECT` / `WITH` statements are allowed (one statement).
- Your query is also graded on hidden datasets that differ from the sample data; do not hardcode values.
