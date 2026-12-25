# The Perfect Order Rate

> Topic: **From Order to Delivery** · Difficulty: **medium** · Tool: **Excel (formulas)**

## Context

You are a Data Analyst at **Vela Express**, a (fictional) logistics company. Each department reports about 95% and is proud of it. The customer needs all four steps to succeed on the same order.

## Data

**Sheet `hubs`** — 6 hubs in rows 2-7

| Column | Name | Type | Description |
|---|---|---|---|
| A | `hub` | text | Hub |
| B | `orders` | number (integer) | Orders |
| C | `on_time` | number (integer) | Orders on time |
| D | `complete` | number (integer) | Orders with nothing missing |
| E | `undamaged` | number (integer) | Orders without damage |
| F | `correct_invoice` | number (integer) | Orders with a correct invoice |

## Answer sheet

Fill the highlighted cells **A2:D7** of the `Answer` sheet with formulas. Row 1 already holds the labels. One answer row per row of `hubs`; `hub` is a reference to `hubs!A2`, `hubs!A3`…

## Requirements

- `perfect_rate` = **product** of the four step rates (step ÷ `orders`), 4 decimals. This supposes that failures are independent.
- `perfect_orders` = `orders` × `perfect_rate`, 0 decimals.
- `weakest_step` = header of the step with the **lowest** value, for example `on_time`.

## Output

Answer table (range A1:D7), exact column names in this order:

| # | Column | Description |
|---|---|---|
| 1 | `hub` | Hub |
| 2 | `perfect_rate` | 4 decimals |
| 3 | `perfect_orders` | estimated orders, 0 decimals |
| 4 | `weakest_step` | column name of the weakest step |

**Row order:** Rows follow the data sheet (Answer row 2 = data row 2).

## Example output on the sample data (6/6 rows)

| hub | perfect_rate | perfect_orders | weakest_step |
|---|---|---|---|
| Ha Noi | 0.737 | 2185 | complete |
| Hai Phong | 0.7372 | 570 | on_time |
| Da Nang | 0.7244 | 1485 | complete |
| Hue | 0.7132 | 735 | correct_invoice |
| Can Tho | 0.7803 | 1698 | on_time |
| Ho Chi Minh | 0.7398 | 1650 | undamaged |

## Notes

- There are 3 test cases with the same layout (same number of rows) but different values; your formulas are recalculated on all three. Test case *n* focuses on requirement *n* above, and its data is chosen to expose the usual mistake for that requirement.
- Reference cells instead of typing numbers: typed numbers can only match one dataset.
- Required functions: `INDEX`, `MATCH` (an answer that does not use them is not accepted, even if the numbers match).
- Numbers are compared with a tolerance of 0.000001; round only where asked (`ROUND`).
