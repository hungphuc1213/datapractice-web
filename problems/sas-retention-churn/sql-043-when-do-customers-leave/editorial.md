## Approach

1. `generate_series(1, 6)` gives the month numbers.
2. `CROSS JOIN` and count with `FILTER`.
3. SQL has no running product: use `EXP(SUM(LN(x)) OVER (ORDER BY …))`.

## Reference query

```sql
WITH m AS (SELECT generate_series(1, 6) AS month_no),
r AS (
    SELECT m.month_no, COUNT(*) FILTER (WHERE a.months_paid >= m.month_no) AS at_risk,
           COUNT(*) FILTER (WHERE a.months_paid = m.month_no AND a.status = 'churned') AS churned
    FROM m CROSS JOIN accounts a GROUP BY m.month_no
)
SELECT month_no, at_risk, churned, ROUND(churned * 100.0 / at_risk, 1) AS churn_pct,
       ROUND(EXP(SUM(LN(1 - churned * 1.0 / at_risk)) OVER (ORDER BY month_no)) * 100, 1) AS survival_pct
FROM r ORDER BY month_no;
```

## Common mistakes

- divides by all accounts, even those too young to reach the month
- treats active accounts as lost when their history ends

## Try it yourself

Close this tab, rewrite the query from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
