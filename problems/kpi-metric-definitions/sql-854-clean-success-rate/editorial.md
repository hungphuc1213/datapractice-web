## Approach

1. Filter tests out first.
2. Collapse attempts to one row per request with BOOL_OR(status = 'success').
3. Then compute the rate per merchant.

## Reference query

```sql
WITH req AS (
    SELECT merchant, request_id, BOOL_OR(status = 'success') AS ok
    FROM payment_attempts
    WHERE NOT is_test
    GROUP BY merchant, request_id
)
SELECT merchant, COUNT(*) AS requests, COUNT(*) FILTER (WHERE ok) AS successful,
       ROUND(COUNT(*) FILTER (WHERE ok) * 100.0 / COUNT(*), 2) AS success_rate
FROM req
GROUP BY merchant
ORDER BY merchant;
```

## Common mistakes

- counts attempts: every retry adds a failure
- keeps test transactions

## Try it yourself

Close this tab, rewrite the query from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
