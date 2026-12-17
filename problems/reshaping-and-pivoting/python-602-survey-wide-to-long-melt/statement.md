# Survey From Wide to Long (melt)

> Topic: **Pivot Tables & Reshaping** · Difficulty: **easy** · Language: **Python (pandas)**

## Context

You are a Data Analyst at **FitTrack**, a (fictional) chain of fitness clubs in Ho Chi Minh City. `class_attendance` is in **long** format (one row per member, gym, class and week) and `member_survey` is in **wide** format (one column per survey question). The BI tool needs one row per member and question instead of one column per question.

This problem only uses the `member_survey` table.

## Data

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
def solve(member_survey):
    ...
```

## Requirements

- Melt the four `score_*` columns: `id_vars=['member_id', 'gym']`, new columns `aspect` and `score`.
- `aspect` without the `score_` prefix (e.g. `'trainers'`). Drop rows where `score` is missing.
- Return `member_id`, `gym`, `aspect`, `score`, sorted by `member_id`, then `aspect`.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `member_id` | Member |
| 2 | `gym` | Gym |
| 3 | `aspect` | 'trainers' / 'equipment' / 'cleanliness' / 'value' |
| 4 | `score` | Score |

**Sorting:** `member_id`, then `aspect`, both ascending. **Row order is checked.**

## Example output on the sample data (31/31 rows)

| member_id | gym | aspect | score |
|---|---|---|---|
| 2001 | Phu My Hung | equipment | 5 |
| 2001 | Phu My Hung | trainers | 7 |
| 2001 | Phu My Hung | value | 5 |
| 2002 | Thao Dien | cleanliness | 8 |
| 2002 | Thao Dien | equipment | 4 |
| 2002 | Thao Dien | trainers | 9 |
| 2002 | Thao Dien | value | 9 |
| 2003 | Thao Dien | cleanliness | 5 |
| 2003 | Thao Dien | equipment | 4 |
| 2003 | Thao Dien | trainers | 8 |
| 2003 | Thao Dien | value | 9 |
| 2004 | Phu My Hung | cleanliness | 6 |
| 2004 | Phu My Hung | equipment | 10 |
| 2004 | Phu My Hung | trainers | 7 |
| 2004 | Phu My Hung | value | 8 |
| 2005 | Thao Dien | cleanliness | 5 |
| 2005 | Thao Dien | equipment | 6 |
| 2005 | Thao Dien | trainers | 5 |
| 2005 | Thao Dien | value | 9 |
| 2006 | Phu My Hung | cleanliness | 7 |
| 2006 | Phu My Hung | equipment | 8 |
| 2006 | Phu My Hung | trainers | 10 |
| 2006 | Phu My Hung | value | 8 |
| 2007 | Thao Dien | cleanliness | 9 |
| 2007 | Thao Dien | equipment | 6 |
| 2007 | Thao Dien | trainers | 9 |
| 2007 | Thao Dien | value | 3 |
| 2008 | District 1 | cleanliness | 8 |
| 2008 | District 1 | equipment | 9 |
| 2008 | District 1 | trainers | 9 |
| 2008 | District 1 | value | 6 |

## Notes

- Tables are loaded like `pd.read_csv`: an `int` column that has missing values arrives as `float64` with `NaN`; dates arrive as `datetime64`.
- The DataFrame index is ignored: keep group keys as **columns** (`reset_index()` or `as_index=False`).
- Your function is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
