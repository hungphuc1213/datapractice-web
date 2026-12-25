## Approach

1. Filter the status first.
2. One `CASE` gives the revenue of a line.
3. `FILTER (WHERE model = '3P')` on both parts of the take rate.

## Reference query

```sql
SELECT category, SUM(amount) AS gmv, ROUND(SUM(CASE WHEN model = '1P' THEN amount ELSE amount * commission_pct / 100.0 END), 0) AS platform_revenue,
       ROUND(SUM(CASE WHEN model = '1P' THEN amount ELSE amount * commission_pct / 100.0 END) FILTER (WHERE model = '3P') * 100.0 / NULLIF(SUM(amount) FILTER (WHERE model = '3P'), 0), 2) AS take_rate_pct
FROM orders WHERE status = 'delivered' GROUP BY category ORDER BY category;
```

## Common mistakes

- divides the commission by the whole GMV, 1P included
- books the full 3P price as revenue

## Try it yourself

Close this tab, rewrite the query from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
