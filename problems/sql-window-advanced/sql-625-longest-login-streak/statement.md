# Longest Login Streak

> Course: **Intermediate SQL** · Topic: **Advanced Window Functions** · Difficulty: **hard** · Dialect: **PostgreSQL**

## Context

You are a Data Analyst at PlayNow, a fictional mobile game studio. The app logs every time a player opens the game. `logins` already keeps one row per player and day. A **streak** is a run of consecutive calendar days.

## Data

**`logins`**

| Column | Type | Description |
|---|---|---|
| `player_id` | INTEGER | player id |
| `login_day` | DATE | a day the player opened the game (one row per player and day) |

## Requirements

- Per player: `longest_streak` = number of days of the longest run of consecutive days, and `streak_start` = first day of that run (if two runs are equally long, the earlier one).
- `active_days`: number of login days.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `player_id` | player id |
| 2 | `active_days` | login days |
| 3 | `longest_streak` | days in the longest run |
| 4 | `streak_start` | first day of that run |

**Sorting:** By `player_id` ascending.

## Example output on the sample data (3/3 rows)

| player_id | active_days | longest_streak | streak_start |
|---|---|---|---|
| 1 | 8 | 6 | 2026-03-10 |
| 2 | 6 | 3 | 2026-03-02 |
| 3 | 8 | 2 | 2026-03-12 |

## Notes

- Only `SELECT` / `WITH` statements are allowed (one statement).
- Your query is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
