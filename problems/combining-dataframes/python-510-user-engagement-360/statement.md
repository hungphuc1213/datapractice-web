# 360° User Engagement Table

> Topic: **Combining Tables: merge, join & concat** · Difficulty: **hard** · Language: **Python (pandas)**

## Context

You are a Data Analyst at **CineVerse**, a (fictional) video streaming service in Southeast Asia. `users` are subscribers, `titles` is the catalogue, `watch_sessions` has one row per viewing session and `ratings` holds star ratings. CRM wants one row per subscriber that combines viewing and rating behaviour.

This problem only uses the tables `users`, `watch_sessions`, `ratings`.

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
def solve(users, watch_sessions, ratings):
    ...
```

## Requirements

- Every user appears once.
- `sessions`, `minutes` from `watch_sessions` (0 when none); `ratings_given` = number of ratings, `avg_rating` = mean rating rounded to **2 decimals** (missing when no rating).
- `segment`: `'Inactive'` when `sessions == 0`; `'Critic'` when `ratings_given >= 3`; `'Binger'` when `minutes >= 300`; otherwise `'Casual'` (first match wins).
- Return `user_id`, `plan`, `sessions`, `minutes`, `ratings_given`, `avg_rating`, `segment`, sorted by `user_id`.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `user_id` | User |
| 2 | `plan` | Plan |
| 3 | `sessions` | Sessions |
| 4 | `minutes` | Minutes |
| 5 | `ratings_given` | Ratings given |
| 6 | `avg_rating` | Average stars (NaN when none) |
| 7 | `segment` | Segment |

**Sorting:** `user_id` ascending. **Row order is checked.**

## Example output on the sample data (10/10 rows)

| user_id | plan | sessions | minutes | ratings_given | avg_rating | segment |
|---|---|---|---|---|---|---|
| 100 | Basic | 1 | 25 | 0 | NaN | Casual |
| 101 | Standard | 3 | 29 | 3 | 4.33 | Critic |
| 102 | Standard | 5 | 131 | 2 | 4 | Casual |
| 103 | Standard | 0 | 0 | 1 | 1 | Inactive |
| 104 | Standard | 4 | 245 | 4 | 3 | Critic |
| 105 | Standard | 6 | 247 | 1 | 1 | Casual |
| 106 | Standard | 4 | 217 | 0 | NaN | Casual |
| 107 | Basic | 0 | 0 | 1 | 4 | Inactive |
| 108 | Standard | 2 | 107 | 0 | NaN | Casual |
| 109 | Premium | 1 | 130 | 2 | 3.5 | Casual |

## Notes

- Tables are loaded like `pd.read_csv`: an `int` column that has missing values arrives as `float64` with `NaN`; dates arrive as `datetime64`.
- The DataFrame index is ignored: keep group keys as **columns** (`reset_index()` or `as_index=False`).
- Your function is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
