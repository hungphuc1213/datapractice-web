# Best Week per Class (unstack / stack)

> Topic: **Pivot Tables & Reshaping** · Difficulty: **hard** · Language: **Python (pandas)**

## Context

You are a Data Analyst at **FitTrack**, a (fictional) chain of fitness clubs in Ho Chi Minh City. `class_attendance` is in **long** format (one row per member, gym, class and week) and `member_survey` is in **wide** format (one column per survey question). For each class, find the week with the most visits across all gyms.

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

- Sum visits per `class_type` and `week_start` (a Series with a 2-level index), then `unstack('week_start')` with 0 for missing weeks.
- `best_week` = the week (column) with the highest total in each row (`idxmax(axis=1)`, first week on ties) as text `'YYYY-MM-DD'`; `best_visits` = that total.
- `weeks_active` = number of weeks with visits > 0 (count after `stack()` of the wide table, filtering > 0).
- Return `class_type`, `best_week`, `best_visits`, `weeks_active`, sorted by `class_type`.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `class_type` | Class |
| 2 | `best_week` | Week with most visits |
| 3 | `best_visits` | Visits that week |
| 4 | `weeks_active` | Weeks with visits |

**Sorting:** `class_type` ascending. **Row order is checked.**

## Example output on the sample data (4/4 rows)

| class_type | best_week | best_visits | weeks_active |
|---|---|---|---|
| HIIT | 2026-06-15 | 6 | 3 |
| Pilates | 2026-06-08 | 10 | 3 |
| Spin | 2026-06-08 | 10 | 2 |
| Yoga | 2026-06-01 | 10 | 2 |

## Notes

- Tables are loaded like `pd.read_csv`: an `int` column that has missing values arrives as `float64` with `NaN`; dates arrive as `datetime64`.
- The DataFrame index is ignored: keep group keys as **columns** (`reset_index()` or `as_index=False`).
- Your function is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
