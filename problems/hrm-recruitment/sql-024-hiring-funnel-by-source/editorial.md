## Approach

1. Start from `source_costs` and `LEFT JOIN` the applications.
2. After the join the cost repeats: take `MAX`, not `SUM`.
3. `COUNT(column)` ignores NULL.

## Reference query

```sql
SELECT c.source, COUNT(a.application_id) AS applicants, COUNT(*) FILTER (WHERE a.interviewed = 'yes') AS interviewed,
       COUNT(*) FILTER (WHERE a.offer IN ('accepted', 'declined')) AS offers, COUNT(*) FILTER (WHERE a.offer = 'accepted') AS hires,
       ROUND(COUNT(*) FILTER (WHERE a.offer = 'accepted') * 100.0 / NULLIF(COUNT(*) FILTER (WHERE a.offer IN ('accepted', 'declined')), 0), 1) AS offer_acceptance_pct,
       ROUND(MAX(c.cost) * 1.0 / NULLIF(COUNT(*) FILTER (WHERE a.offer = 'accepted'), 0), 0) AS cost_per_hire
FROM source_costs c LEFT JOIN applications a ON a.source = c.source GROUP BY c.source ORDER BY c.source;
```

## Common mistakes

- adds the cost once per application
- an inner join hides the source that cost money and brought nobody
- COUNT(*) shows one applicant for a source without applications

## Try it yourself

Close this tab, rewrite the query from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
