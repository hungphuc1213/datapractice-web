## Approach

1. Aggregate first, then use window functions on the small table.
2. `SUM(x) OVER ()` is the total, `SUM(x) OVER (ORDER BY …)` the running sum.
3. Use the same order in the window and in the final `ORDER BY`.

## Reference query

```sql
WITH r AS (SELECT COALESCE(reason, 'Unknown') AS reason, COUNT(*) AS returns, SUM(refund_amount) AS refunded FROM returns  GROUP BY 1)
SELECT reason, returns, refunded, ROUND(refunded * 100.0 / SUM(refunded) OVER (), 2) AS share_pct,
       ROUND(SUM(refunded) OVER (ORDER BY refunded DESC, reason ROWS UNBOUNDED PRECEDING) * 100.0 / SUM(refunded) OVER (), 2) AS cumulative_pct
FROM r ORDER BY refunded DESC, reason;
```

## Common mistakes

- removes the returns without a reason, so every share is too high
- accumulates in alphabetical order

## Try it yourself

Close this tab, rewrite the query from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
