## Approach

1. Build the set of online customers and the set of store customers.
2. `INTERSECT` keeps the values present in both and removes duplicates.
3. One ORDER BY at the end sorts the combined result.

## Reference query

```sql
SELECT customer_id FROM sales WHERE channel = 'online'
INTERSECT
SELECT customer_id FROM sales WHERE channel = 'store'
ORDER BY customer_id;
```

## Common mistakes

- UNION returns customers of either channel
- INTERSECT ALL keeps a customer several times
- returns every online customer

## Try it yourself

Close this tab, rewrite the query from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
