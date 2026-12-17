## Approach

1. Start from `order_items` (one row per line), join `orders` for the status and `products` for price and category.
2. Compute the line revenue with `100.0` to keep decimals, then SUM per category.

## Reference query

```sql
SELECT
    p.category,
    SUM(oi.quantity)                    AS units,
    ROUND(SUM(oi.quantity * p.unit_price * (100 - oi.discount_pct) / 100.0), 0) AS revenue
FROM order_items oi
JOIN orders o   ON o.order_id = oi.order_id
JOIN products p ON p.product_id = oi.product_id
WHERE o.status = 'completed'
GROUP BY p.category
ORDER BY revenue DESC, p.category;
```

## Common mistakes

- ignores the line discount
- keeps lines of cancelled orders
- (100 - discount_pct) / 100 is an integer division (gives 0)

## Try it yourself

Close this tab, rewrite the query from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
