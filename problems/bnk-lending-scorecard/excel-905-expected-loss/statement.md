# Expected Loss = PD × LGD × EAD

> Topic: **Lending Decisions and Scorecards** · Difficulty: **medium** · Tool: **Excel (formulas)**

## Context

You are a Data Analyst at **Sen Bank**, a (fictional) retail bank. Before pricing a loan, the bank estimates how much it will lose on average. That number is the expected loss.

## Data

**Sheet `loans`** — 8 loans in rows 2-9

| Column | Name | Type | Description |
|---|---|---|---|
| A | `loan` | text | Loan |
| B | `credit_limit` | number (integer) | Credit limit (million VND) |
| C | `drawn` | number (integer) | Amount already used |
| D | `pd` | number | Probability of default in 12 months |
| E | `collateral` | number (integer) | Market value of the collateral, 0 = none |

**Sheet `settings`** — one row (row 2)

| Column | Name | Type | Description |
|---|---|---|---|
| A | `ccf` | number | Credit conversion factor: share of the unused limit drawn before default |
| B | `haircut` | number | Value lost when the collateral is sold (0.3 = 30%) |

## Answer sheet

Fill the highlighted cells **A2:D9** of the `Answer` sheet with formulas. Row 1 already holds the labels. One answer row per row of `loans`; `loan` is a reference to `loans!A2`, `loans!A3`…

## Requirements

- `ead` = `drawn` + `ccf` × unused limit (`credit_limit` − `drawn`).
- `lgd` = 1 − recovered value ÷ `ead`, 4 decimals, and never below **0**.
- Recovered value = `collateral` × (1 − `haircut`). `expected_loss` = `pd` × `lgd` (rounded) × `ead`, 2 decimals.

## Output

Answer table (range A1:D9), exact column names in this order:

| # | Column | Description |
|---|---|---|
| 1 | `loan` | Loan |
| 2 | `ead` | exposure at default |
| 3 | `lgd` | share lost after selling the collateral, 4 decimals |
| 4 | `expected_loss` | PD × LGD × EAD, 2 decimals |

**Row order:** Rows follow the data sheet (Answer row 2 = data row 2).

## Example output on the sample data (8/8 rows)

| loan | ead | lgd | expected_loss |
|---|---|---|---|
| L-101 | 260 | 0.5854 | 12.18 |
| L-102 | 640 | 1 | 25.6 |
| L-103 | 460 | 1 | 69 |
| L-104 | 280 | 1 | 22.4 |
| L-105 | 300 | 1 | 7.5 |
| L-106 | 705 | 1 | 105.75 |
| L-107 | 670 | 1 | 6.7 |
| L-108 | 345 | 1 | 13.8 |

## Notes

- There are 3 test cases with the same layout (same number of rows) but different values; your formulas are recalculated on all three. Test case *n* focuses on requirement *n* above, and its data is chosen to expose the usual mistake for that requirement.
- Reference cells instead of typing numbers: typed numbers can only match one dataset.
- Required functions: `MAX`, `ROUND` (an answer that does not use them is not accepted, even if the numbers match).
- Numbers are compared with a tolerance of 0.000001; round only where asked (`ROUND`).
