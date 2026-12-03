# Simple Linear Regression: Revenue vs Marketing Budget

> Topic: **Correlation & Linear Regression** · Difficulty: **medium** · Language: **Python (pandas)**

## Context

**LearnLoop** (fictional) wants a first, simple model: revenue = intercept + slope × budget, fitted by least squares on past months, then a forecast for next month's planned budget.

## Data

**`monthly`**

| Column | Type | Description |
|---|---|---|
| `month` | datetime64 | Month |
| `budget` | float | Marketing budget (million VND) |
| `revenue` | float | Revenue (million VND) |

**`plan`**

| Column | Type | Description |
|---|---|---|
| `next_budget` | float | Budget planned for next month (one row) |

## Function

Write a function that receives the tables as DataFrames (parameter names = table names) and **returns a DataFrame**:

```python
def solve(monthly, plan):
    ...
```

## Requirements

- x = `budget`, y = `revenue`. slope = cov(x, y) / var(x); intercept = mean(y) − slope × mean(x).
- `r_squared` = (Pearson r between x and y)².
- `forecast` = intercept + slope × `plan.next_budget` (unrounded slope and intercept).
- Round `slope` and `r_squared` to **4**, `intercept` and `forecast` to **2** decimals. Return one row.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `slope` | Extra revenue per extra million of budget, 4 decimals |
| 2 | `intercept` | Revenue at budget 0, 2 decimals |
| 3 | `r_squared` | Share of revenue variance explained, 4 decimals |
| 4 | `forecast` | Forecast revenue for next month, 2 decimals |

**Sorting:** one row. **Row order is checked.**

## Example output on the sample data (1/1 rows)

| slope | intercept | r_squared | forecast |
|---|---|---|---|
| 4.1615 | 283.48 | 0.9324 | 1691.7 |

## Notes

- Tables are loaded like `pd.read_csv`: an `int` column that has missing values arrives as `float64` with `NaN`; dates arrive as `datetime64`.
- The DataFrame index is ignored: keep group keys as **columns** (`reset_index()` or `as_index=False`).
- Your function is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
