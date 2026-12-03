# How Good Is the Fit? R² and MAE of a Linear Regression

> Topic: **Correlation & Linear Regression** · Difficulty: **medium** · Language: **Python (pandas)**

## Context

You are a Data Analyst at **AdNest** (fictional). A regression line exists for every region, but in some regions the points are scattered far from it. Report how much of the variation each line explains and its typical error.

## Data

**`campaigns`**

| Column | Type | Description |
|---|---|---|
| `region` | str | Region |
| `budget_m` | float | Campaign budget (million VND) |
| `revenue_m` | float | Revenue (million VND) |

## Function

Write a function that receives the tables as DataFrames (parameter names = table names) and **returns a DataFrame**:

```python
def solve(campaigns):
    ...
```

## Requirements

- One row per `region`: fit revenue_m = intercept + slope × budget_m by least squares (`np.polyfit(x, y, 1)`).
- `slope` (**3 decimals**), `intercept` (**2 decimals**).
- `r_squared` = 1 − SS_res / SS_tot (**3 decimals**); `mae` = mean |actual − predicted| (**2 decimals**).

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `region` | Region |
| 2 | `slope` | Revenue per 1 budget |
| 3 | `intercept` | Intercept |
| 4 | `r_squared` | Share of variance explained |
| 5 | `mae` | Mean absolute error |

**Sorting:** `region` A → Z. **Row order is checked.**

## Example output on the sample data (3/3 rows)

| region | slope | intercept | r_squared | mae |
|---|---|---|---|---|
| Central | 4.076 | 33.44 | 0.822 | 20.39 |
| North | 3.587 | 151.39 | 0.959 | 8.29 |
| South | 4.124 | 70.61 | 0.903 | 13.96 |

## Notes

- Tables are loaded like `pd.read_csv`: an `int` column that has missing values arrives as `float64` with `NaN`; dates arrive as `datetime64`.
- The DataFrame index is ignored: keep group keys as **columns** (`reset_index()` or `as_index=False`).
- Your function is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
