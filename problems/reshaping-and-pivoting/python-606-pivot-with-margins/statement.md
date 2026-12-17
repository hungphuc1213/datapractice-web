# Visit Pivot With Grand Totals (margins)

> Topic: **Pivot Tables & Reshaping** · Difficulty: **medium** · Language: **Python (pandas)**

## Context

You are a Data Analyst at **FitTrack**, a (fictional) chain of fitness clubs in Ho Chi Minh City. `class_attendance` is in **long** format (one row per member, gym, class and week) and `member_survey` is in **wide** format (one column per survey question). The monthly report needs the gym × class matrix with a **Total** row and a **Total** column.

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

- `pivot_table(index='gym', columns='class_type', values='visits', aggfunc='sum', fill_value=0, margins=True, margins_name='Total')`.
- Return it with `gym` as a column (the last row has `gym == 'Total'`). Values as integers.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `gym` | Gym or 'Total' |
| 2 | `<class_type> …` | Visits per class |
| 3 | `Total` | Row total |

**Sorting:** The gyms in alphabetical order, then the `Total` row last. **Row order is checked.**

## Example output on the sample data (4/4 rows)

| gym | HIIT | Pilates | Spin | Yoga | Total |
|---|---|---|---|---|---|
| District 1 | 10 | 0 | 0 | 2 | 12 |
| Phu My Hung | 0 | 5 | 5 | 0 | 10 |
| Thao Dien | 4 | 13 | 10 | 9 | 36 |
| Total | 14 | 18 | 15 | 11 | 58 |

## Notes

- Tables are loaded like `pd.read_csv`: an `int` column that has missing values arrives as `float64` with `NaN`; dates arrive as `datetime64`.
- The DataFrame index is ignored: keep group keys as **columns** (`reset_index()` or `as_index=False`).
- Your function is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
