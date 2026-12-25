## Approach

1. Filter the cancelled appointments first.
2. `FILTER` counts and sums inside the same group.

## Reference query

```sql
SELECT department, COUNT(*) AS expected_visits, COUNT(*) FILTER (WHERE status = 'no_show') AS no_shows,
       ROUND(COUNT(*) FILTER (WHERE status = 'no_show') * 100.0 / COUNT(*), 1) AS no_show_pct, COALESCE(SUM(fee) FILTER (WHERE status = 'no_show'), 0) AS lost_fees
FROM appointments WHERE status <> 'cancelled' GROUP BY department ORDER BY no_show_pct DESC, department;
```

## Common mistakes

- keeps cancelled appointments in the denominator: the rate looks lower
- counts cancelled appointments as no-shows

## Try it yourself

Close this tab, rewrite the query from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
