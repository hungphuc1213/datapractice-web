# Poisson: How Often Does a Kitchen Get More Orders Than It Can Cook?

> Topic: **Random Variables & Common Distributions** · Difficulty: **medium** · Language: **Python (pandas)**

## Context

You are a Data Analyst at **FoodRun** (fictional). Orders arrive at random, so the number per hour follows a Poisson distribution. Operations wants to know how often each cloud kitchen is overloaded.

## Data

**`kitchens`**

| Column | Type | Description |
|---|---|---|
| `kitchen` | str | Cloud kitchen |
| `avg_orders_per_hour` | float | Average orders per hour (λ) |
| `capacity_per_hour` | int | Orders the kitchen can cook in an hour |

## Function

Write a function that receives the tables as DataFrames (parameter names = table names) and **returns a DataFrame**:

```python
def solve(kitchens):
    ...
```

## Requirements

- Orders per hour X ~ Poisson(λ = avg_orders_per_hour).
- `p_overload` = P(X > capacity) = 1 − Σ_{i = 0}^{capacity} e^(−λ) λ^i / i!, **4 decimals**.
- `overloaded_hours_per_week` = p_overload × 84 (12 opening hours × 7 days), **1 decimal** (from the unrounded probability).

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `kitchen` | Kitchen |
| 2 | `p_overload` | P(orders > capacity) in an hour |
| 3 | `overloaded_hours_per_week` | Expected overloaded hours per week |

**Sorting:** `p_overload` high → low, then `kitchen` A → Z. **Row order is checked.**

## Example output on the sample data (3/3 rows)

| kitchen | p_overload | overloaded_hours_per_week |
|---|---|---|
| Kitchen 1 | 0.6267 | 52.6 |
| Kitchen 2 | 0.4607 | 38.7 |
| Kitchen 3 | 0.3994 | 33.6 |

## Notes

- Tables are loaded like `pd.read_csv`: an `int` column that has missing values arrives as `float64` with `NaN`; dates arrive as `datetime64`.
- The DataFrame index is ignored: keep group keys as **columns** (`reset_index()` or `as_index=False`).
- Your function is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
