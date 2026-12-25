# Building a Loan Repayment Schedule

> Topic: **How a Bank Makes Money** · Difficulty: **medium** · Tool: **Excel (formulas)**

## Context

You are a Data Analyst at **Sen Bank**, a (fictional) retail bank. A customer asks why the first payments contain so much interest. Build the schedule and the answer becomes visible.

## Data

**Sheet `loan`** — one row (row 2)

| Column | Name | Type | Description |
|---|---|---|---|
| A | `principal` | number (integer) | Amount borrowed (thousand VND) |
| B | `annual_rate` | numeric(8,4) | Yearly interest rate (0.12 = 12%) |
| C | `months` | number (integer) | Number of instalments, always 12 |

## Answer sheet

Fill the highlighted cells **A2:E13** of the `Answer` sheet with formulas. Row 1 already holds the labels. Row 2 is month 1. The opening balance of a month is the closing balance of the month before.

## Requirements

- Monthly rate = `annual_rate` ÷ 12. `payment` of months 1 to 11 = the constant payment given by `PMT`, 0 decimals, shown as a positive number.
- `interest` = **opening balance** of the month × monthly rate, 0 decimals. `principal_paid` = `payment` − `interest`.
- In month 12 the payment = opening balance + interest, so that `closing_balance` is exactly 0.

## Output

Answer table (range A1:E13), exact column names in this order:

| # | Column | Description |
|---|---|---|
| 1 | `month_no` | 1 to 12 |
| 2 | `payment` | amount paid, 0 decimals |
| 3 | `interest` | interest part, 0 decimals |
| 4 | `principal_paid` | principal part |
| 5 | `closing_balance` | still owed after the payment |

**Row order:** Month 1 to 12, one row per month.

## Example output on the sample data (12/12 rows)

| month_no | payment | interest | principal_paid | closing_balance |
|---|---|---|---|---|
| 1 | 8549 | 1140 | 7409 | 87608 |
| 2 | 8549 | 1051 | 7498 | 80110 |
| 3 | 8549 | 961 | 7588 | 72522 |
| 4 | 8549 | 870 | 7679 | 64843 |
| 5 | 8549 | 778 | 7771 | 57072 |
| 6 | 8549 | 685 | 7864 | 49208 |
| 7 | 8549 | 590 | 7959 | 41249 |
| 8 | 8549 | 495 | 8054 | 33195 |
| 9 | 8549 | 398 | 8151 | 25044 |
| 10 | 8549 | 301 | 8248 | 16796 |
| 11 | 8549 | 202 | 8347 | 8449 |
| 12 | 8550 | 101 | 8449 | 0 |

## Notes

- There are 3 test cases with the same layout (same number of rows) but different values; your formulas are recalculated on all three. Test case *n* focuses on requirement *n* above, and its data is chosen to expose the usual mistake for that requirement.
- Reference cells instead of typing numbers: typed numbers can only match one dataset.
- Required functions: `PMT`, `ROUND` (an answer that does not use them is not accepted, even if the numbers match).
- Numbers are compared with a tolerance of 0.000001; round only where asked (`ROUND`).
