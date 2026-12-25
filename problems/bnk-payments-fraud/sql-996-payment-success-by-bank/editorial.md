## Approach

1. `COUNT(*) FILTER (WHERE …)` gives each numerator.
2. Attempts and orders are two levels: use `COUNT(DISTINCT order_id)` for the second.

## Reference query

```sql
SELECT bank, COUNT(*) AS attempts, ROUND(COUNT(*) FILTER (WHERE status = 'success') * 100.0 / COUNT(*), 2) AS success_rate_pct,
       ROUND(COUNT(*) FILTER (WHERE failure_reason IN ('timeout', 'system_error')) * 100.0 / COUNT(*), 2) AS technical_fail_pct,
       ROUND(COUNT(DISTINCT order_id) FILTER (WHERE status = 'success') * 100.0 / COUNT(DISTINCT order_id), 2) AS order_success_pct
FROM payments GROUP BY bank ORDER BY success_rate_pct, bank;
```

## Common mistakes

- divides technical failures by failures, not by attempts
- counts customer failures as technical
- divides orders by attempts

## Try it yourself

Close this tab, rewrite the query from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
