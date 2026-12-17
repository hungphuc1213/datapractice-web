## Approach

1. `EXTRACT(ISODOW FROM ordered_at)` gives 1 (Monday) … 7 (Sunday).
2. `TO_CHAR(ordered_at, 'FMDay')` gives the day name; the `FM` prefix removes the padding spaces.
3. Group by both columns (the name depends only on the weekday) and sort by the number.

## Reference query

```sql
SELECT
    EXTRACT(ISODOW FROM ordered_at)::int AS iso_weekday,
    TO_CHAR(ordered_at, 'FMDay')         AS weekday_name,
    COUNT(*)                             AS orders,
    ROUND(AVG(amount), 0)                AS avg_amount
FROM orders
WHERE status = 'completed'
GROUP BY 1, 2
ORDER BY iso_weekday;
```

## Common mistakes

- EXTRACT(DOW) numbers Sunday 0 instead of 7
- sorts by the day name alphabetically (Friday, Monday, …)
- keeps cancelled orders

## Try it yourself

Close this tab, rewrite the query from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
