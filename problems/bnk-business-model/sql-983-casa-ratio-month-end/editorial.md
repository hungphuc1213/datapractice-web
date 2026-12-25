## Approach

1. Balances are snapshots: never add them over time.
2. Find `MAX(balance_date)` per month, then join back to keep one common day.
3. Use `FILTER` for the CASA part and divide by all deposits.

## Reference query

```sql
WITH last_day AS (SELECT MAX(balance_date) AS d FROM daily_balances GROUP BY DATE_TRUNC('month', balance_date))
SELECT DATE_TRUNC('month', b.balance_date)::date AS month,
       COALESCE(SUM(b.balance) FILTER (WHERE b.product IN ('current', 'demand_savings')), 0) AS casa_balance, SUM(b.balance) AS total_deposits,
       ROUND(COALESCE(SUM(b.balance) FILTER (WHERE b.product IN ('current', 'demand_savings')), 0) * 100.0 / SUM(b.balance), 2) AS casa_ratio_pct
FROM daily_balances b JOIN last_day l ON l.d = b.balance_date GROUP BY 1 ORDER BY 1;
```

## Common mistakes

- adds the balances of several days: a balance is a stock, not a flow
- takes the last day of each account, so closed accounts still count

## Try it yourself

Close this tab, rewrite the query from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
