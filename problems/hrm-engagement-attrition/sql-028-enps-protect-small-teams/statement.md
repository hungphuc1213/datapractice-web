# eNPS That Protects Small Teams

> Course: **HR & People Analytics** · Topic: **Engagement & Attrition** · Difficulty: **easy** · Dialect: **PostgreSQL**

## Context

You are a People Analyst at **Orion Tech**, a (fictional) software company. The survey is closed. HR promised that nobody can be identified. Calculate the eNPS and keep that promise.

## Data

**`teams`**

| Column | Type | Description |
|---|---|---|
| `team` | TEXT | team |
| `employees` | INTEGER | employees invited |

**`answers`**

| Column | Type | Description |
|---|---|---|
| `answer_id` | INTEGER | answer |
| `team` | TEXT | team |
| `score` | INTEGER | 0 to 10 |

## Requirements

- One row for every team, also without answers.
- `response_rate_pct` = answers / employees × 100, 1 decimal.
- `enps` = % of scores 9–10 minus % of scores 0–6, 1 decimal, over **all** answers of the team. NULL when there are fewer than 5 answers.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `team` | team |
| 2 | `employees` | employees invited |
| 3 | `answers` | answers |
| 4 | `response_rate_pct` | response rate |
| 5 | `enps` | eNPS or NULL |

**Sorting:** By `team` A→Z.

## Example output on the sample data (6/6 rows)

| team | employees | answers | response_rate_pct | enps |
|---|---|---|---|---|
| Backend | 24 | 19 | 79.2 | 47.4 |
| Design | 6 | 4 | 66.7 | NULL |
| Legal | 3 | 0 | 0 | NULL |
| Marketing | 16 | 6 | 37.5 | -16.7 |
| Sales | 30 | 25 | 83.3 | 40 |
| Support | 26 | 15 | 57.7 | -40 |

## Notes

- Only `SELECT` / `WITH` statements are allowed (one statement).
- Your query is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
