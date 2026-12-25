# A Three-Month Moving Average Forecast

> Topic: **Demand Forecasting** · Difficulty: **easy** · Tool: **Excel (formulas)**

## Context

You are a Data Analyst at **Vela Express**, a (fictional) logistics company. Next month's number of drivers depends on the number of parcels. Start with the simplest honest forecast and measure how wrong it is.

## Data

**Sheet `demand`** — 12 months in rows 2-13

| Column | Name | Type | Description |
|---|---|---|---|
| A | `month` | date | First day of the month |
| B | `units` | number (integer) | Parcels shipped |

## Answer sheet

Fill the highlighted cells **A2:D10** of the `Answer` sheet with formulas. Row 1 already holds the labels. Row 2 is April: the first month that has three months before it.

## Requirements

- `forecast` = average of the **three previous** months, 1 decimal. The forecast of April uses January to March.
- `error` = `forecast` − actual, 1 decimal: positive means too many drivers were planned.
- `abs_pct_error` = absolute value of `error` ÷ **actual** units, 4 decimals.

## Output

Answer table (range A1:D10), exact column names in this order:

| # | Column | Description |
|---|---|---|
| 1 | `month` | April to December (`demand!A5`…) |
| 2 | `forecast` | mean of the three months before, 1 decimal |
| 3 | `error` | forecast − actual, 1 decimal |
| 4 | `abs_pct_error` | |error| ÷ actual, 4 decimals |

**Row order:** April to December, one row per month.

## Example output on the sample data (9/9 rows)

| month | forecast | error | abs_pct_error |
|---|---|---|---|
| 2026-04-01 | 351.7 | -67.3 | 0.1606 |
| 2026-05-01 | 349.7 | 65.7 | 0.2313 |
| 2026-06-01 | 328.3 | 8.3 | 0.0259 |
| 2026-07-01 | 341 | 77 | 0.2917 |
| 2026-08-01 | 289.3 | -165.7 | 0.3642 |
| 2026-09-01 | 346.3 | 5.3 | 0.0155 |
| 2026-10-01 | 353.3 | 2.3 | 0.0066 |
| 2026-11-01 | 382.3 | -9.7 | 0.0247 |
| 2026-12-01 | 361.3 | 5.3 | 0.0149 |

## Notes

- There are 3 test cases with the same layout (same number of rows) but different values; your formulas are recalculated on all three. Test case *n* focuses on requirement *n* above, and its data is chosen to expose the usual mistake for that requirement.
- Reference cells instead of typing numbers: typed numbers can only match one dataset.
- Required functions: `AVERAGE`, `ABS` (an answer that does not use them is not accepted, even if the numbers match).
- Numbers are compared with a tolerance of 0.000001; round only where asked (`ROUND`).
