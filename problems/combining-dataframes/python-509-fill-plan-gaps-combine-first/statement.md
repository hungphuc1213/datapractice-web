# Fill Missing Plan Data (combine_first)

> Topic: **Combining Tables: merge, join & concat** · Difficulty: **medium** · Language: **Python (pandas)**

## Context

You are a Data Analyst at **CineVerse**, a (fictional) video streaming service in Southeast Asia. `users` are subscribers, `titles` is the catalogue, `watch_sessions` has one row per viewing session and `ratings` holds star ratings. The CRM export of a user's preferred genre is incomplete. Where it is missing, use the genre of the title the user rated highest.

This problem only uses the tables `users`, `ratings`, `titles`.

## Data

**`users`**

| Column | Type | Description |
|---|---|---|
| `user_id` | int | User ID (unique) |
| `country` | str | Country code, e.g. `'VN'`, `'TH'`, `'PH'` |
| `signup_date` | datetime64 | Signup date |
| `plan` | str | `'Basic'`, `'Standard'` or `'Premium'` |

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
def solve(users, ratings, titles):
    ...
```

## Requirements

- CRM value: users whose `user_id` is **even** have `crm_genre = 'Drama'`, odd users have none (build this column yourself: `np.where(users['user_id'] % 2 == 0, 'Drama', None)`).
- Fallback: for each user, the genre of their highest-rated title (ties: the smallest `title_id`). The genre comes from the `titles` table, which is also passed to `solve`.
- `favourite_genre` = CRM value, or the fallback when the CRM value is missing (`combine_first` on Series indexed by `user_id`); users with neither stay missing.
- Return every user with `user_id`, `favourite_genre`.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `user_id` | User |
| 2 | `favourite_genre` | CRM genre, else top-rated genre, else NaN |

**Sorting:** Not required (rows can be in any order).

## Example output on the sample data (10/10 rows)

| user_id | favourite_genre |
|---|---|
| 100 | Drama |
| 101 | Documentary |
| 102 | Drama |
| 103 | Action |
| 104 | Drama |
| 105 | Drama |
| 106 | Drama |
| 107 | Drama |
| 108 | Drama |
| 109 | Action |

## Notes

- Tables are loaded like `pd.read_csv`: an `int` column that has missing values arrives as `float64` with `NaN`; dates arrive as `datetime64`.
- The DataFrame index is ignored: keep group keys as **columns** (`reset_index()` or `as_index=False`).
- Your function is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
