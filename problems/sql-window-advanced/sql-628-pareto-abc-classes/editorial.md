## Approach

1. With ORDER BY and no frame, a window SUM uses `RANGE UNBOUNDED PRECEDING`: rows with the same ORDER BY value are peers and all get the total up to the last of them.
2. Write `ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW` (and a unique order) to accumulate row by row.
3. Divide by `SUM(revenue) OVER ()`, the grand total.

## Reference query

```sql
WITH c AS (
    SELECT product_id, revenue,
           SUM(revenue) OVER (ORDER BY revenue DESC, product_id
                              ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW) * 100.0
           / SUM(revenue) OVER () AS share
    FROM products
)
SELECT product_id, revenue, ROUND(share, 2) AS cum_share,
       CASE WHEN share <= 80 THEN 'A' WHEN share <= 95 THEN 'B' ELSE 'C' END AS abc_class
FROM c
ORDER BY revenue DESC, product_id;
```

## Common mistakes

- ORDER BY revenue only uses the default RANGE frame: tied products get the same running total
- uses each product's own share instead of the running share
- accumulates from the smallest product

## Try it yourself

Close this tab, rewrite the query from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
