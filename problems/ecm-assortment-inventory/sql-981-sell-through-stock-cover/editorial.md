## Approach

1. Aggregate `sales` per SKU, then `LEFT JOIN` from `inventory`.
2. Closing stock = opening + received − sold.
3. Cover = closing stock / (sold / 4). Protect the division with `NULLIF`.

## Reference query

```sql
WITH s AS (SELECT sku, SUM(units) AS sold FROM sales GROUP BY sku),
b AS (SELECT i.sku, COALESCE(s.sold, 0) AS sold, i.opening_stock + i.received AS available FROM inventory i LEFT JOIN s ON s.sku = i.sku)
SELECT sku, sold AS units_sold, ROUND(sold * 100.0 / available, 2) AS sell_through_pct,
       ROUND((available - sold) * 4.0 / NULLIF(sold, 0), 1) AS weeks_of_cover,
       CASE WHEN sold = 0 THEN 'no sales' WHEN (available - sold) * 4.0 / sold < 2 THEN 'reorder'
            WHEN (available - sold) * 4.0 / sold > 12 THEN 'overstock' ELSE 'ok' END AS stock_status
FROM b ORDER BY sku;
```

## Common mistakes

- drops the products without sales, the dead stock you are looking for
- treats the 4-week total as if it were one week

## Try it yourself

Close this tab, rewrite the query from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
