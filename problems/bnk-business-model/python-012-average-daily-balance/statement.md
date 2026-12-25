# Average Daily Balance

> Topic: **How a Bank Makes Money** · Difficulty: **hard** · Language: **Python (pandas)**

## Context

You are a Data Analyst at **Sen Bank**, a (fictional) retail bank. Interest is paid on the average daily balance, not on the last day. The core system stores a row only when a balance **changes**, so most days are missing.

## Data

**`balance_changes`**

| Column | Type | Description |
|---|---|---|
| `account_id` | int | Account |
| `change_date` | datetime64 | Day of the change; at most one per account and day |
| `balance` | int | Balance at the end of that day; it stays the same until the next change (VND) |

## Function

Write a function that receives the tables as DataFrames (parameter names = table names) and **returns a DataFrame**:

```python
def solve(balance_changes):
    ...
```

## Requirements

- Rebuild the balance of every day from **1 to 30 June 2026**. The balance on 1 June comes from the last change in May.
- `average_balance` = mean of the 30 daily balances, 0 decimals; `month_end_balance` = balance on 30 June.
- `interest` = `average_balance` × 2.4% × 30 / 365, 0 decimals.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `account_id` | Account |
| 2 | `average_balance` | Average daily balance (VND) |
| 3 | `month_end_balance` | Balance on 30 June (VND) |
| 4 | `interest` | Interest of June (VND) |

**Sorting:** `account_id` ascending. **Row order is checked.**

## Example output on the sample data (5/5 rows)

| account_id | average_balance | month_end_balance | interest |
|---|---|---|---|
| 1 | 44900000 | 48000000 | 88570 |
| 2 | 18533333 | 16000000 | 36559 |
| 3 | 48833333 | 89000000 | 96329 |
| 4 | 43800000 | 39000000 | 86400 |
| 5 | 71433333 | 88000000 | 140910 |

## Notes

- Tables are loaded like `pd.read_csv`: an `int` column that has missing values arrives as `float64` with `NaN`; dates arrive as `datetime64`.
- The DataFrame index is ignored: keep group keys as **columns** (`reset_index()` or `as_index=False`).
- Your function is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
