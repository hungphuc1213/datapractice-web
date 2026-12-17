## Approach

1. `NTILE(n)` deals the ordered rows into n groups of (almost) equal size.
2. The direction of ORDER BY decides who lands in group 1; add a tie-breaker so the split is repeatable.

## Reference query

```sql
WITH q AS (
    SELECT customer_id, spend_90d,
           NTILE(4) OVER (ORDER BY spend_90d DESC, customer_id) AS quartile
    FROM customers
)
SELECT customer_id, spend_90d, quartile,
       CASE quartile WHEN 1 THEN 'Gold' WHEN 2 THEN 'Silver' WHEN 3 THEN 'Bronze' ELSE 'Basic' END AS tier
FROM q
ORDER BY quartile, spend_90d DESC, customer_id;
```

## Common mistakes

- orders ascending, so the smallest spenders become Gold
- splits the spend range into 4 equal-width buckets instead of 4 equal-size groups
- breaks ties by customer_id descending

## Try it yourself

Close this tab, rewrite the query from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
