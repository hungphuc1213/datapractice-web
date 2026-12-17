## Approach

1. Aggregate revenue per customer first (CTE): one row per buyer, so the next join cannot fan out.
2. LEFT JOIN customers to it: `COUNT(*)` = customers, `COUNT(s.customer_id)` = buyers.
3. COALESCE the revenue of a city without buyers to 0.

## Reference query

```sql
WITH sales AS (
    SELECT o.customer_id, SUM(oi.quantity * p.unit_price * (100 - oi.discount_pct) / 100.0) AS revenue
    FROM orders o
    JOIN order_items oi ON oi.order_id = o.order_id
    JOIN products p     ON p.product_id = oi.product_id
    WHERE o.status = 'completed'
    GROUP BY o.customer_id
)
SELECT
    c.city,
    COUNT(*)                                          AS customers,
    COUNT(s.customer_id)                              AS buyers,
    ROUND(COUNT(s.customer_id) * 100.0 / COUNT(*), 1) AS buyer_rate,
    ROUND(COALESCE(SUM(s.revenue), 0), 0)             AS revenue
FROM customers c
LEFT JOIN sales s ON s.customer_id = c.customer_id
GROUP BY c.city
ORDER BY revenue DESC, c.city;
```

## Common mistakes

- an INNER JOIN drops the city without buyers
- joins order lines first, so `customers` counts lines
- leaves revenue NULL for the city without buyers

## Try it yourself

Close this tab, rewrite the query from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
