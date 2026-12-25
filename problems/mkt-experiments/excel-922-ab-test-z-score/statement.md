# A/B Test: Effect or Luck?

> Topic: **Marketing Experiments** · Difficulty: **hard** · Tool: **Excel (formulas)**

## Context

You are a Data Analyst at **Mira Beauty**, a (fictional) online cosmetics shop. Six experiments ended last week. In five of them B has the higher rate. How many of these wins are real?

## Data

**Sheet `tests`** — 6 experiments in rows 2-7

| Column | Name | Type | Description |
|---|---|---|---|
| A | `experiment` | text | Experiment |
| B | `visitors_a` | number (integer) | Visitors in A |
| C | `buyers_a` | number (integer) | Buyers in A |
| D | `visitors_b` | number (integer) | Visitors in B |
| E | `buyers_b` | number (integer) | Buyers in B |

## Answer sheet

Fill the highlighted cells **A2:E7** of the `Answer` sheet with formulas. Row 1 already holds the labels. One answer row per row of `tests`; `experiment` is a reference to `tests!A2`, `tests!A3`…

## Requirements

- `z_score` = (rate B − rate A) ÷ √(p × (1 − p) × (1/visitors A + 1/visitors B)), with unrounded rates.
- p = **all** buyers ÷ **all** visitors of both groups.
- `verdict`: above 1.96 → `B better`, below −1.96 → `B worse`, otherwise `Not proven`.

## Output

Answer table (range A1:E7), exact column names in this order:

| # | Column | Description |
|---|---|---|
| 1 | `experiment` | Experiment |
| 2 | `rate_a` | conversion of A, 4 decimals |
| 3 | `rate_b` | conversion of B, 4 decimals |
| 4 | `z_score` | z-score, 2 decimals |
| 5 | `verdict` | B better, B worse or Not proven |

**Row order:** Rows follow the data sheet (Answer row 2 = data row 2).

## Example output on the sample data (6/6 rows)

| experiment | rate_a | rate_b | z_score | verdict |
|---|---|---|---|---|
| Free gift | 0.0399 | 0.052 | 2.74 | B better |
| New photo | 0.06 | 0.061 | 0.25 | Not proven |
| Red button | 0.05 | 0.054 | 1.05 | Not proven |
| Long form | 0.07 | 0.057 | -2.95 | B worse |
| Reviews on top | 0.0301 | 0.039 | 2.8 | B better |
| Fast checkout | 0.05 | 0.053 | 0.74 | Not proven |

## Notes

- There are 3 test cases with the same layout (same number of rows) but different values; your formulas are recalculated on all three. Test case *n* focuses on requirement *n* above, and its data is chosen to expose the usual mistake for that requirement.
- Reference cells instead of typing numbers: typed numbers can only match one dataset.
- Required functions: `SQRT`, `IF` (an answer that does not use them is not accepted, even if the numbers match).
- Numbers are compared with a tolerance of 0.000001; round only where asked (`ROUND`).
