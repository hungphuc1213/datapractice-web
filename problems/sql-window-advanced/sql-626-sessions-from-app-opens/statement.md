# Sessions from App Opens

> Course: **Intermediate SQL** · Topic: **Advanced Window Functions** · Difficulty: **hard** · Dialect: **PostgreSQL**

## Context

You are a Data Analyst at PlayNow, a fictional mobile game studio. The app logs every time a player opens the game. A **session** groups app opens of the same player that are **at most 30 minutes** apart; a gap of more than 30 minutes starts a new session.

## Data

**`app_opens`**

| Column | Type | Description |
|---|---|---|
| `player_id` | INTEGER | player id |
| `opened_at` | TIMESTAMP | time the game was opened |

## Requirements

- A gap of exactly 30 minutes stays in the same session; 31 minutes starts a new one.
- Per player: `sessions` (number of sessions), `opens` (number of app opens), `avg_opens_per_session` = opens / sessions, rounded to 2 decimals.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `player_id` | player id |
| 2 | `sessions` | number of sessions |
| 3 | `opens` | app opens |
| 4 | `avg_opens_per_session` | opens / sessions, 2 decimals |

**Sorting:** By `player_id` ascending.

## Example output on the sample data (3/3 rows)

| player_id | sessions | opens | avg_opens_per_session |
|---|---|---|---|
| 1 | 3 | 7 | 2.33 |
| 2 | 2 | 6 | 3 |
| 3 | 5 | 7 | 1.4 |

## Notes

- Only `SELECT` / `WITH` statements are allowed (one statement).
- Your query is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
