# Member × Class Matrix With Favourite Class

> Topic: **Pivot Tables & Reshaping** · Difficulty: **hard** · Language: **Python (pandas)**

## Context

You are a Data Analyst at **FitTrack**, a (fictional) chain of fitness clubs in Ho Chi Minh City. `class_attendance` is in **long** format (one row per member, gym, class and week) and `member_survey` is in **wide** format (one column per survey question). Coaches want one row per member: visits per class, total, favourite class and the member's average survey score.

## Data

**`class_attendance`**

| Column | Type | Description |
|---|---|---|
| `member_id` | int | Member |
| `gym` | str | Gym branch: `'District 1'`, `'Thao Dien'` or `'Phu My Hung'` |
| `class_type` | str | `'Yoga'`, `'HIIT'`, `'Spin'`, `'Pilates'` or `'Boxing'` |
| `week_start` | datetime64 | Monday of the week |
| `visits` | int | Visits that week (one row per member, gym, class and week) |

**`member_survey`**

| Column | Type | Description |
|---|---|---|
| `member_id` | int | Member (unique in this table) |
| `gym` | str | Home gym |
| `score_trainers` | int | Score 1-10 for trainers |
| `score_equipment` | int | Score 1-10 for equipment |
| `score_cleanliness` | int | Score 1-10 for cleanliness; **missing** when the question was skipped |
| `score_value` | int | Score 1-10 for value for money |
| `goals` | str | Goals ticked in the survey, separated by `|`, e.g. `'weight loss|strength'`; may be missing |

## Function

Write a function that receives the tables as DataFrames (parameter names = table names) and **returns a DataFrame**:

```python
def solve(class_attendance, member_survey):
    ...
```

## Requirements

- Visits per member and class (`pivot_table`, sum, 0 when none), only members present in `class_attendance`.
- `total` = sum across classes; `favourite` = class with the most visits (alphabetically first on ties).
- `avg_score` = mean of the member's non-missing `score_*` answers (via `melt`), rounded to **2 decimals**; missing when the member is not in the survey.
- Return `member_id`, the class columns (alphabetical), `total`, `favourite`, `avg_score`, sorted by `member_id`.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `member_id` | Member |
| 2 | `<class_type> …` | Visits per class |
| 3 | `total` | All visits |
| 4 | `favourite` | Most visited class |
| 5 | `avg_score` | Average survey score |

**Sorting:** `member_id` ascending. **Row order is checked.**

## Example output on the sample data (8/8 rows)

| member_id | HIIT | Pilates | Spin | Yoga | total | favourite | avg_score |
|---|---|---|---|---|---|---|---|
| 2001 | 0 | 5 | 1 | 0 | 6 | Pilates | 5.67 |
| 2002 | 6 | 0 | 0 | 2 | 8 | HIIT | 7.5 |
| 2003 | 0 | 5 | 5 | 2 | 12 | Pilates | 6.5 |
| 2004 | 4 | 0 | 0 | 0 | 4 | HIIT | 7.75 |
| 2005 | 0 | 0 | 2 | 5 | 7 | Yoga | 6.25 |
| 2006 | 0 | 8 | 3 | 2 | 13 | Pilates | 8.25 |
| 2007 | 4 | 0 | 0 | 0 | 4 | HIIT | 6.75 |
| 2008 | 0 | 0 | 4 | 0 | 4 | Spin | 8 |

## Notes

- Tables are loaded like `pd.read_csv`: an `int` column that has missing values arrives as `float64` with `NaN`; dates arrive as `datetime64`.
- The DataFrame index is ignored: keep group keys as **columns** (`reset_index()` or `as_index=False`).
- Your function is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
