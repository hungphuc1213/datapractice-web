# What Did the Voucher Really Add?

> Topic: **Attribution and Incrementality** · Difficulty: **medium** · Tool: **Excel (formulas)**

## Context

You are a Data Analyst at **Mira Beauty**, a (fictional) online cosmetics shop. Each campaign kept a random group without the voucher. Now you can calculate what the voucher added, and whether it paid for itself.

## Data

**Sheet `campaigns`** — 6 campaigns in rows 2-7

| Column | Name | Type | Description |
|---|---|---|---|
| A | `campaign` | text | Campaign |
| B | `reached` | number (integer) | Customers reached |
| C | `buyers` | number (integer) | Buyers among them |
| D | `holdout` | number (integer) | Customers in the random holdout |
| E | `holdout_buyers` | number (integer) | Buyers in the holdout |
| F | `cost` | number (integer) | Campaign cost (thousand VND) |

**Sheet `settings`** — one row (row 2)

| Column | Name | Type | Description |
|---|---|---|---|
| A | `margin_per_order` | number (integer) | Contribution per order (thousand VND) |

## Answer sheet

Fill the highlighted cells **A2:E7** of the `Answer` sheet with formulas. Row 1 already holds the labels. One answer row per row of `campaigns`; `campaign` is a reference to `campaigns!A2`, `campaigns!A3`…

## Requirements

- `incremental_orders` = `buyers` − `reached` × rate of the holdout, 0 decimals.
- `cost_per_incremental` divides by the **added** orders. Write `no effect` when there are none.
- `result` = added orders × `margin_per_order` − `cost`.

## Output

Answer table (range A1:E7), exact column names in this order:

| # | Column | Description |
|---|---|---|
| 1 | `campaign` | Campaign |
| 2 | `lift_points` | difference of the two rates in points, 2 decimals |
| 3 | `incremental_orders` | orders added, 0 decimals |
| 4 | `cost_per_incremental` | cost ÷ added orders, 1 decimal, or `no effect` |
| 5 | `result` | added orders × margin − cost |

**Row order:** Rows follow the data sheet (Answer row 2 = data row 2).

## Example output on the sample data (6/6 rows)

| campaign | lift_points | incremental_orders | cost_per_incremental | result |
|---|---|---|---|---|
| Birthday voucher | 0.27 | 20 | 150 | -1200 |
| Free shipping | 1.98 | 152 | 65.8 | 3680 |
| Win-back mail | 1.19 | 94 | 148.9 | -5540 |
| Flash sale | 2.99 | 182 | 104.4 | -2620 |
| New arrival | -0.42 | -24 | no effect | -12160 |
| Loyalty points | 0.59 | 13 | 307.7 | -2830 |

## Notes

- There are 3 test cases with the same layout (same number of rows) but different values; your formulas are recalculated on all three. Test case *n* focuses on requirement *n* above, and its data is chosen to expose the usual mistake for that requirement.
- Reference cells instead of typing numbers: typed numbers can only match one dataset.
- Required functions: `IF`, `ROUND` (an answer that does not use them is not accepted, even if the numbers match).
- Numbers are compared with a tolerance of 0.000001; round only where asked (`ROUND`).
