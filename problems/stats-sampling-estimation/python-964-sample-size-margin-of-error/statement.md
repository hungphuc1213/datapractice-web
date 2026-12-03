# How Many Respondents? Sample Size for a Margin of Error

> Topic: **Sampling & Estimation** · Difficulty: **easy** · Language: **Python (pandas)**

## Context

You are a Data Analyst at **Fluentio** (fictional). The research team plans several surveys and asks how many answers each needs for a 95% confidence interval of ± margin.

## Data

**`surveys`**

| Column | Type | Description |
|---|---|---|
| `survey` | str | Survey |
| `expected_rate` | float | Expected proportion p (0-1) |
| `margin_pct` | float | Wanted margin of error, in percentage points |

## Function

Write a function that receives the tables as DataFrames (parameter names = table names) and **returns a DataFrame**:

```python
def solve(surveys):
    ...
```

## Requirements

- Keep every column of `surveys` and add two.
- `sample_size` = ⌈1.96² · p(1 − p) / E²⌉ with p = expected_rate and E = margin_pct / 100 (always round **up**).
- `sample_size_worst_case` = same formula with p = 0.5 (when nothing is known about p).

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `survey` | Survey |
| 2 | `expected_rate` | Expected p |
| 3 | `margin_pct` | Margin (pp) |
| 4 | `sample_size` | Respondents needed |
| 5 | `sample_size_worst_case` | Needed with p = 0.5 |

**Sorting:** `survey` A → Z. **Row order is checked.**

## Example output on the sample data (4/4 rows)

| survey | expected_rate | margin_pct | sample_size | sample_size_worst_case |
|---|---|---|---|---|
| Churn survey | 0.54 | 5 | 382 | 385 |
| Feature poll | 0.89 | 5 | 151 | 385 |
| NPS pulse | 0.64 | 4 | 554 | 601 |
| Price survey | 0.71 | 1 | 7910 | 9604 |

## Notes

- Tables are loaded like `pd.read_csv`: an `int` column that has missing values arrives as `float64` with `NaN`; dates arrive as `datetime64`.
- The DataFrame index is ignored: keep group keys as **columns** (`reset_index()` or `as_index=False`).
- Your function is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
