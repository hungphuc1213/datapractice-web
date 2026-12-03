# Bigger Sample, Narrower Interval

> Topic: **Sampling & Estimation** · Difficulty: **medium** · Language: **Python (pandas)**

## Context

To show the team why a pilot with 25 orders is not enough, compare the 95% confidence interval of the AOV for three sample sizes taken from the same order log at **BeanBox** (fictional).

## Data

**`orders`**

| Column | Type | Description |
|---|---|---|
| `order_id` | int | Order ID (rows are not sorted) |
| `amount` | float | Order value (thousand VND) |

## Function

Write a function that receives the tables as DataFrames (parameter names = table names) and **returns a DataFrame**:

```python
def solve(orders):
    ...
```

## Requirements

- Samples: the first **25**, the first **100**, and **all** orders, taking orders by `order_id` ascending (the rows are shuffled, sort them first).
- For each sample: `mean` and `ci_width` = 2 × 1.96 × sd / √n, with the sample sd (n − 1) of that sample.
- Round `mean` and `ci_width` to **2 decimals**; one row per sample, `sample_size` ascending.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `sample_size` | Number of orders in the sample |
| 2 | `mean` | Mean order value, 2 decimals |
| 3 | `ci_width` | Full width of the 95% CI, 2 decimals |

**Sorting:** `sample_size` ascending. **Row order is checked.**

## Example output on the sample data (3/3 rows)

| sample_size | mean | ci_width |
|---|---|---|
| 25 | 303.88 | 110.1 |
| 100 | 286.64 | 57.42 |
| 140 | 304.84 | 54.31 |

## Notes

- Tables are loaded like `pd.read_csv`: an `int` column that has missing values arrives as `float64` with `NaN`; dates arrive as `datetime64`.
- The DataFrame index is ignored: keep group keys as **columns** (`reset_index()` or `as_index=False`).
- Your function is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
