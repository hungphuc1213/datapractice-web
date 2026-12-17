## Approach

1. `generate_series(start, stop, INTERVAL '1 day')` creates one row per day (a date spine).
2. LEFT JOIN the events with every condition **in ON**, matching the half-open day `[day, day + 1)`.
3. Count a column of the events table so empty days give 0.

## Reference query

```sql
WITH cal AS (
    SELECT generate_series(DATE '2026-03-01', DATE '2026-03-14', INTERVAL '1 day')::date AS day
)
SELECT c.day,
       COUNT(e.user_id)          AS purchases,
       COUNT(DISTINCT e.user_id) AS buyers
FROM cal c
LEFT JOIN events e
       ON e.event = 'purchase'
      AND e.event_time >= c.day
      AND e.event_time <  c.day + 1
GROUP BY c.day
ORDER BY c.day;
```

## Common mistakes

- groups the events only: days without purchases disappear
- puts `event = 'purchase'` in WHERE, which turns the LEFT JOIN into an inner join
- COUNT(*) gives 1 on empty days

## Try it yourself

Close this tab, rewrite the query from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
