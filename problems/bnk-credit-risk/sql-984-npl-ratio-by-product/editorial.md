## Approach

1. Compute the worst `days_past_due` per customer with a window function.
2. Classify every loan by that worst value.
3. Sum money per product, then divide.

## Reference query

```sql
WITH c AS (SELECT *, MAX(days_past_due) OVER (PARTITION BY customer_id) AS worst FROM loans)
SELECT product, SUM(outstanding) AS outstanding, COALESCE(SUM(outstanding) FILTER (WHERE worst > 90), 0) AS npl_outstanding,
       ROUND(COALESCE(SUM(outstanding) FILTER (WHERE worst > 90), 0) * 100.0 / SUM(outstanding), 2) AS npl_ratio_pct
FROM c GROUP BY product ORDER BY npl_ratio_pct DESC, product;
```

## Common mistakes

- ignores the customer rule
- treats exactly 90 days as non-performing
- computes the ratio on the number of loans

## Try it yourself

Close this tab, rewrite the query from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
