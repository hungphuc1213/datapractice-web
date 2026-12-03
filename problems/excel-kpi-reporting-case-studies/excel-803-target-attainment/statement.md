# Target Attainment by Store

> Topic: **KPI Reporting & Business Case Studies** · Difficulty: **easy** · Tool: **Excel (formulas)**

## Context

You are the Data Analyst of **BrewBox**, a (fictional) coffee brand with a subscription web shop and 8 stores. The leadership team reviews a KPI pack every month; you build its formulas. Store managers are reviewed on their annual target.

## Data

**Sheet `stores`** — 8 stores in rows 2-9

| Column | Name | Type | Description |
|---|---|---|---|
| A | `store` | text | Store name |
| B | `region` | text | North, Central or South |
| C | `revenue` | number (2 decimals) | Revenue this year (USD) |
| D | `target` | number (2 decimals) | Revenue target this year (USD) |
| E | `cost` | number (2 decimals) | Operating cost this year (USD) |
| F | `last_year_revenue` | number (2 decimals) | Revenue last year (blank = store opened this year) |

## Answer sheet

Fill the highlighted cells **A2:C9** of the `Answer` sheet with formulas. Row 1 already holds the labels. One answer row per store, in the order of the `stores` sheet; `store` is a reference to `stores!A2`, `stores!A3`…

## Requirements

- `attainment` = `revenue` ÷ `target` (1 = 100%).
- `"On target"` from **100%** included (`>= 1`).
- `"Close"` from **90%** included (`>= 0.9`), else `"Behind"`.

## Output

Answer table (range A1:C9), exact column names in this order:

| # | Column | Description |
|---|---|---|
| 1 | `store` | `store` of the same row of `stores` |
| 2 | `attainment` | revenue ÷ target, 4 decimals |
| 3 | `status` | "On target" (>= 100%), "Close" (>= 90%) or "Behind" |

**Row order:** Rows follow the data sheet (Answer row 2 = data row 2).

## Example output on the sample data (8/8 rows)

| store | attainment | status |
|---|---|---|
| Old Quarter | 0.8983 | Behind |
| West Lake | 0.9222 | Close |
| District 1 | 1.0049 | On target |
| Thao Dien | 1.1742 | On target |
| Han Market | 0.8683 | Behind |
| My Khe | 0.9598 | Close |
| Ninh Kieu | 1.0685 | On target |
| Hue Citadel | 1.1302 | On target |

## Notes

- There are 3 test cases with the same layout (same number of rows) but different values; your formulas are recalculated on all three. Test case *n* focuses on requirement *n* above, and its data is chosen to expose the usual mistake for that requirement.
- Reference cells instead of typing numbers: typed numbers can only match one dataset.
- Required functions: `IF`, `ROUND` (an answer that does not use them is not accepted, even if the numbers match).
- Numbers are compared with a tolerance of 0.000001; round only where asked (`ROUND`).
