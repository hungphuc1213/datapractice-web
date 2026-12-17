## Approach

1. Keep delivered orders; attach each customer's first month with `MIN(...) OVER (PARTITION BY customer_id)`.
2. A row is new when its month equals the first month, returning when it is later.
3. Split counts and revenue with FILTER; COALESCE empty sums to 0.

## Reference query

```sql
WITH d AS (
    SELECT customer_id, amount,
           DATE_TRUNC('month', order_date)::date AS month_start,
           MIN(DATE_TRUNC('month', order_date)::date) OVER (PARTITION BY customer_id) AS first_month
    FROM orders
    WHERE status = 'delivered'
)
SELECT
    month_start,
    COUNT(DISTINCT customer_id) FILTER (WHERE month_start = first_month) AS new_customers,
    COUNT(DISTINCT customer_id) FILTER (WHERE month_start > first_month) AS returning_customers,
    COALESCE(SUM(amount) FILTER (WHERE month_start = first_month), 0)   AS new_revenue,
    COALESCE(SUM(amount) FILTER (WHERE month_start > first_month), 0)   AS returning_revenue
FROM d
GROUP BY month_start
ORDER BY month_start;
```

## Common mistakes

- the first month counts cancelled orders too
- only the first order itself is 'new': a second order in the first month becomes returning
- uses the sign-up month instead of the first order month

## Try it yourself

Close this tab, rewrite the query from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
