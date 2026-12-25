# A Fair Raise from Rating and Range

> Topic: **Performance and Pay** · Difficulty: **hard** · Tool: **Excel (formulas)**

## Context

You are a People Analyst at **Orion Tech**, a (fictional) software company. HR has agreed on a matrix, so that managers no longer negotiate raises one by one. Compa below 0.90 / 0.90 to 1.10 / above 1.10: **Strong** 10% / 7% / 4%, **Good** 7% / 4% / 2%, **Weak** 0%.

## Data

**Sheet `employees`** — 9 employees in rows 2-10

| Column | Name | Type | Description |
|---|---|---|---|
| A | `employee_id` | text | Employee code |
| B | `level` | text | Level |
| C | `salary` | number (2 decimals) | Salary (million VND) |
| D | `rating` | text | Strong, Good or Weak |

**Sheet `ranges`** — 3 levels in rows 2-4

| Column | Name | Type | Description |
|---|---|---|---|
| A | `level` | text | Level |
| B | `minimum` | number (integer) | Minimum (million VND) |
| C | `midpoint` | number (2 decimals) | Midpoint |
| D | `maximum` | number (integer) | Maximum |

## Answer sheet

Fill the highlighted cells **A2:D10** of the `Answer` sheet with formulas. Row 1 already holds the labels. One answer row per row of `employees`; `employee_id` is a reference to `employees!A2`, `employees!A3`…

## Requirements

- `compa_ratio` = `salary` ÷ `midpoint` of the employee's own level, 2 decimals.
- `raise_pct` comes from the matrix, with the **rounded** `compa_ratio`. 0.90 and 1.10 belong to the middle column.
- `new_salary` = `salary` × (1 + `raise_pct`), 2 decimals.

## Output

Answer table (range A1:D10), exact column names in this order:

| # | Column | Description |
|---|---|---|
| 1 | `employee_id` | Employee code |
| 2 | `compa_ratio` | salary ÷ midpoint of the level, 2 decimals |
| 3 | `raise_pct` | raise from the matrix (0.07 = 7%) |
| 4 | `new_salary` | salary after the raise, 2 decimals |

**Row order:** Rows follow the data sheet (Answer row 2 = data row 2).

## Example output on the sample data (9/9 rows)

| employee_id | compa_ratio | raise_pct | new_salary |
|---|---|---|---|
| E301 | 0.78 | 0.1 | 16.28 |
| E302 | 0.94 | 0.04 | 24.34 |
| E303 | 1.18 | 0 | 41.4 |
| E304 | 0.86 | 0.07 | 17.55 |
| E305 | 1.04 | 0.07 | 27.82 |
| E306 | 0.9 | 0.04 | 32.66 |
| E307 | 1.13 | 0.04 | 22.36 |
| E308 | 0.87 | 0 | 21.8 |
| E309 | 1.11 | 0.02 | 39.47 |

## Notes

- There are 3 test cases with the same layout (same number of rows) but different values; your formulas are recalculated on all three. Test case *n* focuses on requirement *n* above, and its data is chosen to expose the usual mistake for that requirement.
- Reference cells instead of typing numbers: typed numbers can only match one dataset.
- Required functions: `IF`, `INDEX`, `MATCH` (an answer that does not use them is not accepted, even if the numbers match).
- Numbers are compared with a tolerance of 0.000001; round only where asked (`ROUND`).
