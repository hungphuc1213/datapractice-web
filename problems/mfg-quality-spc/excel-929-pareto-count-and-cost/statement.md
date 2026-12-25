# Pareto: by Count and by Cost

> Topic: **Quality and SPC** · Difficulty: **medium** · Tool: **Excel (formulas)**

## Context

You are a Data Analyst at **Kova Works**, a (fictional) bicycle factory. The most frequent defect is a scratch that is polished away in a minute. The most expensive one happens a few times a month. Show both views.

## Data

**Sheet `defects`** — 7 defects in rows 2-8

| Column | Name | Type | Description |
|---|---|---|---|
| A | `defect` | text | Defect (sorted by cases, largest first) |
| B | `cases` | number (integer) | Cases |
| C | `cost_per_case` | number (integer) | Cost per case (thousand VND) |

## Answer sheet

Fill the highlighted cells **A2:E8** of the `Answer` sheet with formulas. Row 1 already holds the labels. One answer row per row of `defects`; `defect` is a reference to `defects!A2`, `defects!A3`…

## Requirements

- `cumulative_share` = cases from the first row down to this one ÷ all cases.
- `priority` = `Focus` while the share **before** the row is below 0.8, otherwise `Later`.
- `cost_rank` ranks by `cost`, 1 = the highest.

## Output

Answer table (range A1:E8), exact column names in this order:

| # | Column | Description |
|---|---|---|
| 1 | `defect` | Defect |
| 2 | `cumulative_share` | running share of all cases, 4 decimals |
| 3 | `priority` | Focus or Later |
| 4 | `cost` | cases × cost per case |
| 5 | `cost_rank` | 1 = most expensive |

**Row order:** Rows follow the data sheet (Answer row 2 = data row 2).

## Example output on the sample data (7/7 rows)

| defect | cumulative_share | priority | cost | cost_rank |
|---|---|---|---|---|
| Scratched paint | 0.4136 | Focus | 1580 | 5 |
| Loose bolt | 0.6335 | Focus | 2100 | 3 |
| Crooked wheel | 0.822 | Focus | 2160 | 2 |
| Wrong label | 0.9162 | Later | 180 | 7 |
| Bent rim | 0.9634 | Later | 2700 | 1 |
| Dirty chain | 0.9895 | Later | 200 | 6 |
| Cracked frame | 1 | Later | 1800 | 4 |

## Notes

- There are 3 test cases with the same layout (same number of rows) but different values; your formulas are recalculated on all three. Test case *n* focuses on requirement *n* above, and its data is chosen to expose the usual mistake for that requirement.
- Reference cells instead of typing numbers: typed numbers can only match one dataset.
- Required functions: `SUM`, `RANK` (an answer that does not use them is not accepted, even if the numbers match).
- Numbers are compared with a tolerance of 0.000001; round only where asked (`ROUND`).
