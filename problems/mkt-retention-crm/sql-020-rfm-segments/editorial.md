## Approach

1. Filter first, then one row per customer.
2. In PostgreSQL, date − date is a number of days.
3. The order of the `CASE` branches matters.

## Reference query

```sql
WITH r AS (
    SELECT customer_id, DATE '2026-06-30' - MAX(order_date) AS recency_days, COUNT(*) AS frequency, SUM(amount) AS monetary
    FROM orders WHERE status = 'completed' AND order_date <= DATE '2026-06-30' GROUP BY customer_id
)
SELECT customer_id, recency_days, frequency, monetary,
       CASE WHEN recency_days <= 90 AND frequency >= 5 THEN 'Champion' WHEN recency_days <= 90 THEN 'Active' WHEN frequency >= 5 THEN 'At risk' ELSE 'Lost' END AS segment
FROM r ORDER BY customer_id;
```

## Common mistakes

- counts cancelled orders: a lost customer looks active
- includes orders after the reference date and gets negative recency
- uses < 90 and moves customers at exactly 90 days

## Try it yourself

Close this tab, rewrite the query from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
