## Approach

1. Start from the rows of June 2025 and look up the same account one year later.
2. `COALESCE(…, 0)` turns a lost customer into MRR 0.
3. `LEAST(after, before)` caps each account.

## Reference query

```sql
WITH c AS (
    SELECT s.segment, s.account, s.mrr AS before, COALESCE(e.mrr, 0) AS after
    FROM account_mrr s LEFT JOIN account_mrr e ON e.account = s.account AND e.month = DATE '2026-06-01'
    WHERE s.month = DATE '2025-06-01'
)
SELECT segment, COUNT(*) AS accounts, ROUND(COUNT(*) FILTER (WHERE after > 0) * 100.0 / COUNT(*), 1) AS logo_retention_pct,
       ROUND(SUM(LEAST(after, before)) * 100.0 / SUM(before), 1) AS grr_pct, ROUND(SUM(after) * 100.0 / SUM(before), 1) AS nrr_pct
FROM c GROUP BY segment ORDER BY segment;
```

## Common mistakes

- divides the whole MRR of 2026 by that of 2025, new customers included
- lets expansion hide the losses in GRR
- keeps only accounts that exist in both months

## Try it yourself

Close this tab, rewrite the query from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
