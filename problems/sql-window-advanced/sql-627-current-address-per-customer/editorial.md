## Approach

1. Number the rows of each customer from newest to oldest with ROW_NUMBER; the tie-breaker makes the order unique.
2. Keep `rn = 1`. ROW_NUMBER never repeats a number, unlike RANK.
3. A window COUNT gives the number of changes without a second query.

## Reference query

```sql
WITH r AS (
    SELECT customer_id, address, updated_at,
           ROW_NUMBER() OVER (PARTITION BY customer_id ORDER BY updated_at DESC, change_id DESC) AS rn,
           COUNT(*)     OVER (PARTITION BY customer_id) AS changes
    FROM address_changes
)
SELECT customer_id, address, updated_at, changes
FROM r
WHERE rn = 1
ORDER BY customer_id;
```

## Common mistakes

- joins on MAX(updated_at): a tie returns two rows for one customer
- RANK keeps every row tied at rank 1
- on a tie keeps the smaller change_id

## Try it yourself

Close this tab, rewrite the query from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
