## Approach

1. Three small ORDER BY … LIMIT 1 queries joined with UNION ALL give the three points (wrap each in parentheses).
2. Add the date as a second sort key to break ties.
3. CROSS JOIN a one-row CTE with the average to compare every point with it.

## Reference query

```sql
WITH a AS (SELECT AVG(signups) AS avg_signups FROM daily_signups),
pts AS (
    (SELECT 'peak' AS marker, signup_date, signups FROM daily_signups ORDER BY signups DESC, signup_date LIMIT 1)
    UNION ALL
    (SELECT 'trough', signup_date, signups FROM daily_signups ORDER BY signups, signup_date LIMIT 1)
    UNION ALL
    (SELECT 'latest', signup_date, signups FROM daily_signups ORDER BY signup_date DESC LIMIT 1)
)
SELECT p.marker, p.signup_date, p.signups, ROUND((p.signups - a.avg_signups) * 100.0 / a.avg_signups, 2) AS vs_avg_pct
FROM pts p
CROSS JOIN a
ORDER BY p.signup_date;
```

## Common mistakes

- breaks ties with the latest day instead of the earliest
- divides by the point's own sign-ups instead of the average

## Try it yourself

Close this tab, rewrite the query from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
