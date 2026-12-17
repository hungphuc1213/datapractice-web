# Sessions of Removed Titles

> Topic: **Combining Tables: merge, join & concat** · Difficulty: **medium** · Language: **Python (pandas)**

## Context

You are a Data Analyst at **CineVerse**, a (fictional) video streaming service in Southeast Asia. `users` are subscribers, `titles` is the catalogue, `watch_sessions` has one row per viewing session and `ratings` holds star ratings. Data quality: some sessions point to titles that are no longer in the catalogue.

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

- Find sessions whose `title_id` has no match in `titles`.
- Return `session_id`, `title_id`, `minutes_watched`.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `session_id` | Session |
| 2 | `title_id` | Unknown title ID |
| 3 | `minutes_watched` | Minutes |

**Sorting:** Not required (rows can be in any order).

## Example output on the sample data (1/1 rows)

| session_id | title_id | minutes_watched |
|---|---|---|
| 1 | 99 | 110 |

## Notes

- Tables are loaded like `pd.read_csv`: an `int` column that has missing values arrives as `float64` with `NaN`; dates arrive as `datetime64`.
- The DataFrame index is ignored: keep group keys as **columns** (`reset_index()` or `as_index=False`).
- Your function is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
