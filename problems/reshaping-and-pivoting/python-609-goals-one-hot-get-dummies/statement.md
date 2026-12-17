# One-Hot Encode Member Goals (get_dummies)

> Topic: **Pivot Tables & Reshaping** · Difficulty: **medium** · Language: **Python (pandas)**

## Context

You are a Data Analyst at **FitTrack**, a (fictional) chain of fitness clubs in Ho Chi Minh City. `class_attendance` is in **long** format (one row per member, gym, class and week) and `member_survey` is in **wide** format (one column per survey question). The data science team wants goals as 0/1 columns, one per goal, to feed a model.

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

- `member_survey['goals'].str.get_dummies(sep='|')` gives one 0/1 column per goal present in the data (alphabetical); members without goals get all 0.
- Prefix each goal column with `goal_` and replace spaces with `_` (e.g. `goal_weight_loss`).
- Return `member_id` followed by the goal columns.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `member_id` | Member |
| 2 | `goal_<name>` | 1 when the member picked that goal, else 0 |

**Sorting:** Not required (rows can be in any order).

## Example output on the sample data (8/8 rows)

| member_id | goal_endurance | goal_flexibility | goal_strength | goal_weight_loss |
|---|---|---|---|---|
| 2001 | 1 | 0 | 0 | 0 |
| 2002 | 0 | 0 | 0 | 0 |
| 2003 | 0 | 0 | 1 | 1 |
| 2004 | 0 | 1 | 0 | 1 |
| 2005 | 0 | 0 | 0 | 0 |
| 2006 | 0 | 0 | 0 | 1 |
| 2007 | 0 | 1 | 0 | 0 |
| 2008 | 0 | 0 | 0 | 0 |

## Notes

- Tables are loaded like `pd.read_csv`: an `int` column that has missing values arrives as `float64` with `NaN`; dates arrive as `datetime64`.
- The DataFrame index is ignored: keep group keys as **columns** (`reset_index()` or `as_index=False`).
- Your function is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
