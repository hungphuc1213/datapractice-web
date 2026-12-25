# Exponential Smoothing

> Topic: **Demand Forecasting** · Difficulty: **medium** · Tool: **Excel (formulas)**

## Context

You are a Data Analyst at **Vela Express**, a (fictional) logistics company. A moving average forgets old months suddenly. Exponential smoothing forgets them slowly, with one parameter: alpha.

## Data

**Sheet `demand`** — 12 months in rows 2-13

| Column | Name | Type | Description |
|---|---|---|---|
| A | `month` | date | First day of the month |
| B | `units` | number (integer) | Parcels shipped |

**Sheet `settings`** — one row (row 2)

| Column | Name | Type | Description |
|---|---|---|---|
| A | `alpha` | numeric(8,4) | Weight of the newest month (0.3 = 30%) |

## Answer sheet

Fill the highlighted cells **A2:C12** of the `Answer` sheet with formulas. Row 1 already holds the labels. Row 2 is February (`demand!A3`). Its forecast is simply the actual of January.

## Requirements

- From March: `forecast` = `alpha` × **actual of the month before** + (1 − `alpha`) × **forecast of the month before**, 1 decimal.
- Never use the actual of the month you are forecasting.
- `alpha` is one setting for all months. `error` = `forecast` − actual, 1 decimal.

## Output

Answer table (range A1:C12), exact column names in this order:

| # | Column | Description |
|---|---|---|
| 1 | `month` | February to December |
| 2 | `forecast` | 1 decimal |
| 3 | `error` | forecast − actual, 1 decimal |

**Row order:** February to December, one row per month.

## Example output on the sample data (11/11 rows)

| month | forecast | error |
|---|---|---|
| 2026-02-01 | 380 | -2 |
| 2026-03-01 | 380.6 | -141.4 |
| 2026-04-01 | 423 | -119 |
| 2026-05-01 | 458.7 | 32.7 |
| 2026-06-01 | 448.9 | 56.9 |
| 2026-07-01 | 431.8 | -93.2 |
| 2026-08-01 | 459.8 | -135.2 |
| 2026-09-01 | 500.4 | 62.4 |
| 2026-10-01 | 481.7 | -161.3 |
| 2026-11-01 | 530.1 | -36.9 |
| 2026-12-01 | 541.2 | 86.2 |

## Notes

- There are 3 test cases with the same layout (same number of rows) but different values; your formulas are recalculated on all three. Test case *n* focuses on requirement *n* above, and its data is chosen to expose the usual mistake for that requirement.
- Reference cells instead of typing numbers: typed numbers can only match one dataset.
- Required functions: `ROUND` (an answer that does not use them is not accepted, even if the numbers match).
- Numbers are compared with a tolerance of 0.000001; round only where asked (`ROUND`).
