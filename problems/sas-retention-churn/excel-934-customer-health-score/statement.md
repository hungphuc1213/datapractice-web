# Customer Health Score

> Topic: **Retention and Churn** · Difficulty: **medium** · Tool: **Excel (formulas)**

## Context

You are a Product Analyst at **Nodara**, a (fictional) project-management app sold by subscription. The customer-success team can call two customers a day. One score per account tells them where to start, and the weakest area tells them what to talk about.

## Data

**Sheet `accounts`** — 6 accounts in rows 2-7

| Column | Name | Type | Description |
|---|---|---|---|
| A | `account` | text | Customer account |
| B | `usage` | number (integer) | Usage, 0-100 |
| C | `support` | number (integer) | Support experience, 0-100 |
| D | `payment` | number (integer) | Payment discipline, 0-100 |
| E | `mrr` | number (integer) | MRR (thousand VND) |

**Sheet `weights`** — one row (row 2)

| Column | Name | Type | Description |
|---|---|---|---|
| A | `usage_w` | numeric(8,4) | Weight of usage |
| B | `support_w` | numeric(8,4) | Weight of support |
| C | `payment_w` | numeric(8,4) | Weight of payment |

## Answer sheet

Fill the highlighted cells **A2:E7** of the `Answer` sheet with formulas. Row 1 already holds the labels. One answer row per row of `accounts`; `account` is a reference to `accounts!A2`, `accounts!A3`…

## Requirements

- `score` = Σ area × its weight, 1 decimal.
- Fix the weights, so that every row uses row 2 of `weights`.
- `level` follows the score: 70 or more → `Healthy`, 45 or more → `Watch`, below → `At risk`. On a tie, `lowest_area` is the first area from left to right.

## Output

Answer table (range A1:E7), exact column names in this order:

| # | Column | Description |
|---|---|---|
| 1 | `account` | Customer account |
| 2 | `score` | weighted score, 1 decimal |
| 3 | `level` | `Healthy`, `Watch` or `At risk` |
| 4 | `lowest_area` | `Usage`, `Support` or `Payment` |
| 5 | `mrr_at_risk` | MRR when the level is At risk, otherwise 0 |

**Row order:** Rows follow the data sheet (Answer row 2 = data row 2).

## Example output on the sample data (6/6 rows)

| account | score | level | lowest_area | mrr_at_risk |
|---|---|---|---|---|
| Lumi Studio | 94.9 | Healthy | Support | 0 |
| Bright Dental | 38.3 | At risk | Support | 6500 |
| Hoang Gia Foods | 54.7 | Watch | Usage | 0 |
| Pixel Forge | 69.9 | Watch | Support | 0 |
| Song Hong Travel | 32.9 | At risk | Usage | 3700 |
| Vela Bikes | 65.9 | Watch | Support | 0 |

## Notes

- There are 3 test cases with the same layout (same number of rows) but different values; your formulas are recalculated on all three. Test case *n* focuses on requirement *n* above, and its data is chosen to expose the usual mistake for that requirement.
- Reference cells instead of typing numbers: typed numbers can only match one dataset.
- Required functions: `SUMPRODUCT`, `IF` (an answer that does not use them is not accepted, even if the numbers match).
- Numbers are compared with a tolerance of 0.000001; round only where asked (`ROUND`).
