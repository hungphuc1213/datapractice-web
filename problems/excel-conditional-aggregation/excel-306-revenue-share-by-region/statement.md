# Revenue Share by Region

> Topic: **Conditional Aggregation** · Difficulty: **medium** · Tool: **Excel (formulas)**

## Context

You are the Data Analyst of **PeakForm**, a (fictional) sportswear retailer with stores and a web shop in four regions. The quarterly sales export sits on the `sales` sheet; returned sales (`returned` = Yes) do not count as revenue. The board wants each region's share of the quarter's revenue.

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

Fill the highlighted cells **B2:B5** of the `Answer` sheet with formulas. Row 1 already holds the labels.

## Requirements

- Divide by the **total kept revenue** (`SUMIFS` over `returned` = "No"), so the four shares add up to 1.
- The region's revenue (numerator) also counts kept sales only.
- Round the share to **4 decimals** (it displays as a percentage with 2 decimals).

## Output

Answer table (range A1:B5), exact column names in this order:

| # | Column | Description |
|---|---|---|
| 1 | `region` | Region (already filled in) |
| 2 | `share` | Kept revenue of the region ÷ total kept revenue, 4 decimals |

**Row order:** One row per label of column A (already filled in).

## Example output on the sample data (4/4 rows)

| region | share |
|---|---|
| North | 0.3587 |
| South | 0.2305 |
| East | 0.1904 |
| West | 0.2203 |

## Notes

- There are 3 test cases with the same layout (same number of rows) but different values; your formulas are recalculated on all three. Test case *n* focuses on requirement *n* above, and its data is chosen to expose the usual mistake for that requirement.
- Reference cells instead of typing numbers: typed numbers can only match one dataset.
- Required functions: `SUMIFS`, `ROUND` (an answer that does not use them is not accepted, even if the numbers match).
- Numbers are compared with a tolerance of 0.000001; round only where asked (`ROUND`).
