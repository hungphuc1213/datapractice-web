# Size the Recommendation

> Course: **Data Storytelling** · Topic: **From Insight to Recommendation** · Difficulty: **hard** · Dialect: **PostgreSQL**

## Context

You are a Data Analyst at Lotus Mart, a fictional convenience-store chain. Your insight: some stores convert far fewer visitors into buyers than their neighbours. Before recommending anything, the COO asks: how much is it worth?

## Data

**`store_metrics`**

| Column | Type | Description |
|---|---|---|
| `store_id` | INTEGER | store |
| `region` | TEXT | region |
| `visitors` | INTEGER | visitors last month |
| `buyers` | INTEGER | visitors who bought |
| `avg_basket` | INTEGER | average basket (VND) |

## Requirements

- `conversion` of a store = buyers / visitors. The benchmark of a region is the **median** conversion of its stores (PERCENTILE_CONT(0.5)).
- For every store **below** its region's median: extra revenue = visitors × (median − conversion) × avg_basket.
- Per region: `stores_below` and `extra_revenue` (sum, rounded to a whole number). Regions with no store below the median do not appear.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `region` | region |
| 2 | `stores_below` | stores below the regional median |
| 3 | `extra_revenue` | revenue if they reached the median (VND) |

**Sorting:** By `extra_revenue` descending, then `region` A→Z.

## Example output on the sample data (3/3 rows)

| region | stores_below | extra_revenue |
|---|---|---|
| South | 3 | 317653250 |
| Central | 3 | 114717518 |
| North | 2 | 58825906 |

## Notes

- Only `SELECT` / `WITH` statements are allowed (one statement).
- Your query is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
