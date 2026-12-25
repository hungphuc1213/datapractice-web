## Approach

1. Count per customer first, average afterwards.
2. Start from `customers` with a `LEFT JOIN`.
3. `COALESCE(n, 0)` keeps customers without a product in the average.

## Reference query

```sql
WITH p AS (SELECT customer_id, COUNT(DISTINCT product) AS n FROM accounts WHERE status = 'active' GROUP BY customer_id)
SELECT c.segment, COUNT(*) AS customers, ROUND(AVG(COALESCE(p.n, 0)), 2) AS products_per_customer,
       ROUND(COUNT(*) FILTER (WHERE COALESCE(p.n, 0) >= 2) * 100.0 / COUNT(*), 2) AS multi_product_pct
FROM customers c LEFT JOIN p ON p.customer_id = c.customer_id GROUP BY c.segment ORDER BY c.segment;
```

## Common mistakes

- counts accounts instead of different products
- loses the customers without any active product
- includes closed accounts

## Try it yourself

Close this tab, rewrite the query from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
