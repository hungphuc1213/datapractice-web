## Approach

1. A TIMESTAMP compared with a DATE uses midnight of that date: `'2026-03-14'` means 2026-03-14 00:00:00.
2. Use a half-open window: `>=` the start, `<` the day after the end. This works whatever the time part is.
3. `DATE '2026-03-15' - INTERVAL '7 days'` = 2026-03-08 00:00:00.

## Reference query

```sql
SELECT store, COUNT(*) AS orders, SUM(amount) AS revenue
FROM orders
WHERE status = 'completed'
  AND ordered_at >= DATE '2026-03-15' - INTERVAL '7 days'
  AND ordered_at <  DATE '2026-03-15'
GROUP BY store
ORDER BY revenue DESC, store;
```

## Common mistakes

- `BETWEEN '2026-03-08' AND '2026-03-14'` stops at 2026-03-14 00:00:00 and drops that day's orders
- `<= '2026-03-15'` also keeps the order at exactly midnight of the report day
- starts the window on 2026-03-07

## Try it yourself

Close this tab, rewrite the query from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
