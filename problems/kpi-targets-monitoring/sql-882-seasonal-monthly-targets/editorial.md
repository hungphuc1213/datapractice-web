## Approach

1. `SUM(revenue) OVER ()` puts the 2025 total on every row.
2. CROSS JOIN the one-row target table.
3. Round only at the end.

## Reference query

```sql
SELECT
    (s.month + INTERVAL '1 year')::date AS month_2026,
    ROUND(s.revenue * 100.0 / SUM(s.revenue) OVER (), 2) AS share_pct,
    ROUND(a.target * s.revenue::numeric / SUM(s.revenue) OVER (), 0) AS target
FROM sales_2025 s
CROSS JOIN annual_target a
ORDER BY month_2026;
```

## Common mistakes

- splits the target equally (÷ 12)
- multiplies by the rounded share (target no longer sums to the annual figure)

## Try it yourself

Close this tab, rewrite the query from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
