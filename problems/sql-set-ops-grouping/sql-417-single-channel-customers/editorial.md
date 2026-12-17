## Approach

1. Online-only = online customers EXCEPT store customers; store-only is the mirror.
2. Stack the two results with UNION ALL (they cannot overlap).
3. EXCEPT compares whole rows: the constant label must be the same on both sides of each EXCEPT. Parentheses make the order explicit.

## Reference query

```sql
(SELECT customer_id, 'online' AS only_channel FROM sales WHERE channel = 'online'
 EXCEPT
 SELECT customer_id, 'online' FROM sales WHERE channel = 'store')
UNION ALL
(SELECT customer_id, 'store' FROM sales WHERE channel = 'store'
 EXCEPT
 SELECT customer_id, 'store' FROM sales WHERE channel = 'online')
ORDER BY customer_id;
```

## Common mistakes

- returns only the online-only customers
- the second EXCEPT compares ('store') rows with ('online') rows, so nothing is removed
- lists every customer-channel pair, including customers of both channels

## Try it yourself

Close this tab, rewrite the query from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
