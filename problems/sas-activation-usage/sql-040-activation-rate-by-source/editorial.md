## Approach

1. Filter the users first, then join the events.
2. `COUNT(DISTINCT event)` with a filter gives 2 when both steps were done.
3. Use a `LEFT JOIN`, so that silent users stay.

## Reference query

```sql
WITH mature AS (SELECT * FROM users WHERE signed_up_at < TIMESTAMP '2026-06-24 00:00:00'),
a AS (
    SELECT u.user_id, u.source,
           COUNT(DISTINCT e.event) FILTER (WHERE e.event IN ('create_project', 'invite_teammate') AND e.event_at < u.signed_up_at + INTERVAL '7 days') AS steps
    FROM mature u LEFT JOIN events e ON e.user_id = u.user_id GROUP BY u.user_id, u.source
)
SELECT source, COUNT(*) AS signups, COUNT(*) FILTER (WHERE steps = 2) AS activated, ROUND(COUNT(*) FILTER (WHERE steps = 2) * 100.0 / COUNT(*), 1) AS activation_pct
FROM a GROUP BY source ORDER BY source;
```

## Common mistakes

- accepts events of any age: old users look better every week
- includes users who signed up yesterday and had no time to activate
- loses the users who never did anything

## Try it yourself

Close this tab, rewrite the query from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
