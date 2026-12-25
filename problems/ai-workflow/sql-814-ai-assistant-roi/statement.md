# Capstone: Is the AI Assistant Worth It?

> Course: **AI for Data Analyst** · Topic: **AI Workflow & Capstone** · Difficulty: **hard** · Dialect: **PostgreSQL**

## Context

After three months, the CFO of Kite Commerce asks whether the AI assistant pays off. Each task records the usual manual time, the time spent with the assistant, the time spent checking the result, and the rework when the output was wrong (NULL = no rework).

You were in a hurry and sent the AI assistant one sentence:

```prompt-bad
Compute the hours and the value the AI assistant saves per type of task.
```

The query it wrote is already in the editor. It runs without an error, but **the result is not right yet**. Find the mistake and repair it. You do not have to start again from zero.

## Data

**`ai_tasks`**

| Column | Type | Description |
|---|---|---|
| `task_id` | INTEGER | task |
| `task_type` | TEXT | type of work |
| `manual_min` | INTEGER | usual minutes without AI |
| `ai_min` | INTEGER | minutes with the assistant |
| `review_min` | INTEGER | minutes to check the result |
| `rework_min` | INTEGER | minutes to redo wrong output, may be NULL |

**`cost_settings`**

| Column | Type | Description |
|---|---|---|
| `hourly_cost` | INTEGER | cost of one analyst hour (VND, one row) |
| `licence_cost` | INTEGER | licence cost per task type (VND) |

## Requirements

- Minutes saved per task = `manual_min` − `ai_min` − `review_min` − `rework_min` (NULL rework counts as 0).
- Per `task_type`: `tasks`, `net_hours` = saved minutes / 60 (2 decimals).
- `net_value` = saved minutes / 60 × `hourly_cost` − `licence_cost`, rounded to 0 decimals (use the unrounded hours).
- `rework_rate` = % of tasks with rework (2 decimals).

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `task_type` | type of work |
| 2 | `tasks` | number of tasks |
| 3 | `net_hours` | hours really saved |
| 4 | `net_value` | value after the licence (VND) |
| 5 | `rework_rate` | % of tasks redone |

**Sorting:** By `net_value` descending, then `task_type` A→Z.

## Example output on the sample data (3/3 rows)

| task_type | tasks | net_hours | net_value | rework_rate |
|---|---|---|---|---|
| Data cleaning | 9 | 4.93 | 241333 | 77.78 |
| Dashboard notes | 7 | 1.97 | -144333 | 71.43 |
| SQL drafting | 9 | 0.45 | -341500 | 44.44 |

## Need a hint?

> [!HINT] Hint 1
>
> What is `60 - 20 - NULL`? And what does `SUM` do with such a row? Look at the tasks where `rework_min` is empty.

> [!HINT] Hint 2 (close to the answer)
>
> Write `COALESCE(rework_min, 0)` inside the subtraction. Leave `COUNT(s.rework_min)` alone: it correctly counts only the tasks that were redone.

## Notes

- Only `SELECT` / `WITH` statements are allowed (one statement).
- Your query is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
