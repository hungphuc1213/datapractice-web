## Approach

1. One row per week and model on both sides.
2. `LEAST(made, planned)`: extra units earn nothing.
3. `LEFT JOIN` from the plan.

## Reference query

```sql
WITH a AS (SELECT week_no, model, SUM(quantity) AS qty FROM produced GROUP BY week_no, model)
SELECT p.week_no, SUM(p.quantity) AS planned, SUM(COALESCE(a.qty, 0)) AS produced_of_plan, ROUND(SUM(LEAST(COALESCE(a.qty, 0), p.quantity)) * 100.0 / SUM(p.quantity), 1) AS attainment_pct,
       COUNT(*) FILTER (WHERE COALESCE(a.qty, 0) < p.quantity) AS models_short
FROM plan p LEFT JOIN a ON a.week_no = p.week_no AND a.model = p.model GROUP BY p.week_no ORDER BY p.week_no;
```

## Common mistakes

- divides total by total: 40 extra city bikes hide 40 missing mountain bikes
- joins the batches without adding them up, so the plan is repeated
- an inner join forgets planned models that were not made at all

## Try it yourself

Close this tab, rewrite the query from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
