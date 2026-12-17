## Approach

1. `delivered_at - ordered_at` is an INTERVAL.
2. `EXTRACT(EPOCH FROM interval)` turns the whole interval into seconds; divide by 60.
3. Average and maximum per store, rounding at the end.

## Reference query

```sql
SELECT
    store,
    COUNT(*) AS deliveries,
    ROUND(AVG(EXTRACT(EPOCH FROM delivered_at - ordered_at) / 60), 1) AS avg_minutes,
    ROUND(MAX(EXTRACT(EPOCH FROM delivered_at - ordered_at) / 60), 1) AS max_minutes
FROM orders
WHERE channel = 'delivery' AND delivered_at IS NOT NULL
GROUP BY store
ORDER BY store;
```

## Common mistakes

- EXTRACT(MINUTE FROM interval) only reads the minutes field: 1 h 05 min gives 5
- forgets to divide the epoch seconds by 60
- truncates each delivery to whole minutes before averaging

## Try it yourself

Close this tab, rewrite the query from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
