# Multiple Testing: Bonferroni Correction for Many Metrics

> Topic: **Hypothesis Testing** · Difficulty: **medium** · Language: **Python (pandas)**

## Context

You are a Data Analyst at **ShopHub** (fictional). One experiment was checked on many metrics, and the PM highlights every p < 0.05. With many tests, some will be “significant” by chance. Apply the Bonferroni correction.

## Data

**`tests`**

| Column | Type | Description |
|---|---|---|
| `metric` | str | Metric tested in the experiment |
| `p_value` | float | p-value of that test |

## Function

Write a function that receives the tables as DataFrames (parameter names = table names) and **returns a DataFrame**:

```python
def solve(tests):
    ...
```

## Requirements

- Keep `metric` and `p_value`; m = number of rows (tests).
- `significant_raw` = `'yes'` if p_value < 0.05.
- `significant_bonferroni` = `'yes'` if p_value < 0.05 / m.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `metric` | Metric |
| 2 | `p_value` | p-value |
| 3 | `significant_raw` | p < 0.05 |
| 4 | `significant_bonferroni` | p < 0.05 / m |

**Sorting:** `p_value` ascending. **Row order is checked.**

## Example output on the sample data (8/8 rows)

| metric | p_value | significant_raw | significant_bonferroni |
|---|---|---|---|
| pages_per_visit | 0.0029 | yes | yes |
| bounce_rate | 0.0086 | yes | no |
| aov | 0.0281 | yes | no |
| session_length | 0.1205 | no | no |
| conversion | 0.1799 | no | no |
| refund_rate | 0.6264 | no | no |
| search_use | 0.7566 | no | no |
| repeat_rate | 0.8367 | no | no |

## Notes

- Tables are loaded like `pd.read_csv`: an `int` column that has missing values arrives as `float64` with `NaN`; dates arrive as `datetime64`.
- The DataFrame index is ignored: keep group keys as **columns** (`reset_index()` or `as_index=False`).
- Your function is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
