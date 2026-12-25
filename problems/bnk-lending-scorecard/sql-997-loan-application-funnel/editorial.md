## Approach

1. Each step of a funnel is divided by the step before it.
2. `COUNT(disbursed_date)` ignores NULL.
3. Subtracting two dates in PostgreSQL gives days.

## Reference query

```sql
SELECT channel, COUNT(*) AS applications, ROUND(COUNT(*) FILTER (WHERE decision = 'approved') * 100.0 / NULLIF(COUNT(*) FILTER (WHERE decision <> 'pending'), 0), 2) AS approval_rate_pct,
       ROUND(COUNT(disbursed_date) * 100.0 / NULLIF(COUNT(*) FILTER (WHERE decision = 'approved'), 0), 2) AS take_up_rate_pct,
       ROUND(AVG(disbursed_date - applied_date), 1) AS avg_days_to_cash
FROM applications GROUP BY channel ORDER BY channel;
```

## Common mistakes

- divides by all applications, pending ones included
- divides disbursed loans by all applications

## Try it yourself

Close this tab, rewrite the query from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
