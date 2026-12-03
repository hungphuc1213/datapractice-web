# Expected Value and Variance from a Probability Table

> Topic: **Random Variables & Common Distributions** · Difficulty: **easy** · Language: **Python (pandas)**

## Context

You are a Data Analyst at **BunBo Express** (fictional). Each store's manager estimated how likely each number of lunch-hour orders is. Turn those tables into the expected orders and the spread, to plan staff.

## Data

**`order_dist`**

| Column | Type | Description |
|---|---|---|
| `store` | str | Store |
| `orders` | int | Orders in a lunch hour (k) |
| `prob` | float | P(X = k) |

## Function

Write a function that receives the tables as DataFrames (parameter names = table names) and **returns a DataFrame**:

```python
def solve(order_dist):
    ...
```

## Requirements

- One row per `store`; each store's probabilities sum to 1.
- `expected_orders` = E[X] = Σ k · P(X = k).
- `variance` = E[X²] − (E[X])²; `sd` = √variance.
- Round to **3 decimals**.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `store` | Store |
| 2 | `expected_orders` | E[X] |
| 3 | `variance` | Var(X) |
| 4 | `sd` | SD(X) |

**Sorting:** `store` A → Z. **Row order is checked.**

## Example output on the sample data (2/2 rows)

| store | expected_orders | variance | sd |
|---|---|---|---|
| A | 7.537 | 1.755 | 1.325 |
| B | 6.732 | 1.836 | 1.355 |

## Notes

- Tables are loaded like `pd.read_csv`: an `int` column that has missing values arrives as `float64` with `NaN`; dates arrive as `datetime64`.
- The DataFrame index is ignored: keep group keys as **columns** (`reset_index()` or `as_index=False`).
- Your function is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
