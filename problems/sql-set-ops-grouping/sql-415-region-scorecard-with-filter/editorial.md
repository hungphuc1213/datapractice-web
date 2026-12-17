## Approach

1. `agg(...) FILTER (WHERE cond)` aggregates only the rows that meet the condition, inside the same GROUP BY.
2. Keep every row in FROM (no WHERE): the return rate needs the returned sales.
3. A FILTER that matches no row returns NULL for SUM: COALESCE it to 0.

## Reference query

```sql
SELECT
    region,
    SUM(amount) FILTER (WHERE NOT returned)                                     AS net_revenue,
    COALESCE(SUM(amount) FILTER (WHERE NOT returned AND channel = 'online'), 0) AS online_revenue,
    ROUND(COALESCE(SUM(amount) FILTER (WHERE NOT returned AND channel = 'online'), 0) * 100.0
          / SUM(amount) FILTER (WHERE NOT returned), 1)                         AS online_share,
    ROUND(COUNT(*) FILTER (WHERE returned) * 100.0 / COUNT(*), 1)               AS return_rate
FROM sales
GROUP BY region
ORDER BY region;
```

## Common mistakes

- online revenue includes returned online sales
- return_rate is computed on amounts instead of counts
- filters returned sales in WHERE, so the return rate is always 0

## Try it yourself

Close this tab, rewrite the query from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
