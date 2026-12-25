## Approach

1. Put the condition on `kind` into the `ON` part.
2. Minutes / 60 = hours.
3. `NULLIF` protects the machine without a failure.

## Reference query

```sql
SELECT m.machine, COUNT(j.job_id) AS failures, ROUND(m.run_hours * 1.0 / NULLIF(COUNT(j.job_id), 0), 1) AS mtbf_hours, ROUND(AVG(j.minutes) / 60.0, 2) AS mttr_hours,
       ROUND(m.run_hours * 100.0 / (m.run_hours + COALESCE(SUM(j.minutes), 0) / 60.0), 1) AS availability_pct
FROM machines m LEFT JOIN maintenance j ON j.machine = m.machine AND j.kind = 'failure' GROUP BY m.machine, m.run_hours ORDER BY m.machine;
```

## Common mistakes

- counts planned maintenance: the best-kept machine looks unreliable
- filters in WHERE, so the machine without a failure disappears

## Try it yourself

Close this tab, rewrite the query from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
