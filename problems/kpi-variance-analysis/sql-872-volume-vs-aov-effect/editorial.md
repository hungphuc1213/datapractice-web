## Approach

1. Monthly orders, revenue and AOV in one CTE.
2. LAG brings the previous month onto the same row.
3. Revenue = orders × AOV, so ΔRevenue = ΔOrders × AOV_prev + ΔAOV × Orders_now exactly.

## Reference query

```sql
WITH m AS (
    SELECT DATE_TRUNC('month', order_date)::date AS month, COUNT(*) AS orders, SUM(amount) AS revenue,
           SUM(amount)::numeric / COUNT(*) AS aov
    FROM orders
    WHERE status = 'completed'
    GROUP BY 1
),
w AS (
    SELECT *, LAG(orders) OVER (ORDER BY month) AS p_orders, LAG(revenue) OVER (ORDER BY month) AS p_revenue,
           LAG(aov) OVER (ORDER BY month) AS p_aov
    FROM m
)
SELECT month, orders, revenue, revenue - p_revenue AS revenue_change,
       ROUND((orders - p_orders) * p_aov, 0) AS volume_effect,
       ROUND((aov - p_aov) * orders, 0) AS aov_effect
FROM w
WHERE p_orders IS NOT NULL
ORDER BY month;
```

## Common mistakes

- AOV effect multiplied by the previous orders (the effects no longer add up)
- includes cancelled orders

## Try it yourself

Close this tab, rewrite the query from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
