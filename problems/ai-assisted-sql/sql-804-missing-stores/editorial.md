## Approach

1. Compare the number of rows with the number of stores: that single check exposes the error.
2. For a store without orders `o.status` is NULL, and WHERE removes the row.
3. Move the condition into the ON clause.

## A better request next time

The one-sentence request left this out, so the assistant had to guess. Add it, and the first draft is likely to be right:

```prompt-good
Report completed orders and revenue per store. Use a LEFT JOIN so that no store is lost.
A store without a completed order must still appear, with 0. Put the status condition in ON, not in WHERE.
```

## Reference query

```sql
SELECT s.store_name, s.region, COUNT(o.order_id) AS completed_orders, COALESCE(SUM(o.amount), 0) AS revenue
FROM stores s
LEFT JOIN orders o ON o.store_id = s.store_id AND o.status = 'completed'
GROUP BY s.store_id, s.store_name, s.region
ORDER BY revenue DESC, s.store_name;
```

## Common mistakes

- filters the right table in WHERE, which turns the LEFT JOIN into an INNER JOIN
- COUNT(*) gives 1 for a store without orders

## Try it yourself

Close this tab, rewrite the query from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
