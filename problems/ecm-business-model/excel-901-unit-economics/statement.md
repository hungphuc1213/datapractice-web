# Unit Economics by Channel

> Topic: **How Online Retail Makes Money** · Difficulty: **medium** · Tool: **Excel (formulas)**

## Context

You are a Data Analyst at **Lumo Mart**, a (fictional) online marketplace. The channel with the highest revenue is not always the one that earns money. Compute what one order leaves after all its variable costs.

## Data

**Sheet `channels`** — 6 channels in rows 2-7

| Column | Name | Type | Description |
|---|---|---|---|
| A | `channel` | text | Sales channel |
| B | `orders` | number (integer) | Orders delivered |
| C | `net_revenue` | number (integer) | Net revenue (thousand VND) |
| D | `cogs` | number (integer) | Cost of the goods |
| E | `shipping_cost` | number (integer) | Shipping paid by Lumo Mart |
| F | `payment_fee` | number (integer) | Payment fee |
| G | `marketing_cost` | number (integer) | Marketing spent on the channel |

**Sheet `settings`** — one row (row 2)

| Column | Name | Type | Description |
|---|---|---|---|
| A | `target_margin` | number | Target contribution margin (0.15 = 15%) |

## Answer sheet

Fill the highlighted cells **A2:D7** of the `Answer` sheet with formulas. Row 1 already holds the labels. One answer row per row of `channels`; `channel` is a reference to `channels!A2`, `channels!A3`…

## Requirements

- `cm_per_order` = (net revenue − goods − shipping − payment fee − **marketing**) ÷ `orders`, 2 decimals.
- `cm_pct` = the same contribution margin ÷ `net_revenue`, 4 decimals.
- `verdict`: `Losing` when `cm_per_order` < 0, `Healthy` when `cm_pct` ≥ `target_margin`, otherwise `Thin`.

## Output

Answer table (range A1:D7), exact column names in this order:

| # | Column | Description |
|---|---|---|
| 1 | `channel` | Channel |
| 2 | `cm_per_order` | contribution margin per order, 2 decimals |
| 3 | `cm_pct` | contribution margin ÷ net revenue, 4 decimals |
| 4 | `verdict` | Losing, Thin or Healthy |

**Row order:** Rows follow the data sheet (Answer row 2 = data row 2).

## Example output on the sample data (6/6 rows)

| channel | cm_per_order | cm_pct | verdict |
|---|---|---|---|
| App | -3.9 | -0.0142 | Losing |
| Website | 13.12 | 0.0432 | Thin |
| Social shop | 30.32 | 0.0758 | Thin |
| Partner site | 11.33 | 0.0285 | Thin |
| Store pickup | -15.58 | -0.0487 | Losing |
| Corporate | 13.43 | 0.0605 | Thin |

## Notes

- There are 3 test cases with the same layout (same number of rows) but different values; your formulas are recalculated on all three. Test case *n* focuses on requirement *n* above, and its data is chosen to expose the usual mistake for that requirement.
- Reference cells instead of typing numbers: typed numbers can only match one dataset.
- Required functions: `ROUND` (an answer that does not use them is not accepted, even if the numbers match).
- Numbers are compared with a tolerance of 0.000001; round only where asked (`ROUND`).
