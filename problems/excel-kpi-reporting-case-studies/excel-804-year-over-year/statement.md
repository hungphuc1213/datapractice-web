# Year-over-Year Variance and Growth

> Topic: **KPI Reporting & Business Case Studies** · Difficulty: **medium** · Tool: **Excel (formulas)**

## Context

You are the Data Analyst of **BrewBox**, a (fictional) coffee brand with a subscription web shop and 8 stores. The leadership team reviews a KPI pack every month; you build its formulas. The board compares each store with last year. Stores opened this year have no last-year revenue.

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

- `variance` = `revenue` − `last_year_revenue` (positive = growth).
- `yoy` = `revenue` ÷ `last_year_revenue` − 1: the base is **last year**.
- A store without last-year revenue shows `"New"` (`IFERROR`).

## Output

Answer table (range A1:C9), exact column names in this order:

| # | Column | Description |
|---|---|---|
| 1 | `store` | `store` of the same row of `stores` |
| 2 | `variance` | revenue − last_year_revenue (blank last year counts as 0) |
| 3 | `yoy` | revenue ÷ last_year_revenue − 1, 4 decimals; "New" for stores without last year |

**Row order:** Rows follow the data sheet (Answer row 2 = data row 2).

## Example output on the sample data (8/8 rows)

| store | variance | yoy |
|---|---|---|
| Old Quarter | -14300 | -0.0624 |
| West Lake | 30800 | 0.1392 |
| District 1 | -31600 | -0.1122 |
| Thao Dien | 28500 | 0.1316 |
| Han Market | 18900 | 0.1642 |
| My Khe | -18200 | -0.1196 |
| Ninh Kieu | 12300 | 0.1111 |
| Hue Citadel | -11400 | -0.0971 |

## Notes

- There are 3 test cases with the same layout (same number of rows) but different values; your formulas are recalculated on all three. Test case *n* focuses on requirement *n* above, and its data is chosen to expose the usual mistake for that requirement.
- Reference cells instead of typing numbers: typed numbers can only match one dataset.
- Required functions: `IFERROR`, `ROUND` (an answer that does not use them is not accepted, even if the numbers match).
- Numbers are compared with a tolerance of 0.000001; round only where asked (`ROUND`).
