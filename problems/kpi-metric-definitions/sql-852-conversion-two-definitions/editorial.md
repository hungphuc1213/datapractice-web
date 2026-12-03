## Approach

1. GROUP BY day.
2. Numerator and denominator must use the same unit: sessions / sessions, distinct users / distinct users.
3. `COUNT(DISTINCT user_id) FILTER (WHERE purchased)` counts distinct buyers.

## Reference query

```sql
SELECT
    session_date,
    COUNT(*) AS sessions,
    COUNT(DISTINCT user_id) AS users,
    ROUND(COUNT(*) FILTER (WHERE purchased) * 100.0 / COUNT(*), 2) AS session_cr,
    ROUND(COUNT(DISTINCT user_id) FILTER (WHERE purchased) * 100.0 / COUNT(DISTINCT user_id), 2) AS user_cr
FROM app_sessions
GROUP BY session_date
ORDER BY session_date;
```

## Common mistakes

- user_cr counts purchasing sessions, not distinct buyers
- user_cr divides buyers by sessions

## Try it yourself

Close this tab, rewrite the query from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
