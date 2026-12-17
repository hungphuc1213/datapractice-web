# Every Title With Its Total Minutes

> Topic: **Combining Tables: merge, join & concat** · Difficulty: **medium** · Language: **Python (pandas)**

## Context

You are a Data Analyst at **CineVerse**, a (fictional) video streaming service in Southeast Asia. `users` are subscribers, `titles` is the catalogue, `watch_sessions` has one row per viewing session and `ratings` holds star ratings. The catalogue review needs every title, including those nobody watched.

This problem only uses the tables `titles`, `watch_sessions`.

## Data

**`titles`**

| Column | Type | Description |
|---|---|---|
| `title_id` | int | Title ID (unique) |
| `title_name` | str | Title |
| `genre` | str | Genre |
| `release_year` | int | Release year |
| `content_type` | str | `'Movie'` or `'Series'` |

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
def solve(titles, watch_sessions):
    ...
```

## Requirements

- `total_minutes` = sum of `minutes_watched` per title; **0** for titles with no session.
- `sessions` = number of sessions; **0** when none.
- Sessions of removed titles are ignored.
- Return `title_id`, `title_name`, `sessions`, `total_minutes` (both integers), sorted by `total_minutes` from high to low, then `title_id`.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `title_id` | Title ID |
| 2 | `title_name` | Title |
| 3 | `sessions` | Number of sessions |
| 4 | `total_minutes` | Minutes watched |

**Sorting:** `total_minutes` descending, then `title_id` ascending. **Row order is checked.**

## Example output on the sample data (8/8 rows)

| title_id | title_name | sessions | total_minutes |
|---|---|---|---|
| 7 | Saigon Run | 8 | 314 |
| 1 | Silent Harbor | 7 | 273 |
| 5 | Midnight Pho | 3 | 210 |
| 3 | The Last Ferry | 3 | 77 |
| 4 | Rice Field Dreams | 3 | 77 |
| 2 | Neon Monsoon | 1 | 70 |
| 6 | Paper Lanterns | 0 | 0 |
| 8 | Cloud Atlas Bay | 0 | 0 |

## Notes

- Tables are loaded like `pd.read_csv`: an `int` column that has missing values arrives as `float64` with `NaN`; dates arrive as `datetime64`.
- The DataFrame index is ignored: keep group keys as **columns** (`reset_index()` or `as_index=False`).
- Your function is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
