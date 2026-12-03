# Binomial: Probability of Hitting the Conversion Target

> Topic: **Random Variables & Common Distributions** · Difficulty: **medium** · Language: **Python (pandas)**

## Context

You are a Data Analyst at **ShopNest** (fictional). Each campaign sends a small number of visitors to a premium product page. The growth lead asks, for each campaign: how likely is it that at least `target` visitors buy, if each visitor converts independently with probability `conv_rate`?

## Data

**`campaigns`**

| Column | Type | Description |
|---|---|---|
| `campaign` | str | Campaign |
| `visits` | int | Visitors sent to the page (n) |
| `conv_rate` | float | Conversion probability of one visitor (p) |
| `target` | int | Minimum conversions the team needs (k) |

## Function

Write a function that receives the tables as DataFrames (parameter names = table names) and **returns a DataFrame**:

```python
def solve(campaigns):
    ...
```

## Requirements

- Number of conversions X ~ Binomial(n = visits, p = conv_rate).
- `expected_conversions` = n × p, **2 decimals**.
- `p_at_least_target` = P(X ≥ target) = 1 − Σ_{i < target} C(n, i) p^i (1 − p)^(n − i), **4 decimals**. Use `math.comb`.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `campaign` | Campaign |
| 2 | `expected_conversions` | n × p |
| 3 | `p_at_least_target` | P(X ≥ target) |

**Sorting:** `p_at_least_target` high → low, then `campaign` A → Z. **Row order is checked.**

## Example output on the sample data (3/3 rows)

| campaign | expected_conversions | p_at_least_target |
|---|---|---|
| Livestream | 6 | 0.8773 |
| Flash sale | 1.5 | 0.1841 |
| Retargeting | 1.5 | 0.1841 |

## Notes

- Tables are loaded like `pd.read_csv`: an `int` column that has missing values arrives as `float64` with `NaN`; dates arrive as `datetime64`.
- The DataFrame index is ignored: keep group keys as **columns** (`reset_index()` or `as_index=False`).
- Your function is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
