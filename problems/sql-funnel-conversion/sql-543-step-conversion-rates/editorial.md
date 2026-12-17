## Approach

1. Count distinct users per step in a CTE.
2. `LAG(users) OVER (ORDER BY step_no)` = previous step; `FIRST_VALUE(users)` = step 1.
3. Protect divisions with NULLIF(…, 0) and multiply by 100.0.

## Reference query

```sql
WITH steps(step_no, step) AS (
    VALUES (1, 'visit'), (2, 'view_product'), (3, 'add_to_cart'), (4, 'checkout'), (5, 'purchase')
), c AS (
            SELECT s.step_no, s.step, COUNT(DISTINCT e.user_id) AS users
            FROM steps s LEFT JOIN events e ON e.event = s.step
            GROUP BY s.step_no, s.step
        )
        SELECT step_no, step, users,
               ROUND(users * 100.0 / NULLIF(LAG(users) OVER (ORDER BY step_no), 0), 1)   AS step_rate,
               ROUND(users * 100.0 / NULLIF(FIRST_VALUE(users) OVER (ORDER BY step_no), 0), 1) AS overall_rate
        FROM c
        ORDER BY step_no;
```

## Common mistakes

- step_rate divides by step 1 and overall_rate by the previous step
- rates computed on event counts
- uses LEAD (next step) instead of LAG

## Try it yourself

Close this tab, rewrite the query from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
