## Approach

1. After the join there is one row per order **line** (fan-out).
2. Count orders with `COUNT(DISTINCT order_id)`.
3. AOV = total revenue / distinct orders; `AVG` of lines would answer a different question.

## Reference query

```sql
SELECT
    DATE_TRUNC('month', o.order_date)::date                         AS month_start,
    o.channel,
    COUNT(DISTINCT o.order_id)                                      AS orders,
    ROUND(SUM(oi.quantity * p.unit_price * (100 - oi.discount_pct) / 100.0), 0)                             AS revenue,
    ROUND(SUM(oi.quantity * p.unit_price * (100 - oi.discount_pct) / 100.0) / COUNT(DISTINCT o.order_id), 0) AS aov
FROM orders o
JOIN order_items oi ON oi.order_id = o.order_id
JOIN products p     ON p.product_id = oi.product_id
WHERE o.status = 'completed'
GROUP BY 1, 2
ORDER BY month_start, o.channel;
```

## Common mistakes

- AVG over the joined rows averages lines, not orders
- COUNT(o.order_id) counts lines after the join
- forgets to split by channel

## Try it yourself

Close this tab, rewrite the query from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
