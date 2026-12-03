# Brand Sales with Wildcards

> Topic: **Conditional Aggregation** · Difficulty: **medium** · Tool: **Excel (formulas)**

## Context

You are the Data Analyst of **PeakForm**, a (fictional) sportswear retailer with stores and a web shop in four regions. The quarterly sales export sits on the `sales` sheet; returned sales (`returned` = Yes) do not count as revenue. A brand representative visits tomorrow: the SKU starts with the brand prefix, written in `settings!D2`.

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

Fill the highlighted cells **A2:B2** of the `Answer` sheet with formulas. Row 1 already holds the labels.

## Requirements

- "Starts with" needs a **wildcard**: the criteria is the prefix followed by `*` (any characters).
- Build the criteria from the cell: `settings!$D$2&"*"` (do not type the brand: it changes between tests).
- Only kept sales (`returned` = "No") count.

## Output

Answer table (range A1:B2), exact column names in this order:

| # | Column | Description |
|---|---|---|
| 1 | `brand_revenue` | Kept revenue of SKUs starting with sku_prefix |
| 2 | `brand_orders` | Number of those sales |

**Row order:** One row (row 2).

## Example output on the sample data (1/1 rows)

| brand_revenue | brand_orders |
|---|---|
| 2952.52 | 8 |

## Notes

- There are 3 test cases with the same layout (same number of rows) but different values; your formulas are recalculated on all three. Test case *n* focuses on requirement *n* above, and its data is chosen to expose the usual mistake for that requirement.
- Reference cells instead of typing numbers: typed numbers can only match one dataset.
- Required functions: `SUMIFS`, `COUNTIFS` (an answer that does not use them is not accepted, even if the numbers match).
- Numbers are compared with a tolerance of 0.000001; round only where asked (`ROUND`).
