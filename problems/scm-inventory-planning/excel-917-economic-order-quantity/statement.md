# How Much to Order: EOQ

> Topic: **Inventory Planning** · Difficulty: **medium** · Tool: **Excel (formulas)**

## Context

You are a Data Analyst at **Vela Express**, a (fictional) logistics company. Small orders cost a lot in deliveries, large orders cost a lot in storage. The economic order quantity sits where both costs are balanced.

## Data

**Sheet `items`** — 7 products in rows 2-8

| Column | Name | Type | Description |
|---|---|---|---|
| A | `sku` | text | Product |
| B | `annual_demand` | number (integer) | Units per year |
| C | `order_cost` | number (integer) | Cost of placing one order (thousand VND) |
| D | `unit_cost` | number (integer) | Cost of one unit (thousand VND) |
| E | `carton` | number (integer) | Units per carton; only full cartons are sold |

**Sheet `settings`** — one row (row 2)

| Column | Name | Type | Description |
|---|---|---|---|
| A | `holding_rate` | numeric(8,4) | Yearly holding cost, share of the unit cost (0.2 = 20%) |

## Answer sheet

Fill the highlighted cells **A2:D8** of the `Answer` sheet with formulas. Row 1 already holds the labels. One answer row per row of `items`; `sku` is a reference to `items!A2`, `items!A3`…

## Requirements

- `eoq` = √(2 × `annual_demand` × `order_cost` ÷ (`holding_rate` × `unit_cost`)), 1 decimal.
- `order_quantity` = `eoq` rounded **up** to full cartons.
- `annual_cost` = orders per year × `order_cost` + **half** of `order_quantity` × `holding_rate` × `unit_cost`, 0 decimals.

## Output

Answer table (range A1:D8), exact column names in this order:

| # | Column | Description |
|---|---|---|
| 1 | `sku` | Product |
| 2 | `eoq` | economic order quantity, 1 decimal |
| 3 | `order_quantity` | full cartons, in units |
| 4 | `annual_cost` | ordering + holding cost, 0 decimals |

**Row order:** Rows follow the data sheet (Answer row 2 = data row 2).

## Example output on the sample data (7/7 rows)

| sku | eoq | order_quantity | annual_cost |
|---|---|---|---|
| SKU-01 | 765.9 | 800 | 9660 |
| SKU-02 | 139.3 | 144 | 4294 |
| SKU-03 | 141.6 | 144 | 4448 |
| SKU-04 | 1039.2 | 1050 | 5612 |
| SKU-05 | 415.1 | 420 | 9382 |
| SKU-06 | 954.6 | 960 | 15274 |
| SKU-07 | 286.1 | 320 | 2476 |

## Notes

- There are 3 test cases with the same layout (same number of rows) but different values; your formulas are recalculated on all three. Test case *n* focuses on requirement *n* above, and its data is chosen to expose the usual mistake for that requirement.
- Reference cells instead of typing numbers: typed numbers can only match one dataset.
- Required functions: `SQRT`, `ROUNDUP` (an answer that does not use them is not accepted, even if the numbers match).
- Numbers are compared with a tolerance of 0.000001; round only where asked (`ROUND`).
