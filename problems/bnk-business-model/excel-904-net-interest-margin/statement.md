# Net Interest Margin

> Topic: **How a Bank Makes Money** · Difficulty: **medium** · Tool: **Excel (formulas)**

## Context

You are a Data Analyst at **Sen Bank**, a (fictional) retail bank. NIM is the first number investors read in a bank report: how much interest the bank keeps for each unit of money that earns interest.

## Data

**Sheet `book`** — 7 items in rows 2-8

| Column | Name | Type | Description |
|---|---|---|---|
| A | `item` | text | Balance sheet item |
| B | `kind` | text | earning_asset, other_asset or liability |
| C | `avg_balance` | number (integer) | Average balance (billion VND) |
| D | `interest` | number (2 decimals) | Interest received (assets) or paid (liabilities) in the period |

**Sheet `settings`** — one row (row 2)

| Column | Name | Type | Description |
|---|---|---|---|
| A | `months` | number (integer) | Length of the period in months |

## Answer sheet

Fill the highlighted cells **A2:D2** of the `Answer` sheet with formulas. Row 1 already holds the labels.

## Requirements

- `net_interest_income` = interest of the `earning_asset` rows − interest of the `liability` rows.
- Every rate is **annualised**: × 12 ÷ `months`. `asset_yield` and `cost_of_funds` use their own interest and balance.
- `nim` = annualised net interest income ÷ average balance of the **earning assets** only.

## Output

Answer table (range A1:D2), exact column names in this order:

| # | Column | Description |
|---|---|---|
| 1 | `net_interest_income` | interest received − interest paid, 1 decimal |
| 2 | `nim` | annualised NIM, 4 decimals |
| 3 | `asset_yield` | annualised yield of the earning assets, 4 decimals |
| 4 | `cost_of_funds` | annualised cost of the liabilities, 4 decimals |

**Row order:** One row (row 2).

## Example output on the sample data (1/1 rows)

| net_interest_income | nim | asset_yield | cost_of_funds |
|---|---|---|---|
| 221.5 | 0.0557 | 0.0917 | 0.0373 |

## Notes

- There are 3 test cases with the same layout (same number of rows) but different values; your formulas are recalculated on all three. Test case *n* focuses on requirement *n* above, and its data is chosen to expose the usual mistake for that requirement.
- Reference cells instead of typing numbers: typed numbers can only match one dataset.
- Required functions: `SUMIFS` (an answer that does not use them is not accepted, even if the numbers match).
- Numbers are compared with a tolerance of 0.000001; round only where asked (`ROUND`).
