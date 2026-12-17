# Add Title Details to Watch Sessions

> Topic: **Combining Tables: merge, join & concat** · Difficulty: **easy** · Language: **Python (pandas)**

## Context

You are a Data Analyst at **CineVerse**, a (fictional) video streaming service in Southeast Asia. `users` are subscribers, `titles` is the catalogue, `watch_sessions` has one row per viewing session and `ratings` holds star ratings. The content team wants every viewing session next to the title's name and genre. Sessions of removed titles are left out.

This problem only uses the tables `watch_sessions`, `titles`.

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

**`titles`**

| Column | Type | Description |
|---|---|---|
| `title_id` | int | Title ID (unique) |
| `title_name` | str | Title |
| `genre` | str | Genre |
| `release_year` | int | Release year |
| `content_type` | str | `'Movie'` or `'Series'` |

## Function

Write a function that receives the tables as DataFrames (parameter names = table names) and **returns a DataFrame**:

```python
def solve(watch_sessions, titles):
    ...
```

## Requirements

- Inner merge `watch_sessions` with `titles` on `title_id`.
- Return `session_id`, `user_id`, `title_name`, `genre`, `minutes_watched`.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `session_id` | Session |
| 2 | `user_id` | Viewer |
| 3 | `title_name` | Title |
| 4 | `genre` | Genre |
| 5 | `minutes_watched` | Minutes |

**Sorting:** Not required (rows can be in any order).

## Example output on the sample data (25/25 rows)

| session_id | user_id | title_name | genre | minutes_watched |
|---|---|---|---|---|
| 2 | 102 | Silent Harbor | Drama | 12 |
| 3 | 108 | Rice Field Dreams | Thriller | 12 |
| 4 | 105 | Saigon Run | Documentary | 5 |
| 5 | 106 | Saigon Run | Documentary | 130 |
| 6 | 102 | Silent Harbor | Drama | 55 |
| 7 | 104 | Neon Monsoon | Action | 70 |
| 8 | 102 | Rice Field Dreams | Thriller | 40 |
| 9 | 105 | Silent Harbor | Drama | 40 |
| 10 | 102 | Saigon Run | Documentary | 12 |
| 11 | 104 | The Last Ferry | Action | 25 |
| 12 | 109 | Silent Harbor | Drama | 130 |
| 13 | 106 | Midnight Pho | Comedy | 5 |
| 14 | 101 | Saigon Run | Documentary | 5 |
| 15 | 106 | Saigon Run | Documentary | 70 |
| 16 | 101 | The Last Ferry | Action | 12 |
| 17 | 105 | Saigon Run | Documentary | 55 |
| 18 | 101 | Silent Harbor | Drama | 12 |
| 19 | 105 | Silent Harbor | Drama | 12 |
| 20 | 106 | Silent Harbor | Drama | 12 |
| 21 | 105 | Rice Field Dreams | Thriller | 25 |
| 22 | 100 | Saigon Run | Documentary | 25 |
| 23 | 104 | The Last Ferry | Action | 40 |
| 24 | 102 | Saigon Run | Documentary | 12 |
| 25 | 108 | Midnight Pho | Comedy | 95 |
| 26 | 104 | Midnight Pho | Comedy | 110 |

## Notes

- Tables are loaded like `pd.read_csv`: an `int` column that has missing values arrives as `float64` with `NaN`; dates arrive as `datetime64`.
- The DataFrame index is ignored: keep group keys as **columns** (`reset_index()` or `as_index=False`).
- Your function is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
