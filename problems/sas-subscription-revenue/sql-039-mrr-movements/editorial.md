## Approach

1. Build all combinations of month and account, then join the MRR of the month before and of this month.
2. Every combination falls into exactly one group, so the five movements must add up to the net change.
3. The first month with a payment separates new from returning customers.

## Reference query

```sql
WITH months AS (SELECT generate_series(DATE '2026-02-01', DATE '2026-06-01', INTERVAL '1 month')::date AS month),
firsts AS (SELECT account, MIN(month) AS first_month FROM account_mrr GROUP BY account),
pairs AS (
    SELECT m.month, f.first_month, COALESCE(p.mrr, 0) AS before, COALESCE(c.mrr, 0) AS after
    FROM months m CROSS JOIN firsts f
    LEFT JOIN account_mrr p ON p.account = f.account AND p.month = (m.month - INTERVAL '1 month')::date
    LEFT JOIN account_mrr c ON c.account = f.account AND c.month = m.month
)
SELECT month, COALESCE(SUM(after) FILTER (WHERE before = 0 AND first_month = month), 0) AS new_mrr,
       COALESCE(SUM(after) FILTER (WHERE before = 0 AND first_month < month), 0) AS reactivation_mrr,
       COALESCE(SUM(after - before) FILTER (WHERE before > 0 AND after > before), 0) AS expansion_mrr,
       COALESCE(SUM(before - after) FILTER (WHERE after > 0 AND after < before), 0) AS contraction_mrr,
       COALESCE(SUM(before) FILTER (WHERE before > 0 AND after = 0), 0) AS churned_mrr,
       SUM(after - before) AS net_new_mrr
FROM pairs GROUP BY month ORDER BY month;
```

## Common mistakes

- counts returning customers as new
- starts from the accounts that pay this month, so churn is always 0

## Try it yourself

Close this tab, rewrite the query from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
