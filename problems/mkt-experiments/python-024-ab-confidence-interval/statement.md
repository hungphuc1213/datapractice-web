# Report the Interval, Not Only the Winner

> Topic: **Marketing Experiments** · Difficulty: **medium** · Language: **Python (pandas)**

## Context

You are a Data Analyst at **Mira Beauty**, a (fictional) online cosmetics shop. Four experiments are finished. The product managers want to know who won. Tell them also how sure you are.

## Data

**`results`**

| Column | Type | Description |
|---|---|---|
| `experiment` | str | Experiment |
| `variant` | str | `A` or `B` |
| `visitors` | int | Visitors |
| `buyers` | int | Visitors who bought |

## Function

Write a function that receives the tables as DataFrames (parameter names = table names) and **returns a DataFrame**:

```python
def solve(results):
    ...
```

## Requirements

- `diff_points` = (rate B − rate A) in percentage points.
- Standard error = √(pA(1 − pA)/nA + pB(1 − pB)/nB). `low` and `high` = difference ∓ 1.96 × standard error, in points.
- `verdict`: `B better` when `low` > 0, `B worse` when `high` < 0, otherwise `Not proven`. Decide before rounding; round to 2 decimals.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `experiment` | Experiment |
| 2 | `diff_points` | Difference |
| 3 | `low` | Lower end |
| 4 | `high` | Upper end |
| 5 | `verdict` | B better, B worse or Not proven |

**Sorting:** `experiment` A → Z. **Row order is checked.**

## Example output on the sample data (4/4 rows)

| experiment | diff_points | low | high | verdict |
|---|---|---|---|---|
| Free gift | 1.17 | 0.56 | 1.78 | B better |
| Long form | -1.61 | -2.36 | -0.85 | B worse |
| New photo | -0.02 | -0.95 | 0.91 | Not proven |
| Red button | 0.55 | -0.59 | 1.69 | Not proven |

## Notes

- Tables are loaded like `pd.read_csv`: an `int` column that has missing values arrives as `float64` with `NaN`; dates arrive as `datetime64`.
- The DataFrame index is ignored: keep group keys as **columns** (`reset_index()` or `as_index=False`).
- Your function is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
