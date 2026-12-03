# Range, Sample SD and Population SD of Daily Sales

> Topic: **Spread & Outliers** · Difficulty: **easy** · Language: **Python (pandas)**

## Context

You are a Data Analyst at **FreshBox** (fictional). The pilot ran for only a few days per product, so the planning team asks how spread out daily sales are, and why pandas and NumPy give two different standard deviations.

## Data

**`daily_units`**

| Column | Type | Description |
|---|---|---|
| `product` | str | Product |
| `day` | int | Day number |
| `units` | int | Units sold |

## Function

Write a function that receives the tables as DataFrames (parameter names = table names) and **returns a DataFrame**:

```python
def solve(daily_units):
    ...
```

## Requirements

- One row per `product`.
- `range_units` = max − min of `units`.
- `sample_sd` = standard deviation with **n − 1** in the denominator (`ddof=1`, the pandas default); **2 decimals**.
- `population_sd` = standard deviation with **n** in the denominator (`ddof=0`, the NumPy default); **2 decimals**.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `product` | Product |
| 2 | `range_units` | Max − min |
| 3 | `sample_sd` | SD with n − 1 |
| 4 | `population_sd` | SD with n |

**Sorting:** `product` A → Z. **Row order is checked.**

## Example output on the sample data (3/3 rows)

| product | range_units | sample_sd | population_sd |
|---|---|---|---|
| Coffee | 13 | 4.72 | 4.31 |
| Juice | 67 | 24.07 | 21.97 |
| Tea | 69 | 20.11 | 18.81 |

## Notes

- Tables are loaded like `pd.read_csv`: an `int` column that has missing values arrives as `float64` with `NaN`; dates arrive as `datetime64`.
- The DataFrame index is ignored: keep group keys as **columns** (`reset_index()` or `as_index=False`).
- Your function is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
