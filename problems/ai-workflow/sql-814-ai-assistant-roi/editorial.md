## Approach

1. Any arithmetic with NULL gives NULL, and SUM skips it silently.
2. COALESCE the rework to 0 before subtracting.
3. COUNT(rework_min) counts only the tasks that were redone.

## A better request next time

The one-sentence request left this out, so the assistant had to guess. Add it, and the first draft is likely to be right:

```prompt-good
Compute the hours and the value the AI assistant saves per type of task.
rework_min is NULL when nothing had to be redone: count it as 0.
```

## Reference query

```sql
WITH s AS (
    SELECT task_type, rework_min, manual_min - ai_min - review_min - COALESCE(rework_min, 0) AS saved_min
    FROM ai_tasks
)
SELECT s.task_type, COUNT(*) AS tasks, ROUND(SUM(s.saved_min) / 60.0, 2) AS net_hours,
       ROUND(SUM(s.saved_min) / 60.0 * c.hourly_cost - c.licence_cost, 0) AS net_value,
       ROUND(COUNT(s.rework_min) * 100.0 / COUNT(*), 2) AS rework_rate
FROM s
CROSS JOIN cost_settings c
GROUP BY s.task_type, c.hourly_cost, c.licence_cost
ORDER BY net_value DESC, s.task_type;
```

## Common mistakes

- a NULL rework makes the saving NULL, so successful tasks are left out of the sum
- ignores the rework time

## Try it yourself

Close this tab, rewrite the query from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
