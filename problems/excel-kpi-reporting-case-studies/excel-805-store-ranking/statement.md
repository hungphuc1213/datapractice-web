# Store Ranking

> Topic: **KPI Reporting & Business Case Studies** · Difficulty: **medium** · Tool: **Excel (formulas)**

## Context

You are the Data Analyst of **BrewBox**, a (fictional) coffee brand with a subscription web shop and 8 stores. The leadership team reviews a KPI pack every month; you build its formulas. The store league table is shown at the monthly meeting.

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

- Rank 1 = **highest** revenue: `RANK.EQ(value, range, 0)`.
- The ranking range is **absolute** (`stores!$C$2:$C$9`): every store is ranked among all 8.
- `league` = "Top 3" for ranks **1 to 3**.

## Output

Answer table (range A1:C9), exact column names in this order:

| # | Column | Description |
|---|---|---|
| 1 | `store` | `store` of the same row of `stores` |
| 2 | `rank` | 1 = highest revenue |
| 3 | `league` | "Top 3" for ranks 1-3, else "Others" |

**Row order:** Rows follow the data sheet (Answer row 2 = data row 2).

## Example output on the sample data (8/8 rows)

| store | rank | league |
|---|---|---|
| Old Quarter | 5 | Others |
| West Lake | 3 | Top 3 |
| District 1 | 1 | Top 3 |
| Thao Dien | 8 | Others |
| Han Market | 6 | Others |
| My Khe | 2 | Top 3 |
| Ninh Kieu | 4 | Others |
| Hue Citadel | 7 | Others |

## Notes

- There are 3 test cases with the same layout (same number of rows) but different values; your formulas are recalculated on all three. Test case *n* focuses on requirement *n* above, and its data is chosen to expose the usual mistake for that requirement.
- Reference cells instead of typing numbers: typed numbers can only match one dataset.
- Required functions: `RANK.EQ` (an answer that does not use them is not accepted, even if the numbers match).
- Numbers are compared with a tolerance of 0.000001; round only where asked (`ROUND`).
