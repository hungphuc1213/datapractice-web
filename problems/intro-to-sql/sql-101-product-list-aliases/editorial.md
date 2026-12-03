## Approach

1. Read the required output: four columns, with three of them renamed.
2. List the columns in `SELECT` in the exact order of the Output table.
3. Rename a column with `AS new_name`: `product_name AS item_name`, `price AS unit_price_usd`, `weight_g AS pack_weight_g`.
4. No filter is needed, so there is no `WHERE`: every product is returned.

## Reference query

```sql
SELECT
    product_id,
    product_name AS item_name,
    price        AS unit_price_usd,
    weight_g     AS pack_weight_g
FROM products;
```

## Common mistakes

- Puts stock_qty under pack_weight_g instead of weight_g
- Selects the right columns but forgets the aliases → wrong column names
- SELECT * → returns every column instead of the four requested

## Try it yourself

Close this tab, rewrite the query from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
