# Monthly Sales Summary

> Topic: **Conditional Aggregation** · Difficulty: **hard** · Tool: **Excel (formulas)**

## Context

You are the Data Analyst of **PeakForm**, a (fictional) sportswear retailer with stores and a web shop in four regions. The quarterly sales export sits on the `sales` sheet; returned sales (`returned` = Yes) do not count as revenue. The monthly report needs revenue and number of sales per month; column A holds the first day of each month.

## Data

**Sheet `sales`** — 30 sales in rows 2-31 on every test

| Column | Name | Type | Description |
|---|---|---|---|
| A | `sale_id` | number (integer) | Sale ID |
| B | `sale_date` | date | Date of the sale (Q1 2026) |
| C | `region` | text | North, South, East or West |
| D | `channel` | text | Online or Store |
| E | `product_line` | text | Apparel, Shoes or Gear |
| F | `sku` | text | Article code: brand prefix + number (e.g. NOVA-1042) |
| G | `units` | number (integer) | Units sold |
| H | `revenue` | number (2 decimals) | Revenue of the sale (USD) |
| I | `discount_pct` | number | Discount granted (0.1 = 10%; blank = no discount) |
| J | `returned` | text | Yes if the goods came back, else No |

**Sheet `settings`** — one row (row 2): parameters of the report

| Column | Name | Type | Description |
|---|---|---|---|
| A | `start_date` | date | First day of the report window |
| B | `end_date` | date | Last day of the report window (included) |
| C | `big_sale_min` | number (2 decimals) | Revenue from which a sale counts as big (USD) |
| D | `sku_prefix` | text | Brand prefix to analyse (e.g. NOVA-) |

## Answer sheet

Fill the highlighted cells **B2:C4** of the `Answer` sheet with formulas. Row 1 already holds the labels.

## Requirements

- A month starts **on** its first day: `">="&$A2`.
- It ends **on** its last day, included: `"<="&EOMONTH($A2,0)`.
- Only kept sales (`returned` = "No") count.

## Output

Answer table (range A1:C4), exact column names in this order:

| # | Column | Description |
|---|---|---|
| 1 | `month` | First day of the month (already filled in, an Excel date) |
| 2 | `revenue` | Kept revenue of the month |
| 3 | `orders` | Number of kept sales of the month |

**Row order:** One row per label of column A (already filled in).

## Example output on the sample data (3/3 rows)

| month | revenue | orders |
|---|---|---|
| 2026-01-01 | 828.24 | 6 |
| 2026-02-01 | 4338.48 | 11 |
| 2026-03-01 | 2639.08 | 9 |

## Notes

- There are 3 test cases with the same layout (same number of rows) but different values; your formulas are recalculated on all three. Test case *n* focuses on requirement *n* above, and its data is chosen to expose the usual mistake for that requirement.
- Reference cells instead of typing numbers: typed numbers can only match one dataset.
- Required functions: `SUMIFS`, `COUNTIFS`, `EOMONTH` (an answer that does not use them is not accepted, even if the numbers match).
- Numbers are compared with a tolerance of 0.000001; round only where asked (`ROUND`).
