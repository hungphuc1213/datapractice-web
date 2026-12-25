## Approach

1. `COUNT(DISTINCT session_id)` per step.
2. A `CASE` gives the steps a number to sort by.
3. `LAG` reads the previous step.

## Reference query

```sql
WITH s AS (
    SELECT event_type AS step, CASE event_type WHEN 'visit' THEN 1 WHEN 'product' THEN 2 WHEN 'cart' THEN 3 ELSE 4 END AS step_no,
           COUNT(DISTINCT session_id) AS sessions
    FROM events GROUP BY event_type
)
SELECT step_no, step, sessions, ROUND(sessions * 100.0 / LAG(sessions) OVER (ORDER BY step_no), 1) AS step_rate_pct,
       LAG(sessions) OVER (ORDER BY step_no) - sessions AS lost
FROM s ORDER BY step_no;
```

## Common mistakes

- counts events: a person who opens three products is counted three times
- divides by the visits, so the weakest step stays hidden

## Try it yourself

Close this tab, rewrite the query from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
