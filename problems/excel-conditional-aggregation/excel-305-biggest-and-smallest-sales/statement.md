# Biggest and Smallest Sales per Line

> Topic: **Conditional Aggregation** · Difficulty: **medium** · Tool: **Excel (formulas)**

## Context

You are the Data Analyst of **PeakForm**, a (fictional) sportswear retailer with stores and a web shop in four regions. The quarterly sales export sits on the `sales` sheet; returned sales (`returned` = Yes) do not count as revenue. The finance team checks the spread of sale sizes per product line.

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

Fill the highlighted cells **B2:D4** of the `Answer` sheet with formulas. Row 1 already holds the labels.

## Requirements

- `max_sale` = largest kept revenue **of the line** (`MAXIFS`), not of the whole sheet.
- `min_sale` = smallest revenue among **kept** sales of the line (`MINIFS` with `returned` = "No").
- `big_sales` counts kept sales of the line with `revenue` **>=** `settings!$C$2`.

## Output

Answer table (range A1:D4), exact column names in this order:

| # | Column | Description |
|---|---|---|
| 1 | `product_line` | Product line (already filled in) |
| 2 | `max_sale` | Largest kept sale of the line |
| 3 | `min_sale` | Smallest kept sale of the line |
| 4 | `big_sales` | Number of kept sales of the line with revenue >= big_sale_min |

**Row order:** One row per label of column A (already filled in).

## Example output on the sample data (3/3 rows)

| product_line | max_sale | min_sale | big_sales |
|---|---|---|---|
| Apparel | 653.64 | 57.96 | 3 |
| Shoes | 754.92 | 88.08 | 3 |
| Gear | 461.36 | 113.61 | 2 |

## Notes

- There are 3 test cases with the same layout (same number of rows) but different values; your formulas are recalculated on all three. Test case *n* focuses on requirement *n* above, and its data is chosen to expose the usual mistake for that requirement.
- Reference cells instead of typing numbers: typed numbers can only match one dataset.
- Required functions: `MAXIFS`, `MINIFS`, `COUNTIFS` (an answer that does not use them is not accepted, even if the numbers match).
- Numbers are compared with a tolerance of 0.000001; round only where asked (`ROUND`).
