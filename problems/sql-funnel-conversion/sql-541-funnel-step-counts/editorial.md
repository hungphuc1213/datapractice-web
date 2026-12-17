## Approach

1. A small list of steps with their order (`VALUES` in a CTE) fixes the funnel order and guarantees a row for each step.
2. LEFT JOIN the events and count `DISTINCT user_id`; COUNT of a column gives 0 for a step without events.

## Reference query

```sql
WITH steps(step_no, step) AS (
    VALUES (1, 'visit'), (2, 'view_product'), (3, 'add_to_cart'), (4, 'checkout'), (5, 'purchase')
)
        SELECT s.step_no, s.step, COUNT(DISTINCT e.user_id) AS users
        FROM steps s
        LEFT JOIN events e ON e.event = s.step
        GROUP BY s.step_no, s.step
        ORDER BY s.step_no;
```

## Common mistakes

- COUNT(*) counts events, so repeated events inflate the step
- sorts the steps alphabetically
- groups the events table only: no step_no and no row for an unreached step

## Try it yourself

Close this tab, rewrite the query from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
