# Seller Scorecard

> Topic: **Returns and Seller Quality** · Difficulty: **medium** · Tool: **Excel (formulas)**

## Context

You are a Data Analyst at **Lumo Mart**, a (fictional) online marketplace. Customers blame Lumo Mart when a seller ships late. The marketplace team applies the same three rules to every seller.

## Data

**Sheet `sellers`** — 8 sellers in rows 2-9

| Column | Name | Type | Description |
|---|---|---|---|
| A | `seller` | text | Seller |
| B | `orders` | number (integer) | Orders received |
| C | `cancelled` | number (integer) | Orders cancelled by the seller |
| D | `late` | number (integer) | Orders shipped late |
| E | `rating` | number | Average rating, 1 to 5 |

**Sheet `settings`** — one row (row 2)

| Column | Name | Type | Description |
|---|---|---|---|
| A | `max_late` | number | Highest late rate allowed |
| B | `max_cancel` | number | Highest cancel rate allowed |
| C | `min_rating` | number | Lowest rating allowed |

## Answer sheet

Fill the highlighted cells **A2:E9** of the `Answer` sheet with formulas. Row 1 already holds the labels. One answer row per row of `sellers`; `seller` is a reference to `sellers!A2`, `sellers!A3`…

## Requirements

- `late_rate` = `late` ÷ orders **really shipped** (`orders` − `cancelled`); `cancel_rate` = `cancelled` ÷ `orders`; 4 decimals.
- `breaches` counts the broken rules: late rate **above** `max_late`, cancel rate **above** `max_cancel`, rating **below** `min_rating`. Exactly on the limit is allowed.
- All limits come from `settings`, the same row for every seller. `action`: 0 → `Keep`, 1 → `Coach`, 2 or 3 → `Suspend ads`.

## Output

Answer table (range A1:E9), exact column names in this order:

| # | Column | Description |
|---|---|---|
| 1 | `seller` | Seller |
| 2 | `late_rate` | late ÷ shipped orders, 4 decimals |
| 3 | `cancel_rate` | cancelled ÷ orders, 4 decimals |
| 4 | `breaches` | rules broken, 0 to 3 |
| 5 | `action` | Keep, Coach or Suspend ads |

**Row order:** Rows follow the data sheet (Answer row 2 = data row 2).

## Example output on the sample data (8/8 rows)

| seller | late_rate | cancel_rate | breaches | action |
|---|---|---|---|---|
| Seller A | 0.0081 | 0.0289 | 1 | Coach |
| Seller B | 0.0395 | 0.0484 | 1 | Coach |
| Seller C | 0.029 | 0.0282 | 2 | Suspend ads |
| Seller D | 0.0781 | 0.0486 | 2 | Suspend ads |
| Seller E | 0.0288 | 0.0291 | 1 | Coach |
| Seller F | 0.0295 | 0.03 | 2 | Suspend ads |
| Seller G | 0.079 | 0.0495 | 3 | Suspend ads |
| Seller H | 0.0099 | 0.0289 | 1 | Coach |

## Notes

- There are 3 test cases with the same layout (same number of rows) but different values; your formulas are recalculated on all three. Test case *n* focuses on requirement *n* above, and its data is chosen to expose the usual mistake for that requirement.
- Reference cells instead of typing numbers: typed numbers can only match one dataset.
- Required functions: `ROUND`, `IF` (an answer that does not use them is not accepted, even if the numbers match).
- Numbers are compared with a tolerance of 0.000001; round only where asked (`ROUND`).
