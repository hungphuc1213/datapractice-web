## Approach

1. Map each step name to its position with a CASE, so the funnel can be ordered.
2. COUNT(DISTINCT user_id) removes the repeated logs.
3. LAG over the step position gives the previous step's users.

## Reference query

```sql
WITH s AS (
    SELECT funnel_step,
           CASE funnel_step WHEN 'open_app' THEN 1 WHEN 'pick_movie' THEN 2 WHEN 'pick_seat' THEN 3 ELSE 4 END AS step_no,
           COUNT(DISTINCT user_id) AS users
    FROM funnel_events
    GROUP BY funnel_step
),
c AS (
    SELECT funnel_step, step_no, users, LAG(users) OVER (ORDER BY step_no) AS prev_users
    FROM s
)
SELECT funnel_step, users,
       ROUND(users * 100.0 / prev_users, 2) AS step_conversion,
       prev_users - users AS lost_users
FROM c
ORDER BY step_no;
```

## Common mistakes

- counts events instead of distinct users
- compares every step with the first step instead of the previous one

## Try it yourself

Close this tab, rewrite the query from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
