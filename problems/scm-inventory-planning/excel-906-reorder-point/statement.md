# Safety Stock and Reorder Point

> Topic: **Inventory Planning** · Difficulty: **medium** · Tool: **Excel (formulas)**

## Context

You are a Data Analyst at **Vela Express**, a (fictional) logistics company. Ordering too late empties the shelf; ordering too early freezes cash. The reorder point says when to order.

## Data

**Sheet `stock`** — 8 products in rows 2-9

| Column | Name | Type | Description |
|---|---|---|---|
| A | `sku` | text | Product |
| B | `daily_demand` | number (integer) | Average units sold per day |
| C | `demand_sd` | number (integer) | Standard deviation of the daily demand |
| D | `lead_time_days` | number (integer) | Days between order and delivery |
| E | `on_hand` | number (integer) | Units in the warehouse |
| F | `on_order` | number (integer) | Units already ordered, not received yet |

**Sheet `settings`** — one row (row 2)

| Column | Name | Type | Description |
|---|---|---|---|
| A | `z` | number | Service factor: 1.65 covers about 95% of the cycles |

## Answer sheet

Fill the highlighted cells **A2:D9** of the `Answer` sheet with formulas. Row 1 already holds the labels. One answer row per row of `stock`; `sku` is a reference to `stock!A2`, `stock!A3`…

## Requirements

- `safety_stock` = `z` × `demand_sd` × √`lead_time_days`, rounded **up**.
- `reorder_point` = `daily_demand` × `lead_time_days` + `safety_stock`.
- `decision` = `Order` when `on_hand` + `on_order` ≤ `reorder_point`, otherwise `Wait`.

## Output

Answer table (range A1:D9), exact column names in this order:

| # | Column | Description |
|---|---|---|
| 1 | `sku` | Product |
| 2 | `safety_stock` | buffer, rounded up |
| 3 | `reorder_point` | stock level that triggers an order |
| 4 | `decision` | Order or Wait |

**Row order:** Rows follow the data sheet (Answer row 2 = data row 2).

## Example output on the sample data (8/8 rows)

| sku | safety_stock | reorder_point | decision |
|---|---|---|---|
| SKU-01 | 52 | 268 | Order |
| SKU-02 | 19 | 104 | Wait |
| SKU-03 | 17 | 281 | Wait |
| SKU-04 | 33 | 441 | Order |
| SKU-05 | 60 | 240 | Wait |
| SKU-06 | 8 | 100 | Wait |
| SKU-07 | 10 | 114 | Wait |
| SKU-08 | 42 | 532 | Order |

## Notes

- There are 3 test cases with the same layout (same number of rows) but different values; your formulas are recalculated on all three. Test case *n* focuses on requirement *n* above, and its data is chosen to expose the usual mistake for that requirement.
- Reference cells instead of typing numbers: typed numbers can only match one dataset.
- Required functions: `SQRT`, `ROUNDUP` (an answer that does not use them is not accepted, even if the numbers match).
- Numbers are compared with a tolerance of 0.000001; round only where asked (`ROUND`).
