# Label Every MRR Change

> Topic: **Subscription Revenue and MRR** · Difficulty: **easy** · Tool: **Excel (formulas)**

## Context

You are a Product Analyst at **Nodara**, a (fictional) project-management app sold by subscription. Finance sends the MRR of two months. Before anyone adds up new business and churn, each account needs the right label.

## Data

**Sheet `accounts`** — 6 accounts in rows 2-7

| Column | Name | Type | Description |
|---|---|---|---|
| A | `account` | text | Customer account |
| B | `mrr_may` | number (integer) | MRR in May (thousand VND), 0 = not a customer |
| C | `mrr_june` | number (integer) | MRR in June (thousand VND), 0 = no longer a customer |

## Answer sheet

Fill the highlighted cells **A2:E7** of the `Answer` sheet with formulas. Row 1 already holds the labels. One answer row per row of `accounts`; `account` is a reference to `accounts!A2`, `accounts!A3`…

## Requirements

- `movement`: 0 in May → `New`; 0 in June → `Churn`; higher → `Expansion`; lower → `Contraction`; equal → `No change`.
- `retained` is the smaller of the two MRR values. A new account retained nothing, and an increase does not count.
- `arr_june` = MRR of June × 12.

## Output

Answer table (range A1:E7), exact column names in this order:

| # | Column | Description |
|---|---|---|
| 1 | `account` | Customer account |
| 2 | `change` | June − May |
| 3 | `movement` | `New`, `Churn`, `Expansion`, `Contraction` or `No change` |
| 4 | `arr_june` | MRR of June × 12 |
| 5 | `retained` | part of the May MRR that is still there |

**Row order:** Rows follow the data sheet (Answer row 2 = data row 2).

## Example output on the sample data (6/6 rows)

| account | change | movement | arr_june | retained |
|---|---|---|---|---|
| Lumi Studio | 700 | Expansion | 76800 | 5700 |
| Bright Dental | -4800 | Churn | 0 | 0 |
| Hoang Gia Foods | 1500 | New | 18000 | 0 |
| Pixel Forge | -300 | Contraction | 26400 | 2200 |
| Song Hong Travel | 0 | No change | 70800 | 5900 |
| Vela Bikes | 1000 | Expansion | 36000 | 2000 |

## Notes

- There are 3 test cases with the same layout (same number of rows) but different values; your formulas are recalculated on all three. Test case *n* focuses on requirement *n* above, and its data is chosen to expose the usual mistake for that requirement.
- Reference cells instead of typing numbers: typed numbers can only match one dataset.
- Required functions: `IF` (an answer that does not use them is not accepted, even if the numbers match).
- Numbers are compared with a tolerance of 0.000001; round only where asked (`ROUND`).
