# Time to Value

> Topic: **Activation and Product Usage** · Difficulty: **easy** · Language: **Python (pandas)**

## Context

You are a Product Analyst at **Nodara**, a (fictional) project-management app sold by subscription. New users understand Nodara when they open their first report. How long does that take, and how many never get there?

## Data

**`signups`**

| Column | Type | Description |
|---|---|---|
| `user_id` | int | User |
| `company_size` | str | `1-10`, `11-50` or `51+` |
| `signed_up_at` | datetime64 | Sign-up |

**`events`**

| Column | Type | Description |
|---|---|---|
| `user_id` | int | User |
| `event` | str | `login` or `first_report`; an event can be logged several times |
| `event_at` | datetime64 | Time |

## Function

Write a function that receives the tables as DataFrames (parameter names = table names) and **returns a DataFrame**:

```python
def solve(signups, events):
    ...
```

## Requirements

- Time to value = hours from the sign-up to the **earliest** `first_report`.
- `reached_pct` = users with a report / all users × 100, 1 decimal.
- `median_hours` = median over the users who got there, 1 decimal.
- `within_24h_pct` = users with a report within 24 hours / **all** users × 100, 1 decimal.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `company_size` | Company size |
| 2 | `users` | Sign-ups |
| 3 | `reached_pct` | Users who got there |
| 4 | `median_hours` | Median time to value (hours) |
| 5 | `within_24h_pct` | Within one day |

**Sorting:** `company_size`. **Row order is checked.**

## Example output on the sample data (3/3 rows)

| company_size | users | reached_pct | median_hours | within_24h_pct |
|---|---|---|---|---|
| 1-10 | 23 | 82.6 | 3.3 | 78.3 |
| 11-50 | 15 | 60 | 17.4 | 53.3 |
| 51+ | 10 | 90 | 30.2 | 40 |

## Notes

- Tables are loaded like `pd.read_csv`: an `int` column that has missing values arrives as `float64` with `NaN`; dates arrive as `datetime64`.
- The DataFrame index is ignored: keep group keys as **columns** (`reset_index()` or `as_index=False`).
- Your function is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
