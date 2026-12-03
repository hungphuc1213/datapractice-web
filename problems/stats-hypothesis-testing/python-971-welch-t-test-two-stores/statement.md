# Do Two Stores Really Have Different AOVs? (Welch t-test)

> Topic: **Hypothesis Testing** · Difficulty: **medium** · Language: **Python (pandas)**

## Context

Store A of **BeanBox** (fictional) seems to have a higher AOV than store B. Before anyone copies store A's menu, test H0: mean_A = mean_B with Welch's t-test (variances are not assumed equal).

## Data

**`orders`**

| Column | Type | Description |
|---|---|---|
| `order_id` | int | Order ID |
| `store` | str | `'A'` or `'B'` |
| `amount` | float | Order value (thousand VND) |

## Function

Write a function that receives the tables as DataFrames (parameter names = table names) and **returns a DataFrame**:

```python
def solve(orders):
    ...
```

## Requirements

- With sample variances s² (n − 1): t = (mean_A − mean_B) / √(s²_A / n_A + s²_B / n_B).
- Welch degrees of freedom: df = (s²_A/n_A + s²_B/n_B)² / ((s²_A/n_A)² / (n_A − 1) + (s²_B/n_B)² / (n_B − 1)).
- `significant` = `'yes'` when |t| > 1.96 (large-sample 5% level), else `'no'`.
- Round means to **2**, `t_stat` to **3** and `df` to **1** decimal. Return one row.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `n_a` | Orders of store A |
| 2 | `n_b` | Orders of store B |
| 3 | `mean_a` | Mean of A, 2 decimals |
| 4 | `mean_b` | Mean of B, 2 decimals |
| 5 | `t_stat` | Welch t statistic, 3 decimals |
| 6 | `df` | Welch degrees of freedom, 1 decimal |
| 7 | `significant` | `'yes'` or `'no'` |

**Sorting:** one row. **Row order is checked.**

## Example output on the sample data (1/1 rows)

| n_a | n_b | mean_a | mean_b | t_stat | df | significant |
|---|---|---|---|---|---|---|
| 24 | 32 | 253.77 | 244.35 | 0.864 | 53.2 | no |

## Notes

- Tables are loaded like `pd.read_csv`: an `int` column that has missing values arrives as `float64` with `NaN`; dates arrive as `datetime64`.
- The DataFrame index is ignored: keep group keys as **columns** (`reset_index()` or `as_index=False`).
- Your function is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
