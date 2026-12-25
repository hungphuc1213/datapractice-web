# Loan Loss Provisions

> Topic: **Credit Risk and Loan Quality** · Difficulty: **medium** · Tool: **Excel (formulas)**

## Context

You are a Data Analyst at **Sen Bank**, a (fictional) retail bank. At the end of the quarter the bank sets money aside for loans that may not be repaid. The later the payment, the higher the rate.

## Data

**Sheet `loans`** — 9 loans in rows 2-10

| Column | Name | Type | Description |
|---|---|---|---|
| A | `loan` | text | Loan |
| B | `balance` | number (integer) | Outstanding (million VND) |
| C | `dpd` | number (integer) | Days past due |
| D | `collateral` | number (integer) | Accepted value of the collateral |

**Sheet `rates`** — 5 groups in rows 2-6, ascending

| Column | Name | Type | Description |
|---|---|---|---|
| A | `min_dpd` | number (integer) | First day of the group |
| B | `group` | text | Risk group |
| C | `rate` | numeric(8,4) | Provision rate (simplified for this exercise) |

## Answer sheet

Fill the highlighted cells **A2:D10** of the `Answer` sheet with formulas. Row 1 already holds the labels. One answer row per row of `loans`; `loan` is a reference to `loans!A2`, `loans!A3`…

## Requirements

- `risk_group` = the last row of `rates` whose `min_dpd` is **not above** `dpd`. Day 10 is already `Watch`.
- `exposure` = `balance` − `collateral`.
- `exposure` is never below **0**. `provision` = `exposure` × rate of the group, 1 decimal.

## Output

Answer table (range A1:D10), exact column names in this order:

| # | Column | Description |
|---|---|---|
| 1 | `loan` | Loan |
| 2 | `risk_group` | group from `rates` |
| 3 | `exposure` | balance not covered |
| 4 | `provision` | 1 decimal |

**Row order:** Rows follow the data sheet (Answer row 2 = data row 2).

## Example output on the sample data (9/9 rows)

| loan | risk_group | exposure | provision |
|---|---|---|---|
| L-201 | Watch | 780 | 39 |
| L-202 | Watch | 642 | 32.1 |
| L-203 | Watch | 256 | 12.8 |
| L-204 | Substandard | 2880 | 576 |
| L-205 | Substandard | 1308 | 261.6 |
| L-206 | Current | 1122 | 11.2 |
| L-207 | Loss | 2090 | 2090 |
| L-208 | Watch | 2550 | 127.5 |
| L-209 | Doubtful | 270 | 135 |

## Notes

- There are 3 test cases with the same layout (same number of rows) but different values; your formulas are recalculated on all three. Test case *n* focuses on requirement *n* above, and its data is chosen to expose the usual mistake for that requirement.
- Reference cells instead of typing numbers: typed numbers can only match one dataset.
- Required functions: `VLOOKUP`, `MAX` (an answer that does not use them is not accepted, even if the numbers match).
- Numbers are compared with a tolerance of 0.000001; round only where asked (`ROUND`).
