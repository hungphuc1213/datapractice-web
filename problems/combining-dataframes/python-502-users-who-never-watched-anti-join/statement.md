# Users Who Never Watched (Anti-Join)

> Topic: **Combining Tables: merge, join & concat** · Difficulty: **easy** · Language: **Python (pandas)**

## Context

You are a Data Analyst at **CineVerse**, a (fictional) video streaming service in Southeast Asia. `users` are subscribers, `titles` is the catalogue, `watch_sessions` has one row per viewing session and `ratings` holds star ratings. Lifecycle marketing wants subscribers with no viewing session at all.

This problem only uses the tables `users`, `watch_sessions`.

## Data

**`users`**

| Column | Type | Description |
|---|---|---|
| `user_id` | int | User ID (unique) |
| `country` | str | Country code, e.g. `'VN'`, `'TH'`, `'PH'` |
| `signup_date` | datetime64 | Signup date |
| `plan` | str | `'Basic'`, `'Standard'` or `'Premium'` |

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
def solve(users, watch_sessions):
    ...
```

## Requirements

- Users that never appear in `watch_sessions`.
- Use `merge(..., how='left', indicator=True)` and keep `_merge == 'left_only'` (or an equivalent).
- Return `user_id`, `country`, `plan` (one row per user).

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `user_id` | User |
| 2 | `country` | Country |
| 3 | `plan` | Plan |

**Sorting:** Not required (rows can be in any order).

## Example output on the sample data (2/2 rows)

| user_id | country | plan |
|---|---|---|
| 103 | ID | Standard |
| 107 | VN | Basic |

## Notes

- Tables are loaded like `pd.read_csv`: an `int` column that has missing values arrives as `float64` with `NaN`; dates arrive as `datetime64`.
- The DataFrame index is ignored: keep group keys as **columns** (`reset_index()` or `as_index=False`).
- Your function is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
