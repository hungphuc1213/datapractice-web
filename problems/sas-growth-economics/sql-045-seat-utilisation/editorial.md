## Approach

1. Aggregate the logins per account first.
2. `LEFT JOIN` from the accounts keeps the silent one.
3. Compare the numbers without rounding.

## Reference query

```sql
WITH u AS (SELECT account, COUNT(DISTINCT user_id) AS used FROM logins WHERE login_date > DATE '2026-06-30' - 30 GROUP BY account)
SELECT a.account, a.seats, COALESCE(u.used, 0) AS seats_used, ROUND(COALESCE(u.used, 0) * 100.0 / a.seats, 1) AS utilisation_pct,
       CASE WHEN COALESCE(u.used, 0) >= 0.9 * a.seats THEN 'Offer more seats' WHEN COALESCE(u.used, 0) < 0.5 * a.seats THEN 'Downgrade risk' ELSE 'Healthy' END AS action,
       (a.seats - COALESCE(u.used, 0)) * a.price_per_seat AS unused_mrr
FROM accounts a LEFT JOIN u ON u.account = a.account ORDER BY unused_mrr DESC, a.account;
```

## Common mistakes

- counts logins, so ten visits of one user fill ten seats
- counts people who left the team months ago
- an inner join hides the account that nobody uses at all

## Try it yourself

Close this tab, rewrite the query from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
