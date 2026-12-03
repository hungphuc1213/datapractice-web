# Region × Product Line Cross-tab

> Topic: **Conditional Aggregation** · Difficulty: **medium** · Tool: **Excel (formulas)**

## Context

You are the Data Analyst of **PeakForm**, a (fictional) sportswear retailer with stores and a web shop in four regions. The quarterly sales export sits on the `sales` sheet; returned sales (`returned` = Yes) do not count as revenue. The buying team wants one table: regions down, product lines across.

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

Fill the highlighted cells **B2:D5** of the `Answer` sheet with formulas. Row 1 already holds the labels. Column A (regions) and row 1 (product lines) are filled in: write **one** formula in B2 and fill it right and down to D5.

## Requirements

- The region criteria is `$A2`: the **column** is fixed so it still points to column A when filled right.
- The product-line criteria is `B$1`: the **row** is fixed so it still points to the labels of row 1 when filled down.
- Only kept sales (`returned` = "No") count.

## Output

Answer table (range A1:D5), exact column names in this order:

| # | Column | Description |
|---|---|---|
| 1 | `region` | Region (already filled in) |
| 2 | `Apparel` | Revenue of Apparel (kept sales) |
| 3 | `Shoes` | Revenue of Shoes (kept sales) |
| 4 | `Gear` | Revenue of Gear (kept sales) |

**Row order:** One row per region of column A (already filled in).

## Example output on the sample data (4/4 rows)

| region | Apparel | Shoes | Gear |
|---|---|---|---|
| North | 592.33 | 55.24 | 538.76 |
| South | 628.45 | 210.34 | 1262.78 |
| East | 334.44 | 2167.45 | 0 |
| West | 196.58 | 394.84 | 425.94 |

## Notes

- There are 3 test cases with the same layout (same number of rows) but different values; your formulas are recalculated on all three. Test case *n* focuses on requirement *n* above, and its data is chosen to expose the usual mistake for that requirement.
- Reference cells instead of typing numbers: typed numbers can only match one dataset.
- Required functions: `SUMIFS` (an answer that does not use them is not accepted, even if the numbers match).
- Numbers are compared with a tolerance of 0.000001; round only where asked (`ROUND`).
