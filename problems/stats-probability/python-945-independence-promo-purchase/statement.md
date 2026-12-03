# Are Seeing the Promo and Buying Independent?

> Topic: **Probability Basics** · Difficulty: **medium** · Language: **Python (pandas)**

## Context

You are a Data Analyst at **ShopHub** (fictional). If buying does not depend on seeing the promo, then P(buy | promo) = P(buy). Check it per channel with the lift ratio.

## Data

**`visits`**

| Column | Type | Description |
|---|---|---|
| `user_id` | int | User |
| `channel` | str | Channel |
| `saw_promo` | int | 1 if the user saw the promo banner |
| `purchased` | int | 1 if the user purchased |

## Function

Write a function that receives the tables as DataFrames (parameter names = table names) and **returns a DataFrame**:

```python
def solve(visits):
    ...
```

## Requirements

- One row per `channel`.
- `p_buy` = P(purchased); `p_buy_given_promo` = P(purchased | saw_promo = 1); both **3 decimals**.
- `lift` = p_buy_given_promo / p_buy from unrounded values, **2 decimals**.
- `independent` = `'yes'` if |lift − 1| < 0.1, else `'no'`.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `channel` | Channel |
| 2 | `p_buy` | P(buy) |
| 3 | `p_buy_given_promo` | P(buy | promo) |
| 4 | `lift` | P(buy | promo) / P(buy) |
| 5 | `independent` | 'yes' or 'no' |

**Sorting:** `channel` A → Z. **Row order is checked.**

## Example output on the sample data (3/3 rows)

| channel | p_buy | p_buy_given_promo | lift | independent |
|---|---|---|---|---|
| App | 0.233 | 0.2 | 0.86 | no |
| Email | 0.1 | 0.174 | 1.74 | no |
| Web | 0.183 | 0.222 | 1.21 | no |

## Notes

- Tables are loaded like `pd.read_csv`: an `int` column that has missing values arrives as `float64` with `NaN`; dates arrive as `datetime64`.
- The DataFrame index is ignored: keep group keys as **columns** (`reset_index()` or `as_index=False`).
- Your function is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
