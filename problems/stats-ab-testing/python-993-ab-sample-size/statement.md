# How Many Users Does Each A/B Group Need?

> Topic: **Applied A/B Testing** · Difficulty: **medium** · Language: **Python (pandas)**

## Context

You are a Data Analyst at **ShopNest** (fictional). Before launching, every A/B test needs a sample size and an expected duration, so nobody stops a test early because 'it looks significant'.

## Data

**`experiments`**

| Column | Type | Description |
|---|---|---|
| `experiment` | str | Experiment |
| `baseline_rate` | float | Current conversion rate (p1) |
| `relative_mde` | float | Smallest relative uplift worth detecting (e.g. 0.1 = +10%) |
| `daily_users` | int | Users entering the test per day (both groups together) |

## Function

Write a function that receives the tables as DataFrames (parameter names = table names) and **returns a DataFrame**:

```python
def solve(experiments):
    ...
```

## Requirements

- Target rate p2 = baseline_rate × (1 + relative_mde); MDE = p2 − p1.
- Use α = 5% two-sided and power 80%: z_α/2 = 1.96, z_β = 0.8416.
- `n_per_group` = ceil((1.96 + 0.8416)² × (p1(1 − p1) + p2(1 − p2)) / MDE²).
- `total_users` = 2 × n_per_group; `days_needed` = ceil(total_users / daily_users).

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `experiment` | Experiment |
| 2 | `n_per_group` | Users needed in each group |
| 3 | `total_users` | Users for both groups |
| 4 | `days_needed` | Days the test must run |

**Sorting:** `days_needed` high → low, then `experiment` A → Z. **Row order is checked.**

## Example output on the sample data (3/3 rows)

| experiment | n_per_group | total_users | days_needed |
|---|---|---|---|
| Free-ship banner | 31232 | 62464 | 6 |
| One-tap login | 24191 | 48382 | 5 |
| New checkout | 2940 | 5880 | 1 |

## Notes

- Tables are loaded like `pd.read_csv`: an `int` column that has missing values arrives as `float64` with `NaN`; dates arrive as `datetime64`.
- The DataFrame index is ignored: keep group keys as **columns** (`reset_index()` or `as_index=False`).
- Your function is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
