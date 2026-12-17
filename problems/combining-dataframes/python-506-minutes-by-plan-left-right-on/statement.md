# Minutes by Plan and Country

> Topic: **Combining Tables: merge, join & concat** · Difficulty: **medium** · Language: **Python (pandas)**

## Context

You are a Data Analyst at **CineVerse**, a (fictional) video streaming service in Southeast Asia. `users` are subscribers, `titles` is the catalogue, `watch_sessions` has one row per viewing session and `ratings` holds star ratings. Product compares engagement across plans and countries.

This problem only uses the tables `watch_sessions`, `users`.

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

**`users`**

| Column | Type | Description |
|---|---|---|
| `user_id` | int | User ID (unique) |
| `country` | str | Country code, e.g. `'VN'`, `'TH'`, `'PH'` |
| `signup_date` | datetime64 | Signup date |
| `plan` | str | `'Basic'`, `'Standard'` or `'Premium'` |

## Function

Write a function that receives the tables as DataFrames (parameter names = table names) and **returns a DataFrame**:

```python
def solve(watch_sessions, users):
    ...
```

## Requirements

- Merge each session with its user (`validate='many_to_one'`: each session has one user).
- Per `plan` and `country`: `viewers` = distinct users with at least one session, `minutes` = total minutes, `minutes_per_viewer` = `minutes / viewers` rounded to **1 decimal**.
- Return `plan`, `country`, `viewers`, `minutes`, `minutes_per_viewer`, sorted by `plan`, then `country`.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `plan` | Plan |
| 2 | `country` | Country |
| 3 | `viewers` | Distinct viewers |
| 4 | `minutes` | Total minutes |
| 5 | `minutes_per_viewer` | Minutes per viewer, 1 decimal |

**Sorting:** `plan`, then `country`, both ascending. **Row order is checked.**

## Example output on the sample data (5/5 rows)

| plan | country | viewers | minutes | minutes_per_viewer |
|---|---|---|---|---|
| Basic | TH | 1 | 25 | 25 |
| Premium | VN | 1 | 130 | 130 |
| Standard | ID | 1 | 245 | 245 |
| Standard | PH | 2 | 354 | 177 |
| Standard | TH | 3 | 377 | 125.7 |

## Notes

- Tables are loaded like `pd.read_csv`: an `int` column that has missing values arrives as `float64` with `NaN`; dates arrive as `datetime64`.
- The DataFrame index is ignored: keep group keys as **columns** (`reset_index()` or `as_index=False`).
- Your function is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
