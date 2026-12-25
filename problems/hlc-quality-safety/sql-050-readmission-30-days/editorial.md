## Approach

1. Define the index stays in a first step.
2. `EXISTS` answers yes or no, so two returns are not counted twice.
3. `discharged_on + 30` is the last day that counts.

## Reference query

```sql
WITH idx AS (SELECT * FROM stays WHERE discharged_on BETWEEN DATE '2026-01-01' AND DATE '2026-05-31' AND died = 'no'),
r AS (
    SELECT i.stay_id, i.department, EXISTS (
        SELECT 1 FROM stays s WHERE s.patient_id = i.patient_id AND s.planned = 'no' AND s.admitted_on > i.discharged_on AND s.admitted_on <= i.discharged_on + 30
    ) AS back
    FROM idx i
)
SELECT department, COUNT(*) AS discharges, COUNT(*) FILTER (WHERE back) AS readmitted, ROUND(COUNT(*) FILTER (WHERE back) * 100.0 / COUNT(*), 1) AS readmission_pct
FROM r GROUP BY department ORDER BY department;
```

## Common mistakes

- counts planned follow-up treatment as a failure
- only looks for a return to the same department
- includes June discharges, whose 30 days are not over

## Try it yourself

Close this tab, rewrite the query from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
