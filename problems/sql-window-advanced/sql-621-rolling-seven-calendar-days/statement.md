# Rolling 7 Calendar Days

> Course: **Intermediate SQL** · Topic: **Advanced Window Functions** · Difficulty: **medium** · Dialect: **PostgreSQL**

## Context

You are a Data Analyst at FreshBox, a fictional meal-kit delivery company with kitchens in several cities. `daily_boxes` has one row per kitchen and day **with deliveries**; a day without deliveries has no row.

## Data

**`daily_boxes`**

| Column | Type | Description |
|---|---|---|
| `kitchen` | TEXT | kitchen name |
| `day` | DATE | day (days without orders have no row) |
| `boxes` | INTEGER | meal boxes delivered that day |

## Requirements

- For each row: `boxes_7d` = boxes of the same kitchen over the **7 calendar days** ending on `day` (day − 6 … day). Missing days count as 0, so with gaps the window can hold fewer than 7 rows.
- Use a `RANGE` frame on the date (`RANGE BETWEEN INTERVAL '6 days' PRECEDING AND CURRENT ROW`), not `ROWS`.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `kitchen` | kitchen |
| 2 | `day` | day |
| 3 | `boxes` | boxes that day |
| 4 | `boxes_7d` | boxes in the 7 calendar days ending that day |

**Sorting:** By `kitchen`, then `day` ascending.

## Example output on the sample data (15/17 rows)

| kitchen | day | boxes | boxes_7d |
|---|---|---|---|
| Brightwater | 2026-02-02 | 53 | 53 |
| Brightwater | 2026-02-07 | 50 | 103 |
| Brightwater | 2026-02-10 | 18 | 68 |
| Brightwater | 2026-02-13 | 15 | 83 |
| Brightwater | 2026-02-15 | 60 | 93 |
| Brightwater | 2026-02-16 | 42 | 135 |
| Brightwater | 2026-02-17 | 20 | 137 |
| Brightwater | 2026-02-18 | 16 | 153 |
| Brightwater | 2026-02-23 | 40 | 76 |
| Lumora | 2026-02-03 | 52 | 52 |
| Lumora | 2026-02-05 | 50 | 102 |
| Lumora | 2026-02-06 | 16 | 118 |
| Lumora | 2026-02-07 | 33 | 151 |
| Lumora | 2026-02-09 | 21 | 172 |
| Lumora | 2026-02-10 | 32 | 152 |

## Notes

- Only `SELECT` / `WITH` statements are allowed (one statement).
- Your query is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
