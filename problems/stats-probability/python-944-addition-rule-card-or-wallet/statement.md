# Addition Rule: Share of Users Paying by Card or E-wallet

> Topic: **Probability Basics** · Difficulty: **easy** · Language: **Python (pandas)**

## Context

You are a Data Analyst at **PayLink** (fictional). The board deck says “card users + wallet users = digital reach”, but many users do both. Compute the real share that used at least one digital method.

## Data

**`payments`**

| Column | Type | Description |
|---|---|---|
| `user_id` | int | User |
| `month` | str | Month (YYYY-MM) |
| `used_card` | int | 1 if the user paid by card that month |
| `used_wallet` | int | 1 if the user paid by e-wallet that month |

## Function

Write a function that receives the tables as DataFrames (parameter names = table names) and **returns a DataFrame**:

```python
def solve(payments):
    ...
```

## Requirements

- One row per `month`; each user appears once per month.
- `p_card`, `p_wallet`, `p_both` = share of users with card, wallet, and both.
- `p_card_or_wallet` = P(card) + P(wallet) − P(both).
- Round every probability to **3 decimals** (compute before rounding).

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `month` | Month |
| 2 | `p_card` | P(card) |
| 3 | `p_wallet` | P(wallet) |
| 4 | `p_both` | P(card and wallet) |
| 5 | `p_card_or_wallet` | P(card or wallet) |

**Sorting:** `month` ascending. **Row order is checked.**

## Example output on the sample data (2/2 rows)

| month | p_card | p_wallet | p_both | p_card_or_wallet |
|---|---|---|---|---|
| 2026-01 | 0.3 | 0.475 | 0.2 | 0.575 |
| 2026-02 | 0.25 | 0.5 | 0.175 | 0.575 |

## Notes

- Tables are loaded like `pd.read_csv`: an `int` column that has missing values arrives as `float64` with `NaN`; dates arrive as `datetime64`.
- The DataFrame index is ignored: keep group keys as **columns** (`reset_index()` or `as_index=False`).
- Your function is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
