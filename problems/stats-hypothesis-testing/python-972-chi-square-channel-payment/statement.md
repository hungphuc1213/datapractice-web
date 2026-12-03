# Chi-square: Are Channel and Payment Method Related?

> Topic: **Hypothesis Testing** · Difficulty: **medium** · Language: **Python (pandas)**

## Context

You are a Data Analyst at **PayLink** (fictional). Product wants to push the wallet in one channel and asks whether the payment mix really differs between channels, or the differences are just noise.

## Data

**`orders`**

| Column | Type | Description |
|---|---|---|
| `order_id` | int | Order |
| `channel` | str | Sales channel |
| `payment` | str | Payment method |

## Function

Write a function that receives the tables as DataFrames (parameter names = table names) and **returns a DataFrame**:

```python
def solve(orders):
    ...
```

## Requirements

- Build the contingency table channel × payment (observed counts O).
- Expected count of each cell E = row total × column total / grand total.
- `chi2` = Σ (O − E)² / E, **3 decimals**; `df` = (rows − 1) × (columns − 1).
- `critical_value` = the 5% critical value for that df from this table: df 1 → 3.841, df 2 → 5.991, df 3 → 7.815, df 4 → 9.488, df 5 → 11.07, df 6 → 12.592, df 8 → 15.507, df 9 → 16.919.
- `related` = `'yes'` if chi2 > critical_value, else `'no'`. Return **one row**.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `chi2` | Chi-square statistic |
| 2 | `df` | Degrees of freedom |
| 3 | `critical_value` | 5% critical value |
| 4 | `related` | 'yes' or 'no' |

**Sorting:** Single row. Row order is not checked.

## Example output on the sample data (1/1 rows)

| chi2 | df | critical_value | related |
|---|---|---|---|
| 14.57 | 2 | 5.991 | yes |

## Notes

- Tables are loaded like `pd.read_csv`: an `int` column that has missing values arrives as `float64` with `NaN`; dates arrive as `datetime64`.
- The DataFrame index is ignored: keep group keys as **columns** (`reset_index()` or `as_index=False`).
- Your function is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
