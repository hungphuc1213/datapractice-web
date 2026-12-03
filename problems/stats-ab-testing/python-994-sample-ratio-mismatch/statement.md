# Sample Ratio Mismatch: Is the 50/50 Split Broken?

> Topic: **Applied A/B Testing** · Difficulty: **easy** · Language: **Python (pandas)**

## Context

You are a Data Analyst at **Fluentio** (fictional). Every test is designed as a 50/50 split. If the counts are too unequal, users were lost or assigned wrongly and the result cannot be trusted. Check each experiment before reading its metrics.

## Data

**`experiments`**

| Column | Type | Description |
|---|---|---|
| `experiment` | str | Experiment id |
| `users_a` | int | Users in A |
| `users_b` | int | Users in B |

## Function

Write a function that receives the tables as DataFrames (parameter names = table names) and **returns a DataFrame**:

```python
def solve(experiments):
    ...
```

## Requirements

- Keep the input columns and add three.
- `share_a_pct` = users_a / (users_a + users_b) × 100, **2 decimals**.
- Expected count per group E = total / 2; `chi2` = Σ (O − E)² / E over the two groups, **3 decimals**.
- `srm` = `'yes'` if chi2 > **3.841** (5% critical value, df = 1), else `'no'`.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `experiment` | Experiment |
| 2 | `users_a` | Users A |
| 3 | `users_b` | Users B |
| 4 | `share_a_pct` | Share in A (%) |
| 5 | `chi2` | Chi-square statistic |
| 6 | `srm` | 'yes' = mismatch |

**Sorting:** `experiment` A → Z. **Row order is checked.**

## Example output on the sample data (4/4 rows)

| experiment | users_a | users_b | share_a_pct | chi2 | srm |
|---|---|---|---|---|---|
| EXP-101 | 8736 | 8744 | 49.98 | 0.004 | no |
| EXP-102 | 11537 | 11212 | 50.71 | 4.643 | yes |
| EXP-103 | 6317 | 6033 | 51.15 | 6.531 | yes |
| EXP-104 | 5403 | 5521 | 49.46 | 1.275 | no |

## Notes

- Tables are loaded like `pd.read_csv`: an `int` column that has missing values arrives as `float64` with `NaN`; dates arrive as `datetime64`.
- The DataFrame index is ignored: keep group keys as **columns** (`reset_index()` or `as_index=False`).
- Your function is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
