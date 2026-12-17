## Approach

1. Attach each delivered order to its customer's first date with a window MIN.
2. Per customer, `BOOL_OR(day difference BETWEEN 1 AND 30)` is true if at least one order repeats in the window.
3. Join the city and count with FILTER.

## Reference query

```sql
WITH d AS (
    SELECT customer_id, order_date,
           MIN(order_date) OVER (PARTITION BY customer_id) AS first_date
    FROM orders
    WHERE status = 'delivered'
), per_customer AS (
    SELECT customer_id,
           BOOL_OR(order_date - first_date BETWEEN 1 AND 30) AS repeated
    FROM d
    GROUP BY customer_id
)
SELECT c.city,
       COUNT(*)                                              AS first_buyers,
       COUNT(*) FILTER (WHERE p.repeated)                    AS repeaters,
       ROUND(COUNT(*) FILTER (WHERE p.repeated) * 100.0 / COUNT(*), 1) AS repeat_rate
FROM per_customer p
JOIN customers c ON c.customer_id = p.customer_id
GROUP BY c.city
ORDER BY c.city;
```

## Common mistakes

- a second order on the first day counts as a repeat
- counts any later order, not only within 30 days
- a cancelled order counts as the repeat

## Try it yourself

Close this tab, rewrite the query from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
