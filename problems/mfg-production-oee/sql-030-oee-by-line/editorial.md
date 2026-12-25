## Approach

1. Units × ideal cycle = the minutes that were really needed.
2. Check: the product of the three factors equals the OEE (up to rounding).

## Reference query

```sql
SELECT line, ROUND(SUM(run_min) * 100.0 / SUM(planned_min), 1) AS availability_pct, ROUND(SUM(total_units * ideal_cycle_min) * 100.0 / SUM(run_min), 1) AS performance_pct,
       ROUND(SUM(good_units) * 100.0 / SUM(total_units), 1) AS quality_pct, ROUND(SUM(good_units * ideal_cycle_min) * 100.0 / SUM(planned_min), 1) AS oee_pct
FROM shifts GROUP BY line ORDER BY line;
```

## Common mistakes

- averages the OEE of the shifts: a short shift counts as much as a long one
- forgets the ideal cycle time, so performance has no meaning

## Try it yourself

Close this tab, rewrite the query from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
