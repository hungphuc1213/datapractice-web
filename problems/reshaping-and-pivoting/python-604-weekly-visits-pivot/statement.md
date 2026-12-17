# Weekly Visits per Class (pivot)

> Topic: **Pivot Tables & Reshaping** · Difficulty: **medium** · Language: **Python (pandas)**

## Context

You are a Data Analyst at **FitTrack**, a (fictional) chain of fitness clubs in Ho Chi Minh City. `class_attendance` is in **long** format (one row per member, gym, class and week) and `member_survey` is in **wide** format (one column per survey question). A weekly trend table: one row per week, one column per class, total visits.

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

- Sum `visits` per `week_start` and `class_type` first, then `pivot` (not pivot_table) with `index='week_start'`, `columns='class_type'`.
- Missing combinations → **0**, values as integers.
- `week` = `week_start` as text `'YYYY-MM-DD'` as the first column; sorted by `week`.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `week` | 'YYYY-MM-DD' of the Monday |
| 2 | `<class_type>` | Total visits |

**Sorting:** `week` ascending. **Row order is checked.**

## Example output on the sample data (3/3 rows)

| week | HIIT | Pilates | Spin | Yoga |
|---|---|---|---|---|
| 2026-06-01 | 3 | 3 | 0 | 10 |
| 2026-06-08 | 5 | 10 | 10 | 0 |
| 2026-06-15 | 6 | 5 | 5 | 1 |

## Notes

- Tables are loaded like `pd.read_csv`: an `int` column that has missing values arrives as `float64` with `NaN`; dates arrive as `datetime64`.
- The DataFrame index is ignored: keep group keys as **columns** (`reset_index()` or `as_index=False`).
- Your function is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
