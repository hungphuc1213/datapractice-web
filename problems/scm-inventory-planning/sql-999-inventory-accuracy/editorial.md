## Approach

1. Put `ABS` inside the `SUM`.
2. Net tells you the effect on the accounts, gross tells you how reliable the process is.

## Reference query

```sql
SELECT zone, COUNT(*) AS locations, ROUND(COUNT(*) FILTER (WHERE counted_units = system_units) * 100.0 / COUNT(*), 2) AS accuracy_pct,
       SUM((counted_units - system_units) * unit_cost) AS net_variance, SUM(ABS(counted_units - system_units) * unit_cost) AS gross_variance
FROM stock_count GROUP BY zone ORDER BY gross_variance DESC, zone;
```

## Common mistakes

- takes the absolute value after the sum, so errors cancel out first
- adds only the missing units

## Try it yourself

Close this tab, rewrite the query from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
