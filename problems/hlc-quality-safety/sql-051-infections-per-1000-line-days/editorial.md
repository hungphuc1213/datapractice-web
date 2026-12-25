## Approach

1. Add up both tables per ward before you join them.
2. Check the small denominators before you judge a rate.

## Reference query

```sql
WITH d AS (SELECT ward, SUM(line_days) AS line_days FROM line_days GROUP BY ward),
i AS (SELECT ward, COUNT(*) AS n FROM infections WHERE status = 'confirmed' GROUP BY ward)
SELECT d.ward, d.line_days, COALESCE(i.n, 0) AS infections, ROUND(COALESCE(i.n, 0) * 1000.0 / d.line_days, 2) AS rate_per_1000,
       CASE WHEN d.line_days < 500 THEN 'Too few line days' WHEN COALESCE(i.n, 0) * 1000.0 / d.line_days > 2 THEN 'Above target' ELSE 'On target' END AS note
FROM d LEFT JOIN i ON i.ward = d.ward ORDER BY d.ward;
```

## Common mistakes

- joins before adding up, so every infection is counted three times
- adds suspected cases that were never confirmed
- loses the ward without infections

## Try it yourself

Close this tab, rewrite the query from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
