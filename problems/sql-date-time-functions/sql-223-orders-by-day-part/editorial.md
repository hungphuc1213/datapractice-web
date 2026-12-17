## Approach

1. `EXTRACT(HOUR FROM ordered_at)` returns the hour 0-23, so 13:59:59 is simply hour 13.
2. Map hour ranges to labels with `CASE ... BETWEEN`; the ELSE branch catches the remaining hours.
3. Group by the CASE expression (position 1).

## Reference query

```sql
SELECT
    CASE
        WHEN EXTRACT(HOUR FROM ordered_at) BETWEEN 6 AND 10  THEN 'Morning'
        WHEN EXTRACT(HOUR FROM ordered_at) BETWEEN 11 AND 13 THEN 'Lunch'
        WHEN EXTRACT(HOUR FROM ordered_at) BETWEEN 14 AND 17 THEN 'Afternoon'
        WHEN EXTRACT(HOUR FROM ordered_at) BETWEEN 18 AND 21 THEN 'Evening'
        ELSE 'Late'
    END          AS day_part,
    COUNT(*)     AS orders,
    SUM(amount)  AS revenue
FROM orders
WHERE status = 'completed'
GROUP BY 1;
```

## Common mistakes

- compares times with `< '13:59'`: 13:59:59 falls into Afternoon
- Lunch is 11-14, so 14:00:00 is counted as Lunch
- extracts MINUTE instead of HOUR

## Try it yourself

Close this tab, rewrite the query from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
