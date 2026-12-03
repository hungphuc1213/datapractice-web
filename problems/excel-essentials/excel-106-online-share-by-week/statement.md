# Each Week's Share of Online Revenue

> Topic: **Excel Essentials & Cell References** · Difficulty: **medium** · Tool: **Excel (formulas)**

## Context

You are the Data Analyst of **TrailNest**, a (fictional) outdoor-gear shop with an online store and one physical store. The owner keeps everything in one workbook and asks you for a few formulas. To spot the weeks that carried the quarter, the owner wants each week's share of the total online revenue.

## Data

**Sheet `weekly_sales`** — 8 weeks in rows 2-9 on every test

| Column | Name | Type | Description |
|---|---|---|---|
| A | `week` | number (integer) | Week number of the quarter |
| B | `online` | number (2 decimals) | Online shop revenue (USD) |
| C | `in_store` | number (2 decimals) | Physical store revenue (USD) |
| D | `returns` | number (2 decimals) | Refunds paid back to customers (USD) |

## Answer sheet

Fill the highlighted cells **A2:B9** of the `Answer` sheet with formulas. Row 1 already holds the labels. One answer row per week, in the order of `weekly_sales`; `week` is a reference to `weekly_sales`.

## Requirements

- `online_share` = week's `online` ÷ total **online** revenue of the 8 weeks (not the total of every channel).
- The total range must not move when you fill down: anchor it with `$` (`$B$2:$B$9`). The 8 shares add up to 1.
- Keep the share as a **decimal** rounded to **4 places** (0.1234, shown as 12.34%): do not multiply by 100.

## Output

Answer table (range A1:B9), exact column names in this order:

| # | Column | Description |
|---|---|---|
| 1 | `week` | `week` of the same row of `weekly_sales` |
| 2 | `online_share` | `online` of the week ÷ total `online` of the 8 weeks, 4 decimals (0.1234 = 12.34%) |

**Row order:** Rows follow the data sheet (Answer row 2 = data row 2).

## Example output on the sample data (8/8 rows)

| week | online_share |
|---|---|
| 1 | 0.119 |
| 2 | 0.1776 |
| 3 | 0.1025 |
| 4 | 0.1603 |
| 5 | 0.0838 |
| 6 | 0.0983 |
| 7 | 0.0904 |
| 8 | 0.1681 |

## Notes

- There are 3 test cases with the same layout (same number of rows) but different values; your formulas are recalculated on all three. Test case *n* focuses on requirement *n* above, and its data is chosen to expose the usual mistake for that requirement.
- Reference cells instead of typing numbers: typed numbers can only match one dataset.
- Required functions: `SUM`, `ROUND` (an answer that does not use them is not accepted, even if the numbers match).
- Numbers are compared with a tolerance of 0.000001; round only where asked (`ROUND`).
