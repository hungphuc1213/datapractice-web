# Product Search with Wildcards

> Topic: **Lookup & Reference** · Difficulty: **medium** · Tool: **Excel (formulas)**

## Context

You are the Data Analyst of **DeskHub**, a (fictional) online store selling office gear. Orders only store codes; names, prices and rates live on other sheets, so most reports start with a lookup. The sales team types a word in `settings!A2` and wants the first matching product.

## Data

**Sheet `products`** — 10 products in rows 2-11 (discontinued products are no longer listed)

| Column | Name | Type | Description |
|---|---|---|---|
| A | `product_code` | text | Product code |
| B | `product_name` | text | Product name |
| C | `category` | text | Category |
| D | `unit_price` | number (2 decimals) | Price of one unit (USD) |

**Sheet `settings`** — one row (row 2)

| Column | Name | Type | Description |
|---|---|---|---|
| A | `keyword` | text | Word to search in product names |

## Answer sheet

Fill the highlighted cells **A2:B2** of the `Answer` sheet with formulas. Row 1 already holds the labels.

## Requirements

- Search with **wildcards**: XLOOKUP `match_mode` **2**.
- "Contains" = `*` on **both** sides: `"*"&settings!$A$2&"*"`.
- When nothing matches, both cells show `"Not found"`.

## Output

Answer table (range A1:B2), exact column names in this order:

| # | Column | Description |
|---|---|---|
| 1 | `product_code` | Code of the first product whose name contains the keyword, or "Not found" |
| 2 | `unit_price` | Its unit_price, or "Not found" |

**Row order:** One row (row 2).

## Example output on the sample data (1/1 rows)

| product_code | unit_price |
|---|---|
| P697A | 214.05 |

## Notes

- There are 3 test cases with the same layout (same number of rows) but different values; your formulas are recalculated on all three. Test case *n* focuses on requirement *n* above, and its data is chosen to expose the usual mistake for that requirement.
- Reference cells instead of typing numbers: typed numbers can only match one dataset.
- Required functions: `XLOOKUP` (an answer that does not use them is not accepted, even if the numbers match).
- Numbers are compared with a tolerance of 0.000001; round only where asked (`ROUND`).
