# Store Margin Health

> Topic: **KPI Reporting & Business Case Studies** · Difficulty: **medium** · Tool: **Excel (formulas)**

## Context

You are the Data Analyst of **BrewBox**, a (fictional) coffee brand with a subscription web shop and 8 stores. The leadership team reviews a KPI pack every month; you build its formulas. Finance flags stores whose margin is below the healthy level of `settings!A2`.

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

**Sheet `settings`** — one row (row 2)

| Column | Name | Type | Description |
|---|---|---|---|
| A | `target_margin` | number | Healthy store margin (0.25 = 25%) |
| B | `max_cac` | number (2 decimals) | Highest acceptable cost per new customer (USD) |
| C | `min_roas` | number (2 decimals) | Lowest acceptable revenue per USD of marketing |

## Answer sheet

Fill the highlighted cells **A2:C9** of the `Answer` sheet with formulas. Row 1 already holds the labels. One answer row per store, in the order of the `stores` sheet; `store` is a reference to `stores!A2`, `stores!A3`…

## Requirements

- `margin_pct` = (`revenue` − `cost`) ÷ **`revenue`**.
- Compare with `settings!$A$2` (absolute).
- `"Healthy"` from the target **included** (`>=`).

## Output

Answer table (range A1:C9), exact column names in this order:

| # | Column | Description |
|---|---|---|
| 1 | `store` | `store` of the same row of `stores` |
| 2 | `margin_pct` | (revenue − cost) ÷ revenue, 4 decimals |
| 3 | `health` | "Healthy" when margin_pct >= target_margin, else "Review" |

**Row order:** Rows follow the data sheet (Answer row 2 = data row 2).

## Example output on the sample data (8/8 rows)

| store | margin_pct | health |
|---|---|---|
| Old Quarter | 0.3118 | Healthy |
| West Lake | 0.375 | Healthy |
| District 1 | 0.344 | Healthy |
| Thao Dien | 0.2333 | Healthy |
| Han Market | 0.3758 | Healthy |
| My Khe | 0.3869 | Healthy |
| Ninh Kieu | 0.3333 | Healthy |
| Hue Citadel | 0.2637 | Healthy |

## Notes

- There are 3 test cases with the same layout (same number of rows) but different values; your formulas are recalculated on all three. Test case *n* focuses on requirement *n* above, and its data is chosen to expose the usual mistake for that requirement.
- Reference cells instead of typing numbers: typed numbers can only match one dataset.
- Required functions: `ROUND`, `IF` (an answer that does not use them is not accepted, even if the numbers match).
- Numbers are compared with a tolerance of 0.000001; round only where asked (`ROUND`).
