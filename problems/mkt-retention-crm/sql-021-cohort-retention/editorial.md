## Approach

1. First CTE: the first month of each customer.
2. Second CTE: distinct customers per cohort and month number.
3. `FIRST_VALUE` returns the size of month 0.

## Reference query

```sql
WITH f AS (SELECT customer_id, DATE_TRUNC('month', MIN(order_date)) AS m0 FROM orders GROUP BY customer_id),
a AS (
    SELECT f.m0, (EXTRACT(YEAR FROM o.order_date) - EXTRACT(YEAR FROM f.m0)) * 12 + EXTRACT(MONTH FROM o.order_date) - EXTRACT(MONTH FROM f.m0) AS month_no,
           COUNT(DISTINCT o.customer_id) AS customers
    FROM orders o JOIN f ON f.customer_id = o.customer_id GROUP BY 1, 2
)
SELECT TO_CHAR(m0, 'YYYY-MM') AS cohort, month_no::int AS month_no, customers, ROUND(customers * 100.0 / FIRST_VALUE(customers) OVER (PARTITION BY m0 ORDER BY month_no), 1) AS retention_pct
FROM a ORDER BY cohort, month_no;
```

## Common mistakes

- counts orders: a customer with two orders looks like two returning customers
- divides by the previous month instead of the size of the cohort

## Try it yourself

Close this tab, rewrite the query from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
