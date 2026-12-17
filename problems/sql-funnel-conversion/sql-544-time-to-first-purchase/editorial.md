## Approach

1. One row per user with the first visit and the first purchase (`MIN … FILTER`).
2. EPOCH turns the whole interval into seconds; / 3600 gives hours.
3. Median per channel with PERCENTILE_CONT.

## Reference query

```sql
WITH f AS (
    SELECT user_id,
           MIN(event_time) FILTER (WHERE event = 'visit')    AS first_visit,
           MIN(event_time) FILTER (WHERE event = 'purchase') AS first_purchase
    FROM events
    GROUP BY user_id
)
SELECT u.channel,
       COUNT(*) AS buyers,
       ROUND((PERCENTILE_CONT(0.5) WITHIN GROUP (
           ORDER BY EXTRACT(EPOCH FROM f.first_purchase - f.first_visit) / 3600))::numeric, 1) AS median_hours
FROM f
JOIN users u ON u.user_id = f.user_id
WHERE f.first_purchase IS NOT NULL
GROUP BY u.channel
ORDER BY u.channel;
```

## Common mistakes

- measures from the last visit
- averages instead of taking the median
- EXTRACT(HOUR FROM interval) drops the days of the interval

## Try it yourself

Close this tab, rewrite the query from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
