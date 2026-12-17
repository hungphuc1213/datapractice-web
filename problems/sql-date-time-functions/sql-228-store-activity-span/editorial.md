## Approach

1. Cast `ordered_at::date` so that times on the same day collapse to one value.
2. `last - first + 1` counts both ends; `COUNT(DISTINCT day)` counts active days.
3. Cast one side to numeric before dividing to keep decimals.

## Reference query

```sql
SELECT
    store,
    MIN(ordered_at::date)                                       AS first_day,
    MAX(ordered_at::date)                                       AS last_day,
    MAX(ordered_at::date) - MIN(ordered_at::date) + 1           AS span_days,
    COUNT(DISTINCT ordered_at::date)                            AS active_days,
    ROUND(COUNT(*)::numeric / COUNT(DISTINCT ordered_at::date), 2) AS orders_per_active_day
FROM orders
WHERE status = 'completed'
GROUP BY store
ORDER BY store;
```

## Common mistakes

- span_days forgets to count the first day (+1)
- counts distinct timestamps instead of distinct days
- integer division truncates orders_per_active_day

## Try it yourself

Close this tab, rewrite the query from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
