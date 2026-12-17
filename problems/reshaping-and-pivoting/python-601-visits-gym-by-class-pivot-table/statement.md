# Visits by Gym × Class (pivot_table)

> Topic: **Pivot Tables & Reshaping** · Difficulty: **easy** · Language: **Python (pandas)**

## Context

You are a Data Analyst at **FitTrack**, a (fictional) chain of fitness clubs in Ho Chi Minh City. `class_attendance` is in **long** format (one row per member, gym, class and week) and `member_survey` is in **wide** format (one column per survey question). The operations manager wants one row per gym and one column per class type with total visits.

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

- `pivot_table` with `index='gym'`, `columns='class_type'`, `values='visits'`, `aggfunc='sum'`, **0** where a gym has no visits for a class.
- The result has `gym` as a normal column followed by one column per class type **present in the data**, in alphabetical order (the default).

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `gym` | Gym branch |
| 2 | `<class_type>` | Total visits for that class (one column per class) |

**Sorting:** Not required (rows can be in any order).

## Example output on the sample data (3/3 rows)

| gym | HIIT | Pilates | Spin | Yoga |
|---|---|---|---|---|
| District 1 | 10 | 0 | 0 | 2 |
| Phu My Hung | 0 | 5 | 5 | 0 |
| Thao Dien | 4 | 13 | 10 | 9 |

## Notes

- Tables are loaded like `pd.read_csv`: an `int` column that has missing values arrives as `float64` with `NaN`; dates arrive as `datetime64`.
- The DataFrame index is ignored: keep group keys as **columns** (`reset_index()` or `as_index=False`).
- Your function is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
