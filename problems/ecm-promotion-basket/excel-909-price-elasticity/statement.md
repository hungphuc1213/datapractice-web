# Price Elasticity

> Topic: **Promotions and Market Basket** · Difficulty: **medium** · Tool: **Excel (formulas)**

## Context

You are a Data Analyst at **Lumo Mart**, a (fictional) online marketplace. A price test ran on six products. If customers react strongly, a lower price increases revenue. If not, the discount is simply a gift.

## Data

**Sheet `tests`** — 6 products in rows 2-7

| Column | Name | Type | Description |
|---|---|---|---|
| A | `product` | text | Product |
| B | `old_price` | number (integer) | Price before the test (thousand VND) |
| C | `new_price` | number (integer) | Price during the test |
| D | `old_units` | number (integer) | Units before |
| E | `new_units` | number (integer) | Units during |

## Answer sheet

Fill the highlighted cells **A2:E7** of the `Answer` sheet with formulas. Row 1 already holds the labels. One answer row per row of `tests`; `product` is a reference to `tests!A2`, `tests!A3`…

## Requirements

- Changes use the **midpoint**: (new − old) ÷ average of old and new, 4 decimals.
- `elasticity` = `units_change` ÷ `price_change` (rounded values), 2 decimals.
- `verdict` = `Elastic` when the **size** of the elasticity is above 1, else `Inelastic`.

## Output

Answer table (range A1:E7), exact column names in this order:

| # | Column | Description |
|---|---|---|
| 1 | `product` | Product |
| 2 | `price_change` | change ÷ midpoint, 4 decimals |
| 3 | `units_change` | change ÷ midpoint, 4 decimals |
| 4 | `elasticity` | units change ÷ price change, 2 decimals |
| 5 | `verdict` | Elastic or Inelastic |

**Row order:** Rows follow the data sheet (Answer row 2 = data row 2).

## Example output on the sample data (6/6 rows)

| product | price_change | units_change | elasticity | verdict |
|---|---|---|---|---|
| Rice | -0.2661 | 0.0997 | -0.37 | Inelastic |
| Shampoo | -0.1654 | 0.2253 | -1.36 | Elastic |
| Chocolate | -0.1261 | 0.2225 | -1.76 | Elastic |
| Detergent | -0.2963 | 0.1818 | -0.61 | Inelastic |
| Perfume | -0.1538 | 0.2692 | -1.75 | Elastic |
| Batteries | -0.1647 | 0.0711 | -0.43 | Inelastic |

## Notes

- There are 3 test cases with the same layout (same number of rows) but different values; your formulas are recalculated on all three. Test case *n* focuses on requirement *n* above, and its data is chosen to expose the usual mistake for that requirement.
- Reference cells instead of typing numbers: typed numbers can only match one dataset.
- Required functions: `ROUND`, `ABS` (an answer that does not use them is not accepted, even if the numbers match).
- Numbers are compared with a tolerance of 0.000001; round only where asked (`ROUND`).
