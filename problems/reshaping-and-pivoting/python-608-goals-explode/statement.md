# Count Member Goals (explode)

> Topic: **Pivot Tables & Reshaping** · Difficulty: **medium** · Language: **Python (pandas)**

## Context

You are a Data Analyst at **FitTrack**, a (fictional) chain of fitness clubs in Ho Chi Minh City. `class_attendance` is in **long** format (one row per member, gym, class and week) and `member_survey` is in **wide** format (one column per survey question). The survey stores several goals in one text cell. Count how many members picked each goal.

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

- Split `goals` on `|`, one row per goal with `explode`; ignore members without goals.
- A member who ticked the same goal twice counts **once** for it.
- Return `goal`, `members`, sorted by `members` from high to low, then `goal`.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `goal` | Goal |
| 2 | `members` | Members who picked it |

**Sorting:** `members` descending, then `goal` ascending. **Row order is checked.**

## Example output on the sample data (4/4 rows)

| goal | members |
|---|---|
| weight loss | 3 |
| flexibility | 2 |
| endurance | 1 |
| strength | 1 |

## Notes

- Tables are loaded like `pd.read_csv`: an `int` column that has missing values arrives as `float64` with `NaN`; dates arrive as `datetime64`.
- The DataFrame index is ignored: keep group keys as **columns** (`reset_index()` or `as_index=False`).
- Your function is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
