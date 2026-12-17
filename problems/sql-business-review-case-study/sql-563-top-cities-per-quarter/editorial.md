## Approach

1. Aggregate revenue per quarter and city first.
2. `DENSE_RANK() OVER (PARTITION BY quarter ORDER BY revenue DESC)` restarts the ranking every quarter.
3. Filter the rank in an outer query: window functions cannot be used in WHERE of the same SELECT.

## Reference query

```sql
WITH q AS (
    SELECT DATE_TRUNC('quarter', o.order_date)::date AS quarter_start, c.city, SUM(o.amount) AS revenue
    FROM orders o
    JOIN customers c ON c.customer_id = o.customer_id
    WHERE o.status = 'delivered'
    GROUP BY 1, 2
), r AS (
    SELECT *, DENSE_RANK() OVER (PARTITION BY quarter_start ORDER BY revenue DESC) AS city_rank
    FROM q
)
SELECT quarter_start, city, revenue, city_rank
FROM r
WHERE city_rank <= 2
ORDER BY quarter_start, city_rank, city;
```

## Common mistakes

- ranks across all quarters instead of within each quarter
- ranks the smallest revenue first
- a single LIMIT 2 keeps two rows overall, not per quarter

## Try it yourself

Close this tab, rewrite the query from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
