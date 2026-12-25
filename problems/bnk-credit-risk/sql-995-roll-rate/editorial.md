## Approach

1. `LEAD(dpd)` brings next month onto the same row.
2. Compare buckets, not days: 10 → 25 days is the same bucket.
3. Rows without a next month have no result yet, so exclude them.

## Reference query

```sql
WITH b AS (SELECT *, CASE WHEN dpd = 0 THEN '0 current' WHEN dpd <= 30 THEN '1 1-30' WHEN dpd <= 60 THEN '2 31-60' WHEN dpd <= 90 THEN '3 61-90' ELSE '4 90+' END AS bucket,
                  LEAD(dpd) OVER (PARTITION BY loan_id ORDER BY month_end) AS next_dpd FROM loan_status)
SELECT bucket, SUM(outstanding) AS balance, COALESCE(SUM(outstanding) FILTER (WHERE CEIL(next_dpd / 30.0) > CEIL(dpd / 30.0)), 0) AS rolled_balance,
       ROUND(COALESCE(SUM(outstanding) FILTER (WHERE CEIL(next_dpd / 30.0) > CEIL(dpd / 30.0)), 0) * 100.0 / SUM(outstanding), 2) AS roll_rate_pct
FROM b WHERE bucket <> '4 90+' AND next_dpd IS NOT NULL GROUP BY bucket ORDER BY bucket;
```

## Common mistakes

- keeps the last month, whose future is unknown
- measures the number of loans, not the money
- counts every loan that is still late, even if its bucket did not change

## Try it yourself

Close this tab, rewrite the query from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
