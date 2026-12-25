# Price Effect or Volume Effect?

> Topic: **How Online Retail Makes Money** · Difficulty: **easy** · Tool: **Excel (formulas)**

## Context

You are a Data Analyst at **Lumo Mart**, a (fictional) online marketplace. Revenue moved. The category manager asks the usual question: did we sell more, or did we only change the price?

## Data

**Sheet `sales`** — 6 products in rows 2-7

| Column | Name | Type | Description |
|---|---|---|---|
| A | `product` | text | Product |
| B | `price_before` | number (integer) | Price last month (thousand VND) |
| C | `units_before` | number (integer) | Units last month |
| D | `price_after` | number (integer) | Price this month |
| E | `units_after` | number (integer) | Units this month |

## Answer sheet

Fill the highlighted cells **A2:E7** of the `Answer` sheet with formulas. Row 1 already holds the labels. One answer row per row of `sales`; `product` is a reference to `sales!A2`, `sales!A3`…

## Requirements

- `volume_effect` = change in units × the **old** price.
- `price_effect` = change in price × the **new** units. Both effects add up to `revenue_change`.
- `main_driver` = the effect with the larger size, whatever its sign.

## Output

Answer table (range A1:E7), exact column names in this order:

| # | Column | Description |
|---|---|---|
| 1 | `product` | Product |
| 2 | `revenue_change` | revenue this month − last month |
| 3 | `volume_effect` | change caused by the units |
| 4 | `price_effect` | change caused by the price |
| 5 | `main_driver` | Price or Volume |

**Row order:** Rows follow the data sheet (Answer row 2 = data row 2).

## Example output on the sample data (6/6 rows)

| product | revenue_change | volume_effect | price_effect | main_driver |
|---|---|---|---|---|
| Coffee | 7455 | 3120 | 4335 | Price |
| Tea | 22168 | 7930 | 14238 | Price |
| Snacks | -3080 | -3450 | 370 | Volume |
| Milk | -4890 | -3450 | -1440 | Volume |
| Juice | 25650 | 11160 | 14490 | Price |
| Noodles | -6444 | -2640 | -3804 | Price |

## Notes

- There are 3 test cases with the same layout (same number of rows) but different values; your formulas are recalculated on all three. Test case *n* focuses on requirement *n* above, and its data is chosen to expose the usual mistake for that requirement.
- Reference cells instead of typing numbers: typed numbers can only match one dataset.
- Required functions: `ABS`, `IF` (an answer that does not use them is not accepted, even if the numbers match).
- Numbers are compared with a tolerance of 0.000001; round only where asked (`ROUND`).
