## Approach

1. Use `FILTER` with the same condition above and below the line.
2. By number and by value can tell different stories.

## Reference query

```sql
SELECT insurer, COUNT(*) FILTER (WHERE status <> 'pending') AS decided, COUNT(*) FILTER (WHERE status = 'denied') AS denied,
       ROUND(COUNT(*) FILTER (WHERE status = 'denied') * 100.0 / COUNT(*) FILTER (WHERE status <> 'pending'), 1) AS denial_pct,
       ROUND(COALESCE(SUM(amount) FILTER (WHERE status = 'denied'), 0) * 100.0 / SUM(amount) FILTER (WHERE status <> 'pending'), 1) AS denied_value_pct,
       COALESCE(SUM(amount) FILTER (WHERE status = 'pending'), 0) AS pending_amount
FROM claims GROUP BY insurer ORDER BY insurer;
```

## Common mistakes

- divides by all claims: the rate drops whenever many new claims are sent
- treats every unpaid claim as denied

## Try it yourself

Close this tab, rewrite the query from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
