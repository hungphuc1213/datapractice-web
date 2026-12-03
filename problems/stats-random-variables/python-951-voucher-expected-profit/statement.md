# Expected Profit of Each Voucher Campaign

> Topic: **Random Variables & Common Distributions** · Difficulty: **hard** · Language: **Python (pandas)**

## Context

The CRM team at **ShopSphere** (fictional) must pick one voucher campaign. For each campaign they estimated the probability of every customer outcome and its profit. Profit per customer is a random variable: compare campaigns by its **expected value**.

## Data

**`outcomes`**

| Column | Type | Description |
|---|---|---|
| `campaign` | str | Voucher campaign |
| `outcome` | str | What a targeted customer does |
| `probability` | float | Probability of the outcome (sums to 1 per campaign) |
| `profit` | float | Profit per customer for that outcome (thousand VND, can be negative) |

## Function

Write a function that receives the tables as DataFrames (parameter names = table names) and **returns a DataFrame**:

```python
def solve(outcomes):
    ...
```

## Requirements

- `expected_profit` = Σ probability × profit over the outcomes of the campaign, rounded to **2 decimals**.
- Keep negative outcomes: they are part of the expected value.
- Sort by `expected_profit` from high to low.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `campaign` | Campaign |
| 2 | `expected_profit` | Expected profit per customer, 2 decimals |

**Sorting:** `expected_profit` descending. **Row order is checked.**

## Example output on the sample data (3/3 rows)

| campaign | expected_profit |
|---|---|
| Free shipping | 19.23 |
| Buy 1 get 1 | 2.98 |
| 10% off | 1.24 |

## Notes

- Tables are loaded like `pd.read_csv`: an `int` column that has missing values arrives as `float64` with `NaN`; dates arrive as `datetime64`.
- The DataFrame index is ignored: keep group keys as **columns** (`reset_index()` or `as_index=False`).
- Your function is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
