## Approach

1. Revenue per customer first (LEFT JOIN so non-buyers get 0, FILTER keeps only paid orders).
2. Then per channel: number of customers, LTV and CAC, joining the spend table.
3. Compare the unrounded LTV / CAC with 3 in a CASE.

## Reference query

```sql
WITH rev AS (
    SELECT c.channel, c.customer_id, COALESCE(SUM(o.amount) FILTER (WHERE o.status = 'paid'), 0) AS revenue
    FROM customers c
    LEFT JOIN orders o ON o.customer_id = c.customer_id
    GROUP BY c.channel, c.customer_id
),
per_channel AS (
    SELECT r.channel, COUNT(*) AS customers, SUM(r.revenue)::numeric / COUNT(*) AS ltv, s.spend::numeric / COUNT(*) AS cac
    FROM rev r
    JOIN acquisition_spend s ON s.channel = r.channel
    GROUP BY r.channel, s.spend
)
SELECT channel, customers, ROUND(cac, 0) AS cac, ROUND(ltv, 0) AS ltv, ROUND(ltv / cac, 2) AS ltv_cac,
       CASE WHEN ltv / cac >= 3 THEN 'invest' ELSE 'review' END AS decision
FROM per_channel
ORDER BY ltv_cac DESC, channel;
```

## Common mistakes

- LTV averaged over buyers only (customers without paid orders dropped)
- counts refunded orders as revenue

## Try it yourself

Close this tab, rewrite the query from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
