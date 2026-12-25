# Infections against the Benchmark

> Topic: **Quality and Patient Safety** · Difficulty: **medium** · Tool: **Excel (formulas)**

## Context

You are a Data Analyst at **Lam Giang Hospital**, a (fictional) general hospital. The hygiene team can visit two wards this month. Raw numbers always point to the intensive care unit, so compare each ward with others of the same type.

## Data

**Sheet `wards`** — 6 wards in rows 2-7

| Column | Name | Type | Description |
|---|---|---|---|
| A | `ward` | text | Ward |
| B | `patient_days` | number (integer) | Patient days in the year |
| C | `infections` | number (integer) | Hospital-acquired infections |
| D | `benchmark` | numeric(8,4) | Usual infections per 1,000 patient days in wards of this type |

## Answer sheet

Fill the highlighted cells **A2:F7** of the `Answer` sheet with formulas. Row 1 already holds the labels. One answer row per row of `wards`; `ward` is a reference to `wards!A2`, `wards!A3`…

## Requirements

- `rate_per_1000` = infections / patient days × 1,000.
- `avoidable` = observed − expected, but never below 0.
- `reading`: fewer than 3 expected cases (rounded value) → `Too few cases`; ratio above 1.25 → `Investigate`; below 0.75 → `Learn from this ward`; otherwise `As expected`.

## Output

Answer table (range A1:F7), exact column names in this order:

| # | Column | Description |
|---|---|---|
| 1 | `ward` | Ward |
| 2 | `rate_per_1000` | infections per 1,000 patient days, 2 decimals |
| 3 | `expected` | expected infections, 1 decimal |
| 4 | `ratio` | observed ÷ expected (unrounded), 2 decimals |
| 5 | `avoidable` | infections above the expected number, not below 0, 1 decimal |
| 6 | `reading` | `Too few cases`, `Investigate`, `Learn from this ward` or `As expected` |

**Row order:** Rows follow the data sheet (Answer row 2 = data row 2).

## Example output on the sample data (6/6 rows)

| ward | rate_per_1000 | expected | ratio | avoidable | reading |
|---|---|---|---|---|---|
| ICU | 3.49 | 9.2 | 0.87 | 0 | As expected |
| Internal | 2.38 | 6.9 | 1.58 | 4.1 | Investigate |
| Maternity | 0 | 0.3 | 0 | 0 | Too few cases |
| Surgery | 1.88 | 5.3 | 0.94 | 0 | As expected |
| Urology | 3.93 | 1 | 1.96 | 1 | Too few cases |
| Neurology | 0.99 | 3.6 | 0.55 | 0 | Learn from this ward |

## Notes

- There are 3 test cases with the same layout (same number of rows) but different values; your formulas are recalculated on all three. Test case *n* focuses on requirement *n* above, and its data is chosen to expose the usual mistake for that requirement.
- Reference cells instead of typing numbers: typed numbers can only match one dataset.
- Required functions: `ROUND`, `IF` (an answer that does not use them is not accepted, even if the numbers match).
- Numbers are compared with a tolerance of 0.000001; round only where asked (`ROUND`).
