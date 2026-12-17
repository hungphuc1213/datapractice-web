## Approach

1. Clean the text: `TRIM` the spaces, `REPLACE(…, ',', '')` the separators.
2. `NULLIF(…, '')` turns an empty text into NULL before the cast (casting `''` to numeric is an error).
3. `COUNT(col)` and `AVG(col)` skip NULL, so unknown budgets do not count as 0.

## Reference query

```sql
WITH b AS (
    SELECT
        COALESCE(source, 'Unknown')                             AS source,
        NULLIF(REPLACE(TRIM(budget), ',', ''), '')::numeric      AS budget_vnd
    FROM leads
)
SELECT source, COUNT(*) AS leads, COUNT(budget_vnd) AS with_budget, ROUND(AVG(budget_vnd), 0) AS avg_budget
FROM b
GROUP BY source
ORDER BY source;
```

## Common mistakes

- treats an empty budget as 0, which pulls the average down
- with_budget counts every lead
- keeps NULL as the source instead of 'Unknown'

## Try it yourself

Close this tab, rewrite the query from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
