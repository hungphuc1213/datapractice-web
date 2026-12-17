# Ratings vs Watch Time (Join on Two Keys)

> Topic: **Combining Tables: merge, join & concat** · Difficulty: **medium** · Language: **Python (pandas)**

## Context

You are a Data Analyst at **CineVerse**, a (fictional) video streaming service in Southeast Asia. `users` are subscribers, `titles` is the catalogue, `watch_sessions` has one row per viewing session and `ratings` holds star ratings. Do people who rate a title highly also watch it longer? Compare each rating with that user's minutes on that title.

This problem only uses the tables `watch_sessions`, `ratings`.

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

**`ratings`**

| Column | Type | Description |
|---|---|---|
| `user_id` | int | User |
| `title_id` | int | Title |
| `rating` | int | Stars 1-5. A user rates a title at most once |
| `rated_at` | datetime64 | Rating date |

## Function

Write a function that receives the tables as DataFrames (parameter names = table names) and **returns a DataFrame**:

```python
def solve(watch_sessions, ratings):
    ...
```

## Requirements

- Per (`user_id`, `title_id`): `minutes` = total minutes watched.
- Merge onto `ratings` on **both** keys; ratings without viewing get `minutes = 0`.
- Return `user_id`, `title_id`, `rating`, `minutes` (integer).

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `user_id` | User |
| 2 | `title_id` | Title |
| 3 | `rating` | Stars |
| 4 | `minutes` | Minutes this user watched this title |

**Sorting:** Not required (rows can be in any order).

## Example output on the sample data (14/14 rows)

| user_id | title_id | rating | minutes |
|---|---|---|---|
| 109 | 2 | 4 | 0 |
| 104 | 3 | 3 | 65 |
| 101 | 8 | 5 | 0 |
| 104 | 8 | 3 | 0 |
| 104 | 1 | 5 | 0 |
| 102 | 4 | 5 | 40 |
| 109 | 7 | 3 | 0 |
| 104 | 7 | 1 | 0 |
| 103 | 3 | 1 | 0 |
| 105 | 1 | 1 | 52 |
| 101 | 7 | 5 | 5 |
| 102 | 3 | 3 | 0 |
| 107 | 8 | 4 | 0 |
| 101 | 4 | 3 | 0 |

## Notes

- Tables are loaded like `pd.read_csv`: an `int` column that has missing values arrives as `float64` with `NaN`; dates arrive as `datetime64`.
- The DataFrame index is ignored: keep group keys as **columns** (`reset_index()` or `as_index=False`).
- Your function is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
