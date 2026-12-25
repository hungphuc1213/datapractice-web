# Prepare the Calibration Meeting

> Topic: **Performance and Pay** · Difficulty: **medium** · Language: **Python (pandas)**

## Context

You are a People Analyst at **Orion Tech**, a (fictional) software company. Manager A is generous, manager B is strict. The bonus must not depend on that. List the employees who stand out **within their own team**.

## Data

**`ratings`**

| Column | Type | Description |
|---|---|---|
| `employee_id` | int | Employee code |
| `manager` | str | Manager who rated |
| `rating` | float | 1.0 to 5.0 |

## Function

Write a function that receives the tables as DataFrames (parameter names = table names) and **returns a DataFrame**:

```python
def solve(ratings):
    ...
```

## Requirements

- `z_score` = (rating − average of the manager) / standard deviation of the manager (sample, `ddof=1`), 2 decimals. 0 when all ratings of a manager are equal.
- Keep employees whose unrounded z-score is at least 1 or at most −1.
- `discuss` = `above team` or `below team`.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `employee_id` | Employee code |
| 2 | `manager` | Manager |
| 3 | `rating` | Rating |
| 4 | `manager_avg` | Average of the manager |
| 5 | `z_score` | Distance from the team |
| 6 | `discuss` | above team or below team |

**Sorting:** `z_score` descending, then `employee_id`. **Row order is checked.**

## Example output on the sample data (7/7 rows)

| employee_id | manager | rating | manager_avg | z_score | discuss |
|---|---|---|---|---|---|
| 19 | Manager C | 4.6 | 3.75 | 1.94 | above team |
| 9 | Manager B | 3.8 | 3.06 | 1.49 | above team |
| 2 | Manager A | 5 | 4.68 | 1.14 | above team |
| 3 | Manager A | 5 | 4.68 | 1.14 | above team |
| 11 | Manager B | 2.5 | 3.06 | -1.14 | below team |
| 13 | Manager B | 2.5 | 3.06 | -1.14 | below team |
| 5 | Manager A | 4.3 | 4.68 | -1.38 | below team |

## Notes

- Tables are loaded like `pd.read_csv`: an `int` column that has missing values arrives as `float64` with `NaN`; dates arrive as `datetime64`.
- The DataFrame index is ignored: keep group keys as **columns** (`reset_index()` or `as_index=False`).
- Your function is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
