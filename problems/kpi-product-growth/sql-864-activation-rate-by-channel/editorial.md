## Approach

1. LEFT JOIN installs to the qualifying events, with every condition **in the ON clause**.
2. COUNT(DISTINCT e.user_id) ignores the NULLs of non-activated users.

## Reference query

```sql
SELECT
    i.channel,
    COUNT(DISTINCT i.user_id) AS installs,
    COUNT(DISTINCT e.user_id) AS activated,
    ROUND(COUNT(DISTINCT e.user_id) * 100.0 / COUNT(DISTINCT i.user_id), 2) AS activation_rate
FROM installs i
LEFT JOIN events e
       ON e.user_id = i.user_id
      AND e.event_name = 'first_lesson_completed'
      AND e.event_date BETWEEN i.install_date AND i.install_date + 3
GROUP BY i.channel
ORDER BY activation_rate DESC, i.channel;
```

## Common mistakes

- ignores the 3-day window
- counts events instead of users (a user with 2 lessons counts twice)
- puts the event filter in WHERE: users without the event disappear from installs

## Try it yourself

Close this tab, rewrite the query from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
