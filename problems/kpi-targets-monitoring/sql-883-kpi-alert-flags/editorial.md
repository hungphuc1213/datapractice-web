## Approach

1. A frame `ROWS BETWEEN 7 PRECEDING AND 1 PRECEDING` covers exactly the 7 previous rows.
2. Count the rows of the same frame to keep only days with a full baseline.
3. Compare the absolute deviation with the threshold in a CASE.

## Reference query

```sql
WITH w AS (
    SELECT metric, day, value,
           AVG(value) OVER (PARTITION BY metric ORDER BY day ROWS BETWEEN 7 PRECEDING AND 1 PRECEDING) AS baseline,
           COUNT(*) OVER (PARTITION BY metric ORDER BY day ROWS BETWEEN 7 PRECEDING AND 1 PRECEDING) AS n
    FROM daily_kpi
)
SELECT metric, day, value, ROUND(baseline, 2) AS baseline,
       ROUND((value - baseline) * 100 / baseline, 2) AS deviation_pct,
       CASE WHEN ABS((value - baseline) * 100 / baseline) > 20 THEN 'ALERT' ELSE 'OK' END AS status
FROM w
WHERE n = 7
ORDER BY metric, day;
```

## Common mistakes

- the window includes the current day (a spike dampens its own baseline)
- only flags drops (deviation < -20)

## Try it yourself

Close this tab, rewrite the query from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
