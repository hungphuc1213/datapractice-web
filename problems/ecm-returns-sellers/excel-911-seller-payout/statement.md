# Weekly Seller Payout

> Topic: **Returns and Seller Quality** · Difficulty: **easy** · Tool: **Excel (formulas)**

## Context

You are a Data Analyst at **Lumo Mart**, a (fictional) online marketplace. Every Monday the marketplace pays its sellers. One wrong formula means hundreds of angry messages.

## Data

**Sheet `sellers`** — 7 sellers in rows 2-8

| Column | Name | Type | Description |
|---|---|---|---|
| A | `seller` | text | Seller |
| B | `gmv` | number (integer) | Delivered value (thousand VND) |
| C | `refunds` | number (integer) | Refunds of the week |
| D | `commission_rate` | numeric(8,4) | Commission (0.08 = 8%) |
| E | `late_orders` | number (integer) | Orders shipped late |

**Sheet `settings`** — one row (row 2)

| Column | Name | Type | Description |
|---|---|---|---|
| A | `fee_per_late` | number (integer) | Fee per late order |
| B | `fee_cap` | number (integer) | Highest late fee per week |
| C | `min_payout` | number (integer) | Smallest amount transferred |

## Answer sheet

Fill the highlighted cells **A2:E8** of the `Answer` sheet with formulas. Row 1 already holds the labels. One answer row per row of `sellers`; `seller` is a reference to `sellers!A2`, `sellers!A3`…

## Requirements

- `commission` = (`gmv` − `refunds`) × `commission_rate`, 0 decimals.
- `late_fee` = `late_orders` × `fee_per_late`, at most `fee_cap`.
- `payout` = `gmv` − `refunds` − `commission` − `late_fee`. `status` = `Pay` when it reaches `min_payout`, else `Hold` (carried to next week).

## Output

Answer table (range A1:E8), exact column names in this order:

| # | Column | Description |
|---|---|---|
| 1 | `seller` | Seller |
| 2 | `commission` | 0 decimals |
| 3 | `late_fee` | capped fee |
| 4 | `payout` | amount owed to the seller |
| 5 | `status` | Pay or Hold |

**Row order:** Rows follow the data sheet (Answer row 2 = data row 2).

## Example output on the sample data (7/7 rows)

| seller | commission | late_fee | payout | status |
|---|---|---|---|---|
| Seller A | 174 | 100 | 1902 | Pay |
| Seller B | 706 | 0 | 5176 | Pay |
| Seller C | 422 | 150 | 2943 | Pay |
| Seller D | 22 | 50 | 108 | Hold |
| Seller E | 585 | 50 | 4237 | Pay |
| Seller F | 526 | 150 | 5894 | Pay |
| Seller G | 459 | 0 | 5281 | Pay |

## Notes

- There are 3 test cases with the same layout (same number of rows) but different values; your formulas are recalculated on all three. Test case *n* focuses on requirement *n* above, and its data is chosen to expose the usual mistake for that requirement.
- Reference cells instead of typing numbers: typed numbers can only match one dataset.
- Required functions: `MIN`, `ROUND` (an answer that does not use them is not accepted, even if the numbers match).
- Numbers are compared with a tolerance of 0.000001; round only where asked (`ROUND`).
