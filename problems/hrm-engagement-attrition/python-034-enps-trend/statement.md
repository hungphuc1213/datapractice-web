# eNPS Trend with Honest Notes

> Topic: **Engagement and Attrition** · Difficulty: **easy** · Language: **Python (pandas)**

## Context

You are a People Analyst at **Orion Tech**, a (fictional) software company. The management compares two surveys. Some scores must stay hidden, and one of them only looks better because half of the team did not answer.

## Data

**`answers`**

| Column | Type | Description |
|---|---|---|
| `year` | int | 2025 or 2026 |
| `team` | str | Team |
| `score` | int | 0 to 10 |

**`teams`**

| Column | Type | Description |
|---|---|---|
| `team` | str | Team |
| `employees` | int | Employees in 2026 |

## Function

Write a function that receives the tables as DataFrames (parameter names = table names) and **returns a DataFrame**:

```python
def solve(answers, teams):
    ...
```

## Requirements

- eNPS = % of scores 9–10 minus % of scores 0–6, 1 decimal. `NaN` when a team has fewer than 5 answers in that year.
- `change` = 2026 − 2025 from the unrounded values, 1 decimal.
- `response_2026_pct` = answers in 2026 / employees × 100, 1 decimal.
- `note`: `hidden, fewer than 5 answers` when the score of 2026 is hidden; otherwise `low response, compare with care` below 50%; otherwise empty text.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `team` | Team |
| 2 | `enps_2025` | eNPS 2025 |
| 3 | `enps_2026` | eNPS 2026 |
| 4 | `change` | Change |
| 5 | `response_2026_pct` | Response rate |
| 6 | `note` | Note or empty text |

**Sorting:** `team` A → Z. **Row order is checked.**

## Example output on the sample data (4/4 rows)

| team | enps_2025 | enps_2026 | change | response_2026_pct | note |
|---|---|---|---|---|---|
| Backend | 45.5 | 47.6 | 2.2 | 75 |  |
| Design | 11.1 |  |  | 9.4 | hidden, fewer than 5 answers |
| Sales | 0 | -19.2 | -19.2 | 92.9 |  |
| Support | -65.2 | 0 | 65.2 | 39.3 | low response, compare with care |

## Notes

- Tables are loaded like `pd.read_csv`: an `int` column that has missing values arrives as `float64` with `NaN`; dates arrive as `datetime64`.
- The DataFrame index is ignored: keep group keys as **columns** (`reset_index()` or `as_index=False`).
- Your function is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
