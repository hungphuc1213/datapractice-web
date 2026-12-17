## Approach

1. `A EXCEPT B` keeps the rows of A that are not in B, without duplicates. Order matters: A EXCEPT B ≠ B EXCEPT A.
2. Apply the same filter (not returned) to both sides.

## Reference query

```sql
SELECT customer_id FROM sales WHERE NOT returned AND sale_date <  DATE '2026-01-01'
EXCEPT
SELECT customer_id FROM sales WHERE NOT returned AND sale_date >= DATE '2026-01-01'
ORDER BY customer_id;
```

## Common mistakes

- subtracts in the wrong direction (new customers of 2026)
- counts returned sales as buying
- EXCEPT ALL subtracts sale by sale and keeps duplicates

## Try it yourself

Close this tab, rewrite the query from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
