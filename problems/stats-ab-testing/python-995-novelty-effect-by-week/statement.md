# Novelty Effect: Does the Uplift Fade Week by Week?

> Topic: **Applied A/B Testing** · Difficulty: **medium** · Language: **Python (pandas)**

## Context

You are a Data Analyst at **ShopHub** (fictional). The new home page won the test, but users often click a new design just because it is new. Compare the uplift week by week before rolling out.

## Data

**`daily`**

| Column | Type | Description |
|---|---|---|
| `date` | datetime64 | Day |
| `week` | int | Week of the test (1 = first) |
| `variant` | str | 'A' or 'B' |
| `users` | int | Users that day |
| `conversions` | int | Conversions that day |

## Function

Write a function that receives the tables as DataFrames (parameter names = table names) and **returns a DataFrame**:

```python
def solve(daily):
    ...
```

## Requirements

- One row per `week`.
- Pool the days first: conversion rate of a variant in a week = Σ conversions / Σ users.
- `cr_a_pct`, `cr_b_pct` = those rates in %, **3 decimals**.
- `uplift_pct` = (cr_B / cr_A − 1) × 100 from unrounded rates, **1 decimal**.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `week` | Week |
| 2 | `cr_a_pct` | Conversion A (%) |
| 3 | `cr_b_pct` | Conversion B (%) |
| 4 | `uplift_pct` | Relative uplift (%) |

**Sorting:** `week` ascending. **Row order is checked.**

## Example output on the sample data (3/3 rows)

| week | cr_a_pct | cr_b_pct | uplift_pct |
|---|---|---|---|
| 1 | 3.741 | 4.874 | 30.3 |
| 2 | 3.871 | 4.25 | 9.8 |
| 3 | 3.837 | 4.127 | 7.6 |

## Notes

- Tables are loaded like `pd.read_csv`: an `int` column that has missing values arrives as `float64` with `NaN`; dates arrive as `datetime64`.
- The DataFrame index is ignored: keep group keys as **columns** (`reset_index()` or `as_index=False`).
- Your function is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
