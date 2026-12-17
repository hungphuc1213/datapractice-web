# Combine Mobile and TV Reports (concat)

> Topic: **Combining Tables: merge, join & concat** · Difficulty: **easy** · Language: **Python (pandas)**

## Context

You are a Data Analyst at **CineVerse**, a (fictional) video streaming service in Southeast Asia. `users` are subscribers, `titles` is the catalogue, `watch_sessions` has one row per viewing session and `ratings` holds star ratings. Two teams produce separate tables: one for Mobile sessions, one for TV sessions. Build one combined table.

This problem only uses the `watch_sessions` table.

## Data

**`watch_sessions`**

| Column | Type | Description |
|---|---|---|
| `session_id` | int | Session ID (unique) |
| `user_id` | int | Viewer (`users.user_id`) |
| `title_id` | int | Title watched (`titles.title_id`). A few sessions point to titles removed from the catalogue |
| `watch_date` | datetime64 | Date watched |
| `minutes_watched` | int | Minutes watched |
| `device` | str | `'TV'`, `'Mobile'`, `'Web'` or `'Tablet'` |

## Function

Write a function that receives the tables as DataFrames (parameter names = table names) and **returns a DataFrame**:

```python
def solve(watch_sessions):
    ...
```

## Requirements

- `mobile` = sessions with `device == 'Mobile'`, with a new column `source = 'mobile_team'`; `tv` = sessions with `device == 'TV'`, `source = 'tv_team'`.
- Stack `mobile` on top of `tv` with `pd.concat`, using a fresh 0..n-1 index (`ignore_index=True`).
- Return `session_id`, `device`, `minutes_watched`, `source`.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `session_id` | Session |
| 2 | `device` | Device |
| 3 | `minutes_watched` | Minutes |
| 4 | `source` | Which team's table |

**Sorting:** Mobile rows first, then TV rows, each in their original order. **Row order is checked.**

## Example output on the sample data (13/13 rows)

| session_id | device | minutes_watched | source |
|---|---|---|---|
| 7 | Mobile | 70 | mobile_team |
| 8 | Mobile | 40 | mobile_team |
| 12 | Mobile | 130 | mobile_team |
| 19 | Mobile | 12 | mobile_team |
| 25 | Mobile | 95 | mobile_team |
| 26 | Mobile | 110 | mobile_team |
| 3 | TV | 12 | tv_team |
| 10 | TV | 12 | tv_team |
| 14 | TV | 5 | tv_team |
| 18 | TV | 12 | tv_team |
| 20 | TV | 12 | tv_team |
| 22 | TV | 25 | tv_team |
| 24 | TV | 12 | tv_team |

## Notes

- Tables are loaded like `pd.read_csv`: an `int` column that has missing values arrives as `float64` with `NaN`; dates arrive as `datetime64`.
- The DataFrame index is ignored: keep group keys as **columns** (`reset_index()` or `as_index=False`).
- Your function is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
