# P(Purchase | Saw the Promo) vs P(Saw the Promo | Purchase)

> Topic: **Probability Basics** · Difficulty: **medium** · Language: **Python (pandas)**

## Context

The growth team at **ShopSphere** (fictional) keeps mixing up two numbers: the purchase rate of people who saw the promo, and the share of buyers who had seen it. Build the table that shows both.

## Data

**`sessions`**

| Column | Type | Description |
|---|---|---|
| `session_id` | int | Session ID |
| `saw_promo` | int | 1 if the promo banner was shown, else 0 |
| `purchased` | int | 1 if the session ended with a purchase, else 0 |

## Function

Write a function that receives the tables as DataFrames (parameter names = table names) and **returns a DataFrame**:

```python
def solve(sessions):
    ...
```

## Requirements

- One row per group: `group` = `'promo'` when `saw_promo == 1`, else `'no_promo'`; order `no_promo` then `promo`.
- `p_purchase_given_group` = purchases in the group / sessions in the group.
- `share_of_purchases` = purchases in the group / all purchases (this is P(group | purchase)).
- Round both probabilities to **4 decimals**.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `group` | `no_promo` or `promo` |
| 2 | `sessions` | Sessions in the group |
| 3 | `purchases` | Purchases in the group |
| 4 | `p_purchase_given_group` | P(purchase | group), 4 decimals |
| 5 | `share_of_purchases` | P(group | purchase), 4 decimals |

**Sorting:** `no_promo` then `promo`. **Row order is checked.**

## Example output on the sample data (2/2 rows)

| group | sessions | purchases | p_purchase_given_group | share_of_purchases |
|---|---|---|---|---|
| no_promo | 45 | 5 | 0.1111 | 0.7143 |
| promo | 15 | 2 | 0.1333 | 0.2857 |

## Notes

- Tables are loaded like `pd.read_csv`: an `int` column that has missing values arrives as `float64` with `NaN`; dates arrive as `datetime64`.
- The DataFrame index is ignored: keep group keys as **columns** (`reset_index()` or `as_index=False`).
- Your function is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
