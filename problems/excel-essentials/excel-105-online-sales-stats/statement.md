# Online Sales Statistics

> Topic: **Excel Essentials & Cell References** · Difficulty: **easy** · Tool: **Excel (formulas)**

## Context

You are the Data Analyst of **TrailNest**, a (fictional) outdoor-gear shop with an online store and one physical store. The owner keeps everything in one workbook and asks you for a few formulas. The online shop closed for maintenance in some weeks: those weeks have a **blank** `online` cell (not 0).

## Data

**Sheet `weekly_sales`** — 8 weeks in rows 2-9 on every test

| Column | Name | Type | Description |
|---|---|---|---|
| A | `week` | number (integer) | Week number of the quarter |
| B | `online` | number (2 decimals) | Online shop revenue (USD); **blank** when the online shop was closed that week |
| C | `in_store` | number (2 decimals) | Physical store revenue (USD) |
| D | `returns` | number (2 decimals) | Refunds paid back to customers (USD) |

## Answer sheet

Fill the highlighted cells **A2:D2** of the `Answer` sheet with formulas. Row 1 already holds the labels.

## Requirements

- `avg_online`: average of `online` with `AVERAGE`, rounded to 2 decimals. **Blank (closed) weeks are not part of the average.**
- `max_online` / `min_online`: highest and lowest `online` value over **all 8 weeks** (`MAX`, `MIN` on rows 2-9).
- `weeks_open`: number of weeks **with an online revenue** (`COUNT` counts numbers only; the header and blank cells are not weeks).

## Output

Answer table (range A1:D2), exact column names in this order:

| # | Column | Description |
|---|---|---|
| 1 | `avg_online` | Average weekly online revenue over the weeks the shop was open, 2 decimals |
| 2 | `max_online` | Best online week |
| 3 | `min_online` | Weakest online week (closed weeks do not count) |
| 4 | `weeks_open` | Number of weeks with an online revenue |

**Row order:** One row (row 2).

## Example output on the sample data (1/1 rows)

| avg_online | max_online | min_online | weeks_open |
|---|---|---|---|
| 5633.63 | 8002.54 | 2770.2 | 6 |

## Notes

- There are 3 test cases with the same layout (same number of rows) but different values; your formulas are recalculated on all three. Test case *n* focuses on requirement *n* above, and its data is chosen to expose the usual mistake for that requirement.
- Reference cells instead of typing numbers: typed numbers can only match one dataset.
- Required functions: `AVERAGE`, `MAX`, `MIN`, `COUNT` (an answer that does not use them is not accepted, even if the numbers match).
- Numbers are compared with a tolerance of 0.000001; round only where asked (`ROUND`).
