# GMROI: What Does the Stock Earn?

> Topic: **Assortment and Stock** · Difficulty: **easy** · Tool: **Excel (formulas)**

## Context

You are a Data Analyst at **Lumo Mart**, a (fictional) online marketplace. Two categories have the same margin, but one needs three times more stock. GMROI shows how much gross margin each dong of stock brings.

## Data

**Sheet `categories`** — 7 categories in rows 2-8

| Column | Name | Type | Description |
|---|---|---|---|
| A | `category` | text | Category |
| B | `net_sales` | number (integer) | Net sales of the year (million VND) |
| C | `cogs` | number (integer) | Cost of goods sold |
| D | `avg_inventory` | number (integer) | Average inventory at cost |

**Sheet `settings`** — one row (row 2)

| Column | Name | Type | Description |
|---|---|---|---|
| A | `target_gmroi` | numeric(8,4) | Target GMROI |

## Answer sheet

Fill the highlighted cells **A2:D8** of the `Answer` sheet with formulas. Row 1 already holds the labels. One answer row per row of `categories`; `category` is a reference to `categories!A2`, `categories!A3`…

## Requirements

- `margin_pct` = (net sales − cost) ÷ **net sales**, 4 decimals.
- `gmroi` = **gross margin** ÷ average inventory at cost, 2 decimals.
- `verdict` = `Grow` when `gmroi` ≥ `target_gmroi` (one setting for all rows), else `Review`.

## Output

Answer table (range A1:D8), exact column names in this order:

| # | Column | Description |
|---|---|---|
| 1 | `category` | Category |
| 2 | `margin_pct` | gross margin ÷ net sales, 4 decimals |
| 3 | `gmroi` | gross margin ÷ average inventory, 2 decimals |
| 4 | `verdict` | Grow or Review |

**Row order:** Rows follow the data sheet (Answer row 2 = data row 2).

## Example output on the sample data (7/7 rows)

| category | margin_pct | gmroi | verdict |
|---|---|---|---|
| Beauty | 0.2599 | 0.7 | Review |
| Toys | 0.4535 | 3.42 | Grow |
| Kitchen | 0.388 | 2.6 | Grow |
| Garden | 0.3267 | 1.8 | Grow |
| Sport | 0.2091 | 2.62 | Grow |
| Books | 0.438 | 2.6 | Grow |
| Pets | 0.4303 | 0.7 | Review |

## Notes

- There are 3 test cases with the same layout (same number of rows) but different values; your formulas are recalculated on all three. Test case *n* focuses on requirement *n* above, and its data is chosen to expose the usual mistake for that requirement.
- Reference cells instead of typing numbers: typed numbers can only match one dataset.
- Required functions: `ROUND`, `IF` (an answer that does not use them is not accepted, even if the numbers match).
- Numbers are compared with a tolerance of 0.000001; round only where asked (`ROUND`).
