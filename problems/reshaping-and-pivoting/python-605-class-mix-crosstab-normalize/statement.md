# Class Mix per Gym (crosstab)

> Topic: **Pivot Tables & Reshaping** · Difficulty: **medium** · Language: **Python (pandas)**

## Context

You are a Data Analyst at **FitTrack**, a (fictional) chain of fitness clubs in Ho Chi Minh City. `class_attendance` is in **long** format (one row per member, gym, class and week) and `member_survey` is in **wide** format (one column per survey question). Marketing compares the class mix of each gym: what share of a gym's visits goes to each class?

This problem only uses the `class_attendance` table.

## Data

**`class_attendance`**

| Column | Type | Description |
|---|---|---|
| `member_id` | int | Member |
| `gym` | str | Gym branch: `'District 1'`, `'Thao Dien'` or `'Phu My Hung'` |
| `class_type` | str | `'Yoga'`, `'HIIT'`, `'Spin'`, `'Pilates'` or `'Boxing'` |
| `week_start` | datetime64 | Monday of the week |
| `visits` | int | Visits that week (one row per member, gym, class and week) |

## Function

Write a function that receives the tables as DataFrames (parameter names = table names) and **returns a DataFrame**:

```python
def solve(class_attendance):
    ...
```

## Requirements

- `pd.crosstab(gym, class_type, values=visits, aggfunc='sum', normalize='index')` × 100, rounded to **1 decimal**; empty cells **0**.
- Each row sums to about 100. Return `gym` plus one column per class present, sorted by `gym`.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `gym` | Gym |
| 2 | `<class_type>` | % of the gym's visits |

**Sorting:** `gym` ascending. **Row order is checked.**

## Example output on the sample data (3/3 rows)

| gym | HIIT | Pilates | Spin | Yoga |
|---|---|---|---|---|
| District 1 | 83.3 | 0 | 0 | 16.7 |
| Phu My Hung | 0 | 50 | 50 | 0 |
| Thao Dien | 11.1 | 36.1 | 27.8 | 25 |

## Notes

- Tables are loaded like `pd.read_csv`: an `int` column that has missing values arrives as `float64` with `NaN`; dates arrive as `datetime64`.
- The DataFrame index is ignored: keep group keys as **columns** (`reset_index()` or `as_index=False`).
- Your function is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
