# How Much Material Do We Buy?

> Topic: **Cost, BOM and Yield** · Difficulty: **medium** · Tool: **Excel (formulas)**

## Context

You are a Data Analyst at **Kova Works**, a (fictional) bicycle factory. A dealer has ordered bicycles. Purchasing wants to know what is missing, in full packs.

## Data

**Sheet `parts`** — 6 parts in rows 2-7

| Column | Name | Type | Description |
|---|---|---|---|
| A | `part` | text | Part |
| B | `per_bike` | number (integer) | Pieces per bicycle |
| C | `yield_rate` | number | Share of pieces that survive assembly |
| D | `stock` | number (integer) | Pieces in stock |
| E | `pack_size` | number (integer) | Pieces per pack |

**Sheet `settings`** — one row (row 2)

| Column | Name | Type | Description |
|---|---|---|---|
| A | `bikes` | number (integer) | Bicycles ordered |

## Answer sheet

Fill the highlighted cells **A2:D7** of the `Answer` sheet with formulas. Row 1 already holds the labels. One answer row per row of `parts`; `part` is a reference to `parts!A2`, `parts!A3`…

## Requirements

- `gross_need` = `bikes` × `per_bike` ÷ `yield_rate`, rounded **up**.
- `to_buy` = `gross_need` − `stock`, never below 0.
- `packs` = `to_buy` ÷ `pack_size`, rounded **up**.

## Output

Answer table (range A1:D7), exact column names in this order:

| # | Column | Description |
|---|---|---|
| 1 | `part` | Part |
| 2 | `gross_need` | pieces needed including losses |
| 3 | `to_buy` | pieces missing in stock |
| 4 | `packs` | full packs to order |

**Row order:** Rows follow the data sheet (Answer row 2 = data row 2).

## Example output on the sample data (6/6 rows)

| part | gross_need | to_buy | packs |
|---|---|---|---|
| Frame | 945 | 933 | 94 |
| Wheel | 1850 | 1774 | 89 |
| Spoke | 58580 | 55700 | 112 |
| Bolt | 12685 | 11887 | 60 |
| Brake pad | 3738 | 3726 | 75 |
| Saddle | 907 | 0 | 0 |

## Notes

- There are 3 test cases with the same layout (same number of rows) but different values; your formulas are recalculated on all three. Test case *n* focuses on requirement *n* above, and its data is chosen to expose the usual mistake for that requirement.
- Reference cells instead of typing numbers: typed numbers can only match one dataset.
- Required functions: `ROUNDUP`, `MAX` (an answer that does not use them is not accepted, even if the numbers match).
- Numbers are compared with a tolerance of 0.000001; round only where asked (`ROUND`).
