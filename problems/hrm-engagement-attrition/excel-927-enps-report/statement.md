# An eNPS Report That Keeps Its Promise

> Topic: **Engagement and Attrition** · Difficulty: **easy** · Tool: **Excel (formulas)**

## Context

You are a People Analyst at **Orion Tech**, a (fictional) software company. The survey was announced as anonymous. The report goes to every manager.

## Data

**Sheet `survey`** — 6 teams in rows 2-7

| Column | Name | Type | Description |
|---|---|---|---|
| A | `team` | text | Team |
| B | `employees` | number (integer) | Employees invited |
| C | `promoters` | number (integer) | Scores 9 and 10 |
| D | `passives` | number (integer) | Scores 7 and 8 |
| E | `detractors` | number (integer) | Scores 0 to 6 |

**Sheet `settings`** — one row (row 2)

| Column | Name | Type | Description |
|---|---|---|---|
| A | `min_answers` | number (integer) | Fewest answers for a published score |
| B | `min_response` | number | Lowest acceptable response rate |

## Answer sheet

Fill the highlighted cells **A2:D7** of the `Answer` sheet with formulas. Row 1 already holds the labels. One answer row per row of `survey`; `team` is a reference to `survey!A2`, `survey!A3`…

## Requirements

- `enps` = (promoters − detractors) ÷ **all** answers × 100, 1 decimal.
- Write `hidden` when a team has fewer than `min_answers` answers.
- `comment`: hidden → `Too few answers`; response rate below `min_response` → `Low response`; otherwise `OK`.

## Output

Answer table (range A1:D7), exact column names in this order:

| # | Column | Description |
|---|---|---|
| 1 | `team` | Team |
| 2 | `response_rate` | answers ÷ employees, 4 decimals |
| 3 | `enps` | eNPS with 1 decimal, or `hidden` |
| 4 | `comment` | Too few answers, Low response or OK |

**Row order:** Rows follow the data sheet (Answer row 2 = data row 2).

## Example output on the sample data (6/6 rows)

| team | response_rate | enps | comment |
|---|---|---|---|
| Backend | 0.7 | -14.3 | OK |
| Design | 0.8889 | 87.5 | OK |
| Finance | 0.4375 | 42.9 | Low response |
| Legal | 0.3333 | hidden | Too few answers |
| Sales | 0.8 | 53.1 | OK |
| Support | 0.375 | 33.3 | Low response |

## Notes

- There are 3 test cases with the same layout (same number of rows) but different values; your formulas are recalculated on all three. Test case *n* focuses on requirement *n* above, and its data is chosen to expose the usual mistake for that requirement.
- Reference cells instead of typing numbers: typed numbers can only match one dataset.
- Required functions: `IF`, `SUM` (an answer that does not use them is not accepted, even if the numbers match).
- Numbers are compared with a tolerance of 0.000001; round only where asked (`ROUND`).
