# Vintage Analysis of New Loans

> Topic: **Credit Risk and Loan Quality** · Difficulty: **hard** · Language: **Python (pandas)**

## Context

You are a Data Analyst at **Sen Bank**, a (fictional) retail bank. The NPL ratio mixes old and new loans. A **vintage** groups loans by the month they were paid out, and compares them at the same age: months on book (MOB). It shows quickly when lending standards become too loose.

## Data

**`loans`**

| Column | Type | Description |
|---|---|---|
| `loan_id` | int | Loan |
| `disbursed_month` | datetime64 | Month the loan was paid out (first day) |
| `amount` | int | Amount lent (VND) |

**`monthly_dpd`**

| Column | Type | Description |
|---|---|---|
| `loan_id` | int | Loan |
| `report_month` | datetime64 | Report month (first day); starts one month after disbursement |
| `dpd` | int | Days past due that month |

## Function

Write a function that receives the tables as DataFrames (parameter names = table names) and **returns a DataFrame**:

```python
def solve(loans, monthly_dpd):
    ...
```

## Requirements

- MOB = number of months between `disbursed_month` and `report_month`.
- A loan is bad at MOB k when it reached `dpd` ≥ 30 **at any time up to** MOB k, even if it recovered later.
- `bad_rate_mob3`, `bad_rate_mob6` = amount of the bad loans / amount of the whole vintage × 100, 2 decimals.
- When a vintage has not reached that age in the latest report month, return `NaN`, not 0.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `disbursed_month` | Vintage |
| 2 | `loans` | Loans in the vintage |
| 3 | `amount` | Amount lent |
| 4 | `bad_rate_mob3` | Ever 30+ by MOB 3 (%) |
| 5 | `bad_rate_mob6` | Ever 30+ by MOB 6 (%) |

**Sorting:** `disbursed_month` ascending. **Row order is checked.**

## Example output on the sample data (5/5 rows)

| disbursed_month | loans | amount | bad_rate_mob3 | bad_rate_mob6 |
|---|---|---|---|---|
| 2026-01-01 | 7 | 350000000 | 26 | 77.43 |
| 2026-02-01 | 8 | 435000000 | 37.47 | 91.49 |
| 2026-03-01 | 7 | 254000000 | 81.1 |  |
| 2026-04-01 | 7 | 400000000 | 57.5 |  |
| 2026-05-01 | 8 | 518000000 | 65.06 |  |

## Notes

- Tables are loaded like `pd.read_csv`: an `int` column that has missing values arrives as `float64` with `NaN`; dates arrive as `datetime64`.
- The DataFrame index is ignored: keep group keys as **columns** (`reset_index()` or `as_index=False`).
- Your function is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
