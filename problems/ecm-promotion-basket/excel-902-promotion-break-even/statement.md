# Did the Promotion Make Money?

> Topic: **Promotions and Market Basket** · Difficulty: **medium** · Tool: **Excel (formulas)**

## Context

You are a Data Analyst at **Lumo Mart**, a (fictional) online marketplace. "Sales doubled!" says the campaign report. You check what really matters: the profit compared with doing nothing.

## Data

**Sheet `promos`** — 6 promotions in rows 2-7

| Column | Name | Type | Description |
|---|---|---|---|
| A | `promo` | text | Promotion |
| B | `baseline_units` | number (integer) | Units expected without promotion |
| C | `promo_units` | number (integer) | Units sold during the promotion |
| D | `normal_price` | number (integer) | Normal price (thousand VND) |
| E | `promo_price` | number (integer) | Promotion price |
| F | `unit_cost` | number (integer) | Cost of one unit |
| G | `fixed_cost` | number (integer) | Banner, staff, setup |

## Answer sheet

Fill the highlighted cells **A2:E7** of the `Answer` sheet with formulas. Row 1 already holds the labels. One answer row per row of `promos`; `promo` is a reference to `promos!A2`, `promos!A3`…

## Requirements

- `incremental_units` = `promo_units` − `baseline_units`.
- `incremental_profit` = `promo_units` × (promotion price − cost) − `baseline_units` × (normal price − cost) − `fixed_cost`.
- `break_even_units` = (baseline profit + `fixed_cost`) ÷ promotion margin per unit, rounded **up** to a whole unit; `worth_it` = `Yes` when `promo_units` reaches it.

## Output

Answer table (range A1:E7), exact column names in this order:

| # | Column | Description |
|---|---|---|
| 1 | `promo` | Promotion |
| 2 | `incremental_units` | extra units thanks to the promotion |
| 3 | `incremental_profit` | profit with the promotion − profit without it |
| 4 | `break_even_units` | smallest number of units that loses nothing |
| 5 | `worth_it` | Yes or No |

**Row order:** Rows follow the data sheet (Answer row 2 = data row 2).

## Example output on the sample data (6/6 rows)

| promo | incremental_units | incremental_profit | break_even_units | worth_it |
|---|---|---|---|---|
| Flash Friday | 232 | 916 | 483 | Yes |
| Buy more | 530 | 9238 | 1184 | Yes |
| Payday | 1403 | 14697 | 1474 | Yes |
| Weekend | 729 | 11107 | 804 | Yes |
| Birthday | 1642 | 91056 | 1153 | Yes |
| Clearance | 1070 | 32960 | 1354 | Yes |

## Notes

- There are 3 test cases with the same layout (same number of rows) but different values; your formulas are recalculated on all three. Test case *n* focuses on requirement *n* above, and its data is chosen to expose the usual mistake for that requirement.
- Reference cells instead of typing numbers: typed numbers can only match one dataset.
- Required functions: `ROUNDUP` (an answer that does not use them is not accepted, even if the numbers match).
- Numbers are compared with a tolerance of 0.000001; round only where asked (`ROUND`).
