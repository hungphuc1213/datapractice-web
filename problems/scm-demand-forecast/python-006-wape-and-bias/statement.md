# Is the Forecast Any Good? WAPE and Bias

> Topic: **Demand Forecasting** · Difficulty: **hard** · Language: **Python (pandas)**

## Context

You are a Data Analyst at **Vela Express**, a (fictional) logistics company. A planner bought a forecasting tool. Before trusting it, compare it with a free method: the naive forecast, which simply repeats last month's sales.

## Data

**`forecasts`**

| Column | Type | Description |
|---|---|---|
| `sku` | str | Product |
| `month` | datetime64 | Month |
| `forecast` | int | Forecast of the tool (units) |
| `naive_forecast` | int | Last month's sales |

**`actuals`**

| Column | Type | Description |
|---|---|---|
| `sku` | str | Product |
| `month` | datetime64 | Month; **no row when nothing was sold** |
| `units` | int | Units sold |

## Function

Write a function that receives the tables as DataFrames (parameter names = table names) and **returns a DataFrame**:

```python
def solve(forecasts, actuals):
    ...
```

## Requirements

- A month without a row in `actuals` had **0** sales and must stay in the calculation.
- `wape_pct` = sum of |forecast − actual| / sum of actual × 100, 2 decimals.
- `bias_pct` = sum of (forecast − actual) / sum of actual × 100, 2 decimals. Positive means over-forecast.
- `naive_wape_pct` = WAPE of `naive_forecast`; `beats_naive` = `yes` when the tool's absolute error is strictly lower, else `no`.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `sku` | Product |
| 2 | `wape_pct` | WAPE of the tool (%) |
| 3 | `bias_pct` | Bias (%) |
| 4 | `naive_wape_pct` | WAPE of the naive forecast (%) |
| 5 | `beats_naive` | yes / no |

**Sorting:** `sku` A → Z. **Row order is checked.**

## Example output on the sample data (5/5 rows)

| sku | wape_pct | bias_pct | naive_wape_pct | beats_naive |
|---|---|---|---|---|
| Gift box | 123.08 | 84.62 | 146.15 | yes |
| Noodles | 17.86 | -8.23 | 5.9 | no |
| Oil | 16.5 | -0.98 | 12.9 | no |
| Rice | 16.68 | -6.14 | 31.98 | yes |
| Sauce | 9.26 | -1.29 | 13.5 | yes |

## Notes

- Tables are loaded like `pd.read_csv`: an `int` column that has missing values arrives as `float64` with `NaN`; dates arrive as `datetime64`.
- The DataFrame index is ignored: keep group keys as **columns** (`reset_index()` or `as_index=False`).
- Your function is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
