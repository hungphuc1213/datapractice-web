# Drill Down to the Dimension behind the Drop

> Course: **KPI Metrics** · Topic: **Explaining KPI Changes** · Difficulty: **medium** · Dialect: **PostgreSQL**

## Context

You are a Data Analyst at Bếp Nhà, a fictional grocery chain with stores in several regions. Management wants to understand why this month's numbers moved.

## Data

**`weekly_sales`**

| Column | Type | Description |
|---|---|---|
| `week` | DATE | Monday of the week (two weeks) |
| `region` | TEXT | region |
| `channel` | TEXT | sales channel |
| `category` | TEXT | product category |
| `revenue` | BIGINT | revenue (VND) |

## Requirements

- Compare the later week with the earlier week for **every value of every dimension** (region, channel, category).
- `change` = later revenue - earlier revenue; `change_pct` = change / earlier × 100 (2 decimals).
- Return the 3 rows with the most negative `change` (absolute đồng, not %).

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `dimension` | 'region', 'channel' or 'category' |
| 2 | `value` | value of the dimension |
| 3 | `prev_week` | earlier week revenue |
| 4 | `curr_week` | later week revenue |
| 5 | `change` | difference |
| 6 | `change_pct` | % change |

**Sorting:** By `change` ascending (most negative first), then `dimension`, `value` A→Z; 3 rows.

## Example output on the sample data (3/3 rows)

| dimension | value | prev_week | curr_week | change | change_pct |
|---|---|---|---|---|---|
| region | South | 756000000 | 378516046 | -377483954 | -49.93 |
| channel | Store | 768000000 | 595079745 | -172920255 | -22.52 |
| category | Drinks | 562000000 | 449748561 | -112251439 | -19.97 |

## Notes

- Only `SELECT` / `WITH` statements are allowed (one statement).
- Your query is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
