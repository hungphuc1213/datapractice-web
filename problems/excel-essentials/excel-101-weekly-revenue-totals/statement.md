# Weekly Revenue Totals

> Topic: **Excel Essentials & Cell References** · Difficulty: **easy** · Tool: **Excel (formulas)**

## Context

You are the Data Analyst of **TrailNest**, a (fictional) outdoor-gear shop with an online store and one physical store. The owner keeps everything in one workbook and asks you for a few formulas. First question: how much did the shop make this quarter?

## Data

**Sheet `weekly_sales`** — 8 weeks in rows 2-9 on every test

| Column | Name | Type | Description |
|---|---|---|---|
| A | `week` | number (integer) | Week number of the quarter |
| B | `online` | number (2 decimals) | Online shop revenue (USD) |
| C | `in_store` | number (2 decimals) | Physical store revenue (USD) |
| D | `returns` | number (2 decimals) | Refunds paid back to customers (USD) |

## Answer sheet

Fill the highlighted cells **A2:D2** of the `Answer` sheet with formulas. Row 1 already holds the labels.

## Requirements

- `total_online`, `total_in_store`, `total_returns`: the **sum** of each column of `weekly_sales` over **all 8 weeks** (rows 2-9).
- `net_revenue` includes **both** channels: `total_online` + `total_in_store` (reference the cells `A2` and `B2`).
- Refunds are **subtracted**: `net_revenue` = `total_online` + `total_in_store` − `total_returns`.

## Output

Answer table (range A1:D2), exact column names in this order:

| # | Column | Description |
|---|---|---|
| 1 | `total_online` | Sum of `online` over the 8 weeks |
| 2 | `total_in_store` | Sum of `in_store` |
| 3 | `total_returns` | Sum of `returns` |
| 4 | `net_revenue` | total_online + total_in_store − total_returns |

**Row order:** One row (row 2).

## Example output on the sample data (1/1 rows)

| total_online | total_in_store | total_returns | net_revenue |
|---|---|---|---|
| 55880.18 | 54270.71 | 2754.88 | 107396.01 |

## Notes

- There are 3 test cases with the same layout (same number of rows) but different values; your formulas are recalculated on all three. Test case *n* focuses on requirement *n* above, and its data is chosen to expose the usual mistake for that requirement.
- Reference cells instead of typing numbers: typed numbers can only match one dataset.
- Required functions: `SUM` (an answer that does not use them is not accepted, even if the numbers match).
- Numbers are compared with a tolerance of 0.000001; round only where asked (`ROUND`).
