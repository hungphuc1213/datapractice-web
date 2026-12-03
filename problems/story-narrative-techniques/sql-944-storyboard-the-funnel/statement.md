# Storyboard the Funnel

> Course: **Data Storytelling** · Topic: **Narrative Flow & Techniques** · Difficulty: **medium** · Dialect: **PostgreSQL**

## Context

You are a Data Analyst at GoTicket, a fictional movie-ticket app. You are storyboarding a deck about the purchase funnel and want the slide that shows where people drop off. Events can be logged more than once per user.

## Data

**`funnel_events`**

| Column | Type | Description |
|---|---|---|
| `user_id` | INTEGER | user |
| `funnel_step` | TEXT | 'open_app', 'pick_movie', 'pick_seat' or 'pay' |
| `event_date` | DATE | day of the event |

## Requirements

- Funnel order: open_app → pick_movie → pick_seat → pay. Per step: `users` = **distinct** users who reached it.
- `step_conversion` = users of the step / users of the **previous** step × 100 (2 decimals; NULL for the first step).
- `lost_users` = users of the previous step − users of the step (NULL for the first step).

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `funnel_step` | funnel step |
| 2 | `users` | distinct users |
| 3 | `step_conversion` | % of the previous step |
| 4 | `lost_users` | users lost since the previous step |

**Sorting:** In funnel order (open_app first).

## Example output on the sample data (4/4 rows)

| funnel_step | users | step_conversion | lost_users |
|---|---|---|---|
| open_app | 45 | NULL | NULL |
| pick_movie | 34 | 75.56 | 11 |
| pick_seat | 22 | 64.71 | 12 |
| pay | 13 | 59.09 | 9 |

## Notes

- Only `SELECT` / `WITH` statements are allowed (one statement).
- Your query is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
