## Approach

1. UNION ALL the device rows with a weekly total row.
2. Compute every rate from its own sessions and orders.
3. A window SUM … FILTER (WHERE device <> 'ALL') OVER (PARTITION BY week) gives the week's sessions for the share.

## Reference query

```sql
WITH combined AS (
    SELECT week, device, sessions, orders FROM weekly_traffic
    UNION ALL
    SELECT week, 'ALL', SUM(sessions), SUM(orders) FROM weekly_traffic GROUP BY week
)
SELECT week, device, sessions, orders,
       ROUND(orders * 100.0 / sessions, 2) AS conversion_rate,
       ROUND(sessions * 100.0 / SUM(sessions) FILTER (WHERE device <> 'ALL') OVER (PARTITION BY week), 2) AS session_share
FROM combined
ORDER BY week, device;
```

## Common mistakes

- 'ALL' rate = average of the device rates (hides the mix effect)

## Try it yourself

Close this tab, rewrite the query from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
