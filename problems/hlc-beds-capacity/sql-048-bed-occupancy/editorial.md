## Approach

1. First find the stays that overlap June.
2. Then cut both ends: `GREATEST` for the start, `LEAST` for the end.
3. The day after the last night is 1 July, so the difference of the two dates is the number of nights.

## Reference query

```sql
WITH d AS (
    SELECT ward, LEAST(COALESCE(discharged_on, DATE '2026-07-01'), DATE '2026-07-01') - GREATEST(admitted_on, DATE '2026-06-01') AS days
    FROM stays WHERE admitted_on < DATE '2026-07-01' AND (discharged_on IS NULL OR discharged_on > DATE '2026-06-01')
)
SELECT w.ward, w.beds, SUM(d.days) AS patient_days, ROUND(SUM(d.days) / 30.0, 1) AS avg_census, ROUND(SUM(d.days) * 100.0 / (w.beds * 30), 1) AS occupancy_pct
FROM wards w JOIN d ON d.ward = w.ward GROUP BY w.ward, w.beds ORDER BY occupancy_pct DESC, w.ward;
```

## Common mistakes

- looks only at patients admitted in June
- adds nights of May to June
- ignores patients who are still in the ward

## Try it yourself

Close this tab, rewrite the query from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
