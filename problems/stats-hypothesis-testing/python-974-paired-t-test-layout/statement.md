# Paired t-Test: Did the New Store Layout Raise Basket Size?

> Topic: **Hypothesis Testing** · Difficulty: **medium** · Language: **Python (pandas)**

## Context

You are a Data Analyst at **MartGo** (fictional). The same stores were measured before and after a new layout. Big stores always have bigger baskets, so compare each store **with itself**: a paired test on the differences.

## Data

**`store_baskets`**

| Column | Type | Description |
|---|---|---|
| `store` | str | Store |
| `basket_before_k` | float | Average basket before (thousand VND) |
| `basket_after_k` | float | Average basket after (thousand VND) |

## Function

Write a function that receives the tables as DataFrames (parameter names = table names) and **returns a DataFrame**:

```python
def solve(store_baskets):
    ...
```

## Requirements

- d = basket_after_k − basket_before_k for each store; n = number of stores.
- `mean_diff` = mean of d (**2 decimals**); `t_stat` = mean(d) / (s_d / √n) with `ddof=1` (**3 decimals**); `df` = n − 1.
- `critical_value` = two-sided 5% t value for df: 5 → 2.571, 6 → 2.447, 7 → 2.365, 8 → 2.306, 9 → 2.262, 10 → 2.228, 11 → 2.201, 12 → 2.179, 13 → 2.16, 14 → 2.145, 15 → 2.131, 16 → 2.12, 17 → 2.11, 18 → 2.101, 19 → 2.093.
- `significant` = `'yes'` if |t_stat| > critical_value, else `'no'`. Return **one row**.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `mean_diff` | Mean of after − before |
| 2 | `t_stat` | Paired t |
| 3 | `df` | Degrees of freedom |
| 4 | `critical_value` | 5% critical value |
| 5 | `significant` | 'yes' or 'no' |

**Sorting:** Single row. Row order is not checked.

## Example output on the sample data (1/1 rows)

| mean_diff | t_stat | df | critical_value | significant |
|---|---|---|---|---|
| 3.76 | 1.021 | 11 | 2.201 | no |

## Notes

- Tables are loaded like `pd.read_csv`: an `int` column that has missing values arrives as `float64` with `NaN`; dates arrive as `datetime64`.
- The DataFrame index is ignored: keep group keys as **columns** (`reset_index()` or `as_index=False`).
- Your function is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
