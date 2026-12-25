## Approach

1. Start with the ordered bicycles.
2. Each recursion replaces an item by its components, quantity × quantity.
3. At the end keep the items that never appear as `parent`, and sum them.

## Reference query

```sql
WITH RECURSIVE x AS (
    SELECT product AS item, quantity::bigint AS qty FROM orders
    UNION ALL
    SELECT b.component, x.qty * b.quantity FROM x JOIN bom b ON b.parent = x.item
)
SELECT item AS component, SUM(qty)::bigint AS needed FROM x WHERE item NOT IN (SELECT parent FROM bom) GROUP BY item ORDER BY item;
```

## Common mistakes

- stops after two levels: the parts inside the hub are missing
- forgets the quantity of the level above: spokes for one wheel per bicycle

## Try it yourself

Close this tab, rewrite the query from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
