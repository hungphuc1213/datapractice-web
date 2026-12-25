## Approach

1. In PostgreSQL a date plus 14 is the date two weeks later.
2. `COUNT(converted_on)` skips the NULLs.

## Reference query

```sql
SELECT source, COUNT(*) AS finished_trials, COUNT(converted_on) AS converted, ROUND(COUNT(converted_on) * 100.0 / COUNT(*), 1) AS conversion_pct,
       ROUND(AVG(converted_on - started_on), 1) AS avg_days_to_convert
FROM trials WHERE started_on + 14 <= DATE '2026-06-30' GROUP BY source ORDER BY conversion_pct DESC, source;
```

## Common mistakes

- includes trials that still have days left
- divides by all trials of the shop instead of the source

## Try it yourself

Close this tab, rewrite the query from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
