# Median Delivery Time

> Course: **Intermediate SQL** · Topic: **Advanced Window Functions** · Difficulty: **medium** · Dialect: **PostgreSQL**

## Context

You are a Data Analyst at FreshBox, a fictional meal-kit delivery company with kitchens in several cities. A few deliveries got stuck in traffic for hours, so operations reports the **median**, not the mean.

## Data

**`deliveries`**

| Column | Type | Description |
|---|---|---|
| `delivery_id` | INTEGER | delivery id |
| `city` | TEXT | city |
| `minutes` | INTEGER | delivery time in minutes |

## Requirements

- Per city: `deliveries`, `median_minutes` = `PERCENTILE_CONT(0.5)` of minutes (with an even count it is the average of the two middle values), `p90_minutes` = `PERCENTILE_CONT(0.9)`, `avg_minutes` = mean. Round all three to 1 decimal.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `city` | city |
| 2 | `deliveries` | deliveries |
| 3 | `median_minutes` | median, 1 decimal |
| 4 | `p90_minutes` | 90th percentile, 1 decimal |
| 5 | `avg_minutes` | mean, 1 decimal |

**Sorting:** By `city` ascending.

## Example output on the sample data (3/3 rows)

| city | deliveries | median_minutes | p90_minutes | avg_minutes |
|---|---|---|---|---|
| Brightwater | 3 | 31 | 43 | 34.3 |
| Harbor | 6 | 29 | 43 | 31.2 |
| Lumora | 5 | 39 | 96.8 | 54.6 |

## Notes

- Only `SELECT` / `WITH` statements are allowed (one statement).
- Your query is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
