# The KS Statistic of a Scorecard

> Topic: **Lending Decisions and Scorecards** · Difficulty: **hard** · Language: **Python (pandas)**

## Context

You are a Data Analyst at **Sen Bank**, a (fictional) retail bank. How well does a score separate good customers from bad ones? The KS statistic answers with one number: the largest gap between the two cumulative curves.

## Data

**`loans`**

| Column | Type | Description |
|---|---|---|
| `loan_id` | int | Loan |
| `score` | int | Score at application, 350 to 850 |
| `is_bad` | int | 1 = bad after 12 months |

## Function

Write a function that receives the tables as DataFrames (parameter names = table names) and **returns a DataFrame**:

```python
def solve(loans):
    ...
```

## Requirements

- `band` = lower bound of the 50-point band: 612 → 600, 650 → 650.
- From the **lowest** band up: `cum_bad_pct` = cumulative share of all **bad** loans, `cum_good_pct` = cumulative share of all **good** loans, 2 decimals.
- `gap` = `cum_bad_pct` − `cum_good_pct` (from unrounded values), 2 decimals. `is_ks` = `yes` on the band with the largest gap, else `no`.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `band` | Score band |
| 2 | `loans` | Loans |
| 3 | `bad` | Bad loans |
| 4 | `cum_bad_pct` | Cumulative % of bad |
| 5 | `cum_good_pct` | Cumulative % of good |
| 6 | `gap` | Gap |
| 7 | `is_ks` | Largest gap? |

**Sorting:** `band` ascending. **Row order is checked.**

## Example output on the sample data (8/8 rows)

| band | loans | bad | cum_bad_pct | cum_good_pct | gap | is_ks |
|---|---|---|---|---|---|---|
| 450 | 2 | 2 | 10.53 | 0 | 10.53 | no |
| 500 | 6 | 2 | 21.05 | 5.13 | 15.92 | no |
| 550 | 21 | 9 | 68.42 | 20.51 | 47.91 | no |
| 600 | 18 | 4 | 89.47 | 38.46 | 51.01 | yes |
| 650 | 20 | 1 | 94.74 | 62.82 | 31.92 | no |
| 700 | 21 | 1 | 100 | 88.46 | 11.54 | no |
| 750 | 7 | 0 | 100 | 97.44 | 2.56 | no |
| 800 | 2 | 0 | 100 | 100 | 0 | no |

## Notes

- Tables are loaded like `pd.read_csv`: an `int` column that has missing values arrives as `float64` with `NaN`; dates arrive as `datetime64`.
- The DataFrame index is ignored: keep group keys as **columns** (`reset_index()` or `as_index=False`).
- Your function is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
