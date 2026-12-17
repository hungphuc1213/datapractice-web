## Approach

1. Aggregate each source **separately** to the month grain (orders in one CTE, sign-ups in another), then join the two summaries.
2. Joining raw tables first would fan out and multiply the counts.
3. FILTER splits the order metrics; LAG on the summary gives the MoM change.

## Reference query

```sql
WITH m AS (
    SELECT DATE_TRUNC('month', order_date)::date                          AS month_start,
           COUNT(*)                                                       AS orders,
           COUNT(*) FILTER (WHERE status = 'delivered')                   AS delivered,
           SUM(amount) FILTER (WHERE status = 'delivered')                AS revenue,
           COUNT(DISTINCT customer_id) FILTER (WHERE status = 'delivered') AS buyers
    FROM orders
    GROUP BY 1
), s AS (
    SELECT DATE_TRUNC('month', signup_date)::date AS month_start, COUNT(*) AS new_signups
    FROM customers
    GROUP BY 1
)
SELECT m.month_start, m.orders, m.delivered, m.revenue,
       ROUND(m.revenue::numeric / NULLIF(m.delivered, 0), 0)                            AS aov,
       m.buyers,
       COALESCE(s.new_signups, 0)                                                        AS new_signups,
       ROUND((m.revenue - LAG(m.revenue) OVER (ORDER BY m.month_start)) * 100.0
             / LAG(m.revenue) OVER (ORDER BY m.month_start), 1)                          AS revenue_mom_pct
FROM m
LEFT JOIN s ON s.month_start = m.month_start
ORDER BY m.month_start;
```

## Common mistakes

- joins customers per sign-up month into the orders, multiplying the order counts
- AOV divides by all orders, cancelled included
- buyers counts customers of any order

## Try it yourself

Close this tab, rewrite the query from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
