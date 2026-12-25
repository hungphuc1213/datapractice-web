## Approach

1. Group by line and reason, then rank inside the line.
2. The window total gives the denominator without a second query.

## Reference query

```sql
WITH r AS (SELECT line, reason, COUNT(*) AS stops, SUM(minutes) AS minutes FROM stops WHERE reason <> 'Planned maintenance' GROUP BY line, reason),
k AS (SELECT *, ROW_NUMBER() OVER (PARTITION BY line ORDER BY minutes DESC, reason) AS rn, SUM(minutes) OVER (PARTITION BY line) AS total FROM r)
SELECT line, reason AS top_reason, stops, minutes, ROUND(minutes * 100.0 / total, 1) AS share_pct FROM k WHERE rn = 1 ORDER BY line;
```

## Common mistakes

- picks the most frequent reason: many stops of three minutes beat one long breakdown
- treats planned maintenance as the biggest problem

## Try it yourself

Close this tab, rewrite the query from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
