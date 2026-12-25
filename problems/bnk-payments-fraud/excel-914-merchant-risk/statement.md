# Merchant Risk: Chargebacks and Basis Points

> Topic: **Payments and Fraud** · Difficulty: **easy** · Tool: **Excel (formulas)**

## Context

You are a Data Analyst at **Sen Bank**, a (fictional) retail bank. Card networks fine a bank when one of its merchants has too many disputes. Two indicators are checked every month.

## Data

**Sheet `merchants`** — 7 groups in rows 2-8

| Column | Name | Type | Description |
|---|---|---|---|
| A | `merchant` | text | Merchant group |
| B | `transactions` | number (integer) | Number of payments |
| C | `volume` | number (integer) | Payment value (million VND) |
| D | `chargebacks` | number (integer) | Payments disputed by the customer |
| E | `fraud_amount` | number (2 decimals) | Confirmed fraud (million VND) |

**Sheet `settings`** — one row (row 2)

| Column | Name | Type | Description |
|---|---|---|---|
| A | `max_chargeback` | numeric(8,4) | Highest chargeback rate (0.01 = 1%) |
| B | `max_bp` | number (integer) | Highest fraud rate in basis points |

## Answer sheet

Fill the highlighted cells **A2:D8** of the `Answer` sheet with formulas. Row 1 already holds the labels. One answer row per row of `merchants`; `merchant` is a reference to `merchants!A2`, `merchants!A3`…

## Requirements

- `chargeback_rate` = `chargebacks` ÷ number of `transactions`, 4 decimals.
- `fraud_bp` = `fraud_amount` ÷ `volume` in **basis points** (1 bp = 0.01%), 1 decimal.
- `status` = `Alert` when **at least one** indicator is above its limit, else `OK`.

## Output

Answer table (range A1:D8), exact column names in this order:

| # | Column | Description |
|---|---|---|
| 1 | `merchant` | Merchant group |
| 2 | `chargeback_rate` | chargebacks ÷ payments, 4 decimals |
| 3 | `fraud_bp` | basis points, 1 decimal |
| 4 | `status` | Alert or OK |

**Row order:** Rows follow the data sheet (Answer row 2 = data row 2).

## Example output on the sample data (7/7 rows)

| merchant | chargeback_rate | fraud_bp | status |
|---|---|---|---|
| Travel | 0.005 | 15 | OK |
| Games | 0.016 | 5 | Alert |
| Fashion | 0.0011 | 15 | OK |
| Grocery | 0.0011 | 4 | OK |
| Tickets | 0.003 | 9 | OK |
| Phones | 0.002 | 45 | Alert |
| Books | 0.0051 | 9 | OK |

## Notes

- There are 3 test cases with the same layout (same number of rows) but different values; your formulas are recalculated on all three. Test case *n* focuses on requirement *n* above, and its data is chosen to expose the usual mistake for that requirement.
- Reference cells instead of typing numbers: typed numbers can only match one dataset.
- Required functions: `ROUND`, `OR` (an answer that does not use them is not accepted, even if the numbers match).
- Numbers are compared with a tolerance of 0.000001; round only where asked (`ROUND`).
