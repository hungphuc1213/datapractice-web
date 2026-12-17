# Title Rating vs Genre Rating

> Topic: **Combining Tables: merge, join & concat** · Difficulty: **medium** · Language: **Python (pandas)**

## Context

You are a Data Analyst at **CineVerse**, a (fictional) video streaming service in Southeast Asia. `users` are subscribers, `titles` is the catalogue, `watch_sessions` has one row per viewing session and `ratings` holds star ratings. Editors want to see whether a title is rated above or below its genre.

This problem only uses the tables `ratings`, `titles`.

## Data

**`ratings`**

| Column | Type | Description |
|---|---|---|
| `user_id` | int | User |
| `title_id` | int | Title |
| `rating` | int | Stars 1-5. A user rates a title at most once |
| `rated_at` | datetime64 | Rating date |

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
def solve(ratings, titles):
    ...
```

## Requirements

- `avg` per title = mean rating of the title; per genre = mean of **all ratings** of titles in that genre.
- Merge the two results so each rated title has `avg_title` and `avg_genre` (use `suffixes=('_title', '_genre')` on a column named `avg`).
- `diff` = `avg_title - avg_genre`. Round all three to **2 decimals** (compute `diff` from unrounded values).
- Return `title_id`, `title_name`, `genre`, `avg_title`, `avg_genre`, `diff` for titles with at least one rating, sorted by `diff` from high to low, then `title_id`.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `title_id` | Title ID |
| 2 | `title_name` | Title |
| 3 | `genre` | Genre |
| 4 | `avg_title` | Average rating of the title |
| 5 | `avg_genre` | Average rating of the genre |
| 6 | `diff` | Title minus genre |

**Sorting:** `diff` descending, then `title_id` ascending. **Row order is checked.**

## Example output on the sample data (6/6 rows)

| title_id | title_name | genre | avg_title | avg_genre | diff |
|---|---|---|---|---|---|
| 2 | Neon Monsoon | Action | 4 | 2.75 | 1.25 |
| 8 | Cloud Atlas Bay | Drama | 4 | 3.6 | 0.4 |
| 4 | Rice Field Dreams | Thriller | 4 | 4 | 0 |
| 7 | Saigon Run | Documentary | 3 | 3 | 0 |
| 3 | The Last Ferry | Action | 2.33 | 2.75 | -0.42 |
| 1 | Silent Harbor | Drama | 3 | 3.6 | -0.6 |

## Notes

- Tables are loaded like `pd.read_csv`: an `int` column that has missing values arrives as `float64` with `NaN`; dates arrive as `datetime64`.
- The DataFrame index is ignored: keep group keys as **columns** (`reset_index()` or `as_index=False`).
- Your function is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
