## Approach

1. Write the condition for one day first: it started, and it has not ended yet.
2. Bring both billing periods to one month with `CASE`.

## Reference query

```sql
SELECT plan, COUNT(*) AS accounts,
       ROUND(SUM(seats * price_per_seat * 1.0 / CASE WHEN billing = 'yearly' THEN 12 ELSE 1 END), 0) AS mrr,
       ROUND(SUM(seats * price_per_seat * 1.0 / CASE WHEN billing = 'yearly' THEN 12 ELSE 1 END) / COUNT(*), 0) AS arpa
FROM subscriptions
WHERE start_date <= DATE '2026-06-30' AND (end_date IS NULL OR end_date > DATE '2026-06-30')
GROUP BY plan ORDER BY plan;
```

## Common mistakes

- adds a whole year of payment to one month
- drops customers who gave notice but still pay on 30 June

## Try it yourself

Close this tab, rewrite the query from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
