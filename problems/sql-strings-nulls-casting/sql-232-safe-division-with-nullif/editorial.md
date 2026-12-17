## Approach

1. `NULLIF(x, 0)` turns 0 into NULL, and anything divided by NULL is NULL: no division-by-zero error.
2. Use `100.0` or `::numeric` so PostgreSQL does not truncate an integer division.
3. Round at the end.

## Reference query

```sql
SELECT
    campaign,
    ROUND(signups * 100.0 / NULLIF(clicks, 0), 2)  AS signup_rate,
    ROUND(spend::numeric / NULLIF(signups, 0), 0)  AS cost_per_signup
FROM campaigns
ORDER BY campaign;
```

## Common mistakes

- returns 0 instead of NULL when there is nothing to divide by
- signups * 100 / clicks is an integer division
- divides clicks by signups

## Try it yourself

Close this tab, rewrite the query from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
