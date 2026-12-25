# Which Groups Leave More Often?

> Topic: **Engagement and Attrition** · Difficulty: **medium** · Language: **Python (pandas)**

## Context

You are a People Analyst at **Orion Tech**, a (fictional) software company. HR wants to know where to act first. Compare groups, never individuals: how often do people with a factor leave, and how often those without it?

## Data

**`employees`**

| Column | Type | Description |
|---|---|---|
| `employee_id` | int | Employee code |
| `compa_ratio` | float | Salary / midpoint |
| `years_since_promotion` | int | Full years since the last promotion |
| `manager_changes` | int | Changes of manager in the year |
| `left_within_12m` | int | 1 = left within 12 months |

## Function

Write a function that receives the tables as DataFrames (parameter names = table names) and **returns a DataFrame**:

```python
def solve(employees):
    ...
```

## Requirements

- Three factors: `Compa-ratio below 0.85`, `No promotion for 3 years` (3 or more), `Manager changed twice or more`.
- `employees` = people **with** the factor.
- `rate_with_pct` and `rate_without_pct` = share who left in each of the two groups, 1 decimal.
- `times_higher` = rate with / rate without, from the unrounded rates, 2 decimals.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `factor` | Factor |
| 2 | `employees` | People with the factor |
| 3 | `rate_with_pct` | Rate with |
| 4 | `rate_without_pct` | Rate without |
| 5 | `times_higher` | How many times higher |

**Sorting:** `times_higher` descending. **Row order is checked.**

## Example output on the sample data (3/3 rows)

| factor | employees | rate_with_pct | rate_without_pct | times_higher |
|---|---|---|---|---|
| Compa-ratio below 0.85 | 50 | 44 | 14.5 | 3.03 |
| No promotion for 3 years | 95 | 25.3 | 19.8 | 1.28 |
| Manager changed twice or more | 39 | 20.5 | 23.2 | 0.88 |

## Notes

- Tables are loaded like `pd.read_csv`: an `int` column that has missing values arrives as `float64` with `NaN`; dates arrive as `datetime64`.
- The DataFrame index is ignored: keep group keys as **columns** (`reset_index()` or `as_index=False`).
- Your function is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
