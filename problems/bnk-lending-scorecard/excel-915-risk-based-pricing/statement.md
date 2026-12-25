# Risk-Based Pricing and Affordability

> Topic: **Lending Decisions and Scorecards** · Difficulty: **medium** · Tool: **Excel (formulas)**

## Context

You are a Data Analyst at **Sen Bank**, a (fictional) retail bank. One rate for everybody means that good customers pay for bad ones. The bank prices each loan by its risk, then checks that the customer can afford it.

## Data

**Sheet `applicants`** — 8 customers in rows 2-9

| Column | Name | Type | Description |
|---|---|---|---|
| A | `customer` | text | Customer (invented) |
| B | `income` | number (integer) | Monthly income (million VND) |
| C | `existing_debt` | number (2 decimals) | Monthly payments on other loans |
| D | `new_payment` | number (2 decimals) | Monthly payment of the new loan |
| E | `pd` | numeric(8,4) | Probability of default in one year |
| F | `lgd` | numeric(8,4) | Share lost at default |

**Sheet `settings`** — one row (row 2)

| Column | Name | Type | Description |
|---|---|---|---|
| A | `cost_of_funds` | numeric(8,4) | Interest paid on deposits |
| B | `operating_cost` | numeric(8,4) | Cost of service |
| C | `profit_margin` | numeric(8,4) | Target margin |
| D | `max_dti` | numeric(8,4) | Highest debt-to-income ratio |
| E | `rate_cap` | numeric(8,4) | Highest rate the bank accepts to offer |

## Answer sheet

Fill the highlighted cells **A2:D9** of the `Answer` sheet with formulas. Row 1 already holds the labels. One answer row per row of `applicants`; `customer` is a reference to `applicants!A2`, `applicants!A3`…

## Requirements

- `minimum_rate` = cost of funds + operating cost + margin + expected loss (`pd` × `lgd`), 4 decimals.
- `dti` = **all** monthly debt payments, existing and new, ÷ `income`, 4 decimals.
- `decision` = `Decline` when `dti` is above `max_dti` **or** `minimum_rate` is above `rate_cap`, else `Offer`.

## Output

Answer table (range A1:D9), exact column names in this order:

| # | Column | Description |
|---|---|---|
| 1 | `customer` | Customer |
| 2 | `minimum_rate` | yearly rate, 4 decimals |
| 3 | `dti` | debt-to-income ratio, 4 decimals |
| 4 | `decision` | Offer or Decline |

**Row order:** Rows follow the data sheet (Answer row 2 = data row 2).

## Example output on the sample data (8/8 rows)

| customer | minimum_rate | dti | decision |
|---|---|---|---|
| An | 0.093 | 0.1167 | Offer |
| Binh | 0.093 | 0.2 | Offer |
| Chi | 0.093 | 0.549 | Decline |
| Dung | 0.09 | 0.2 | Offer |
| Giang | 0.111 | 0.3405 | Offer |
| Hoa | 0.177 | 0.1486 | Decline |
| Khanh | 0.09 | 0.22 | Offer |
| Lan | 0.105 | 0.2385 | Offer |

## Notes

- There are 3 test cases with the same layout (same number of rows) but different values; your formulas are recalculated on all three. Test case *n* focuses on requirement *n* above, and its data is chosen to expose the usual mistake for that requirement.
- Reference cells instead of typing numbers: typed numbers can only match one dataset.
- Required functions: `ROUND`, `OR` (an answer that does not use them is not accepted, even if the numbers match).
- Numbers are compared with a tolerance of 0.000001; round only where asked (`ROUND`).
