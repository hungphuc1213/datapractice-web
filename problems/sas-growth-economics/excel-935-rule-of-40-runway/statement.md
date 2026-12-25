# Rule of 40 and Runway

> Topic: **Growth Economics and Pricing** · Difficulty: **hard** · Tool: **Excel (formulas)**

## Context

You are a Product Analyst at **Nodara**, a (fictional) project-management app sold by subscription. The board compares Nodara with five competitors (also fictional). Fast growth can excuse a loss, but only while there is money in the bank.

## Data

**Sheet `companies`** — 6 companies in rows 2-7

| Column | Name | Type | Description |
|---|---|---|---|
| A | `company` | text | Company |
| B | `revenue_2024` | number (integer) | Revenue 2024 (million VND) |
| C | `revenue_2025` | number (integer) | Revenue 2025 (million VND) |
| D | `operating_result` | number (integer) | Operating result 2025, negative = loss (million VND) |
| E | `cash` | number (integer) | Cash at the end of 2025 (million VND) |

## Answer sheet

Fill the highlighted cells **A2:F7** of the `Answer` sheet with formulas. Row 1 already holds the labels. One answer row per row of `companies`; `company` is a reference to `companies!A2`, `companies!A3`…

## Requirements

- `growth_pct` and `margin_pct` with 1 decimal. The margin uses the revenue of 2025. `rule_of_40` adds the **unrounded** rates and is rounded at the end.
- `runway_months` = cash / monthly loss, rounded **down** to full months. Write `profitable` when the result is not negative.
- `comment`: rule of 40 at least 40 → `Strong`; otherwise a runway below 12 months → `Raise money or cut cost`; otherwise `Improve`.

## Output

Answer table (range A1:F7), exact column names in this order:

| # | Column | Description |
|---|---|---|
| 1 | `company` | Company |
| 2 | `growth_pct` | revenue growth in %, 1 decimal |
| 3 | `margin_pct` | operating result ÷ revenue 2025 in %, 1 decimal |
| 4 | `rule_of_40` | growth + margin in %, 1 decimal |
| 5 | `runway_months` | full months the cash lasts, or `profitable` |
| 6 | `comment` | `Strong`, `Raise money or cut cost` or `Improve` |

**Row order:** Rows follow the data sheet (Answer row 2 = data row 2).

## Example output on the sample data (6/6 rows)

| company | growth_pct | margin_pct | rule_of_40 | runway_months | comment |
|---|---|---|---|---|---|
| Nodara | 54.7 | -10 | 44.7 | 158 | Strong |
| Taskly | 12.9 | 32 | 44.9 | profitable | Strong |
| Bluedesk | 81.4 | -60 | 21.4 | 5 | Raise money or cut cost |
| Formia | 26.1 | 18 | 44.1 | profitable | Strong |
| Kanbo | 7.7 | 5 | 12.7 | profitable | Improve |
| Orvi | 42.2 | -35 | 7.2 | 26 | Improve |

## Notes

- There are 3 test cases with the same layout (same number of rows) but different values; your formulas are recalculated on all three. Test case *n* focuses on requirement *n* above, and its data is chosen to expose the usual mistake for that requirement.
- Reference cells instead of typing numbers: typed numbers can only match one dataset.
- Required functions: `IF`, `ROUND`, `ROUNDDOWN` (an answer that does not use them is not accepted, even if the numbers match).
- Numbers are compared with a tolerance of 0.000001; round only where asked (`ROUND`).
