# From the Raw to the Adjusted Pay Gap

> Topic: **Performance and Pay** · Difficulty: **hard** · Language: **Python (pandas)**

## Context

You are a People Analyst at **Orion Tech**, a (fictional) software company. The raw pay gap mixes two questions: is equal work paid equally, and who gets the senior jobs? Separate them.

## Data

**`employees`**

| Column | Type | Description |
|---|---|---|
| `employee_id` | int | Employee code |
| `level` | str | Level |
| `gender` | str | `F` or `M` |
| `salary` | int | Monthly salary (VND) |

## Function

Write a function that receives the tables as DataFrames (parameter names = table names) and **returns a DataFrame**:

```python
def solve(employees):
    ...
```

## Requirements

- `Unadjusted gap` = (average of all men − average of all women) / average of all men × 100.
- Gap of a level = the same formula inside the level. Leave out levels without women or without men.
- `Adjusted gap` = average of the level gaps, **weighted by the number of women** in the level.
- `Explained by level` = unadjusted − adjusted. Round only at the end, 2 decimals.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `metric` | Name of the gap |
| 2 | `value_pct` | Value in % |

**Sorting:** the order given above. **Row order is checked.**

## Example output on the sample data (3/3 rows)

| metric | value_pct |
|---|---|
| Unadjusted gap | 26.67 |
| Adjusted gap | 3.32 |
| Explained by level | 23.35 |

## Notes

- Tables are loaded like `pd.read_csv`: an `int` column that has missing values arrives as `float64` with `NaN`; dates arrive as `datetime64`.
- The DataFrame index is ignored: keep group keys as **columns** (`reset_index()` or `as_index=False`).
- Your function is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
