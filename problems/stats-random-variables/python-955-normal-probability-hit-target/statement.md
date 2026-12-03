# Normal Model: Probability a Store Beats Its Daily Target

> Topic: **Random Variables & Common Distributions** · Difficulty: **medium** · Language: **Python (pandas)**

## Context

You are a Data Analyst at **MartGo** (fictional). Daily revenue of each store looks roughly normal. Sales asks how often each store can be expected to beat the new daily target.

## Data

**`daily_revenue`**

| Column | Type | Description |
|---|---|---|
| `store` | str | Store |
| `day` | int | Day number |
| `revenue_m` | float | Revenue (million VND) |

**`targets`**

| Column | Type | Description |
|---|---|---|
| `store` | str | Store |
| `target_m` | float | Daily target (million VND) |

## Function

Write a function that receives the tables as DataFrames (parameter names = table names) and **returns a DataFrame**:

```python
def solve(daily_revenue, targets):
    ...
```

## Requirements

- One row per store in `targets`.
- `mean_m` and `sd_m` = mean and sample SD (`ddof=1`) of `revenue_m`, **2 decimals**.
- `p_hit_target` = P(X > target_m) for X ~ Normal(mean, sd), from unrounded values, **3 decimals**.
- Hint: P(X > x) = 0.5 · erfc(z / √2) with z = (x − mean) / sd (`math.erfc`).

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `store` | Store |
| 2 | `mean_m` | Mean |
| 3 | `sd_m` | Sample SD |
| 4 | `target_m` | Target |
| 5 | `p_hit_target` | P(revenue > target) |

**Sorting:** `store` A → Z. **Row order is checked.**

## Example output on the sample data (3/3 rows)

| store | mean_m | sd_m | target_m | p_hit_target |
|---|---|---|---|---|
| D1 | 83.84 | 11.29 | 87 | 0.39 |
| D2 | 73.85 | 12.49 | 82 | 0.257 |
| D3 | 84.86 | 9.45 | 45 | 1 |

## Notes

- Tables are loaded like `pd.read_csv`: an `int` column that has missing values arrives as `float64` with `NaN`; dates arrive as `datetime64`.
- The DataFrame index is ignored: keep group keys as **columns** (`reset_index()` or `as_index=False`).
- Your function is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
