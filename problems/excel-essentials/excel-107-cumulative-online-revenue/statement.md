# Cumulative Online Revenue

> Topic: **Excel Essentials & Cell References** · Difficulty: **medium** · Tool: **Excel (formulas)**

## Context

You are the Data Analyst of **TrailNest**, a (fictional) outdoor-gear shop with an online store and one physical store. The owner keeps everything in one workbook and asks you for a few formulas. The quarterly online target is tracked week by week: the owner wants the running total of online revenue.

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

- `cumulative_online` of week *n* = sum of `online` of weeks 1…*n*: it grows week by week and the last row is the quarter total.
- Use **one** formula filled down whose range **starts at a fixed cell** (`$B$2`) and ends on the current row.
- The current week is **included**: week 1 shows its own revenue, not 0.

## Output

Answer table (range A1:B9), exact column names in this order:

| # | Column | Description |
|---|---|---|
| 1 | `week` | `week` of the same row of `weekly_sales` |
| 2 | `cumulative_online` | Total `online` from week 1 up to and including this week |

**Row order:** Rows follow the data sheet (Answer row 2 = data row 2).

## Example output on the sample data (8/8 rows)

| week | cumulative_online |
|---|---|
| 1 | 4058.61 |
| 2 | 7869.21 |
| 3 | 10810.44 |
| 4 | 12784.6 |
| 5 | 17297.54 |
| 6 | 18819.94 |
| 7 | 24822.2 |
| 8 | 27077.65 |

## Notes

- There are 3 test cases with the same layout (same number of rows) but different values; your formulas are recalculated on all three. Test case *n* focuses on requirement *n* above, and its data is chosen to expose the usual mistake for that requirement.
- Reference cells instead of typing numbers: typed numbers can only match one dataset.
- Required functions: `SUM` (an answer that does not use them is not accepted, even if the numbers match).
- Numbers are compared with a tolerance of 0.000001; round only where asked (`ROUND`).
