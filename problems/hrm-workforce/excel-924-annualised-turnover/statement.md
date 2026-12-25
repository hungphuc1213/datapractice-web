# Annualised Turnover by Department

> Topic: **Workforce and Turnover** · Difficulty: **easy** · Tool: **Excel (formulas)**

## Context

You are a People Analyst at **Orion Tech**, a (fictional) software company. The figures cover only part of the year. The management compares them with last year's rate, so they have to be annualised.

## Data

**Sheet `departments`** — 6 departments in rows 2-7

| Column | Name | Type | Description |
|---|---|---|---|
| A | `department` | text | Department |
| B | `start_headcount` | number (integer) | Headcount at the start |
| C | `joined` | number (integer) | Joined in the period |
| D | `voluntary` | number (integer) | Resignations |
| E | `other_leavers` | number (integer) | Other departures |

**Sheet `settings`** — one row (row 2)

| Column | Name | Type | Description |
|---|---|---|---|
| A | `months` | number (integer) | Length of the period in months |
| B | `alarm` | number | Alarm above this voluntary rate per year |

## Answer sheet

Fill the highlighted cells **A2:E7** of the `Answer` sheet with formulas. Row 1 already holds the labels. One answer row per row of `departments`; `department` is a reference to `departments!A2`, `departments!A3`…

## Requirements

- Rates use the **average** headcount: (start + end) ÷ 2.
- Annualise: × 12 ÷ `months`.
- `status` = `Alarm` when the **voluntary** rate is above `alarm`.

## Output

Answer table (range A1:E7), exact column names in this order:

| # | Column | Description |
|---|---|---|
| 1 | `department` | Department |
| 2 | `end_headcount` | headcount at the end |
| 3 | `annual_turnover` | all departures ÷ average headcount, per year, 4 decimals |
| 4 | `annual_voluntary` | the same with resignations only |
| 5 | `status` | Alarm or OK |

**Row order:** Rows follow the data sheet (Answer row 2 = data row 2).

## Example output on the sample data (6/6 rows)

| department | end_headcount | annual_turnover | annual_voluntary | status |
|---|---|---|---|---|
| Engineering | 187 | 0.1586 | 0.1133 | OK |
| Sales | 82 | 0.2588 | 0.2118 | Alarm |
| Support | 37 | 0.8511 | 0.5957 | Alarm |
| Finance | 16 | 0.375 | 0.25 | Alarm |
| Marketing | 21 | 0.5833 | 0.5833 | Alarm |
| Operations | 116 | 0.0511 | 0.0511 | OK |

## Notes

- There are 3 test cases with the same layout (same number of rows) but different values; your formulas are recalculated on all three. Test case *n* focuses on requirement *n* above, and its data is chosen to expose the usual mistake for that requirement.
- Reference cells instead of typing numbers: typed numbers can only match one dataset.
- Required functions: `ROUND`, `IF` (an answer that does not use them is not accepted, even if the numbers match).
- Numbers are compared with a tolerance of 0.000001; round only where asked (`ROUND`).
