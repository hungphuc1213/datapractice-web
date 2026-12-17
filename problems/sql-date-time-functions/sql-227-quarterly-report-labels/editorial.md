## Approach

1. In a TO_CHAR pattern, text in double quotes is copied as is: `"Q"` prints the letter Q, a bare `Q` prints the quarter number.
2. `DATE_TRUNC('quarter', ...)` gives the first day of the quarter.
3. Group by both and sort by the date, not by the label.

## Reference query

```sql
SELECT
    TO_CHAR(ordered_at, 'YYYY-"Q"Q')         AS quarter_label,
    DATE_TRUNC('quarter', ordered_at)::date  AS first_day,
    COUNT(*)                                 AS orders,
    SUM(amount)                              AS revenue
FROM orders
WHERE status = 'completed'
GROUP BY 1, 2
ORDER BY first_day;
```

## Common mistakes

- labels with the quarter number only, so Q1 of two years merges
- writes `'YYYY-QQ'`: the second Q is also a quarter pattern (`2025-44`)
- first_day truncates to the month, splitting each quarter into months

## Try it yourself

Close this tab, rewrite the query from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
