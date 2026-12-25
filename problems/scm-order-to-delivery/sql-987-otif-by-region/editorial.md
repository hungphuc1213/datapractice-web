## Approach

1. Go up one grain at a time: shipment, line, order, region.
2. At line level sum only the units delivered in time; use a `LEFT JOIN` so undelivered lines give 0.
3. `BOOL_AND` answers "are all lines good?".

## Reference query

```sql
WITH line_ok AS (
    SELECT l.order_id, COALESCE(SUM(s.qty_delivered) FILTER (WHERE s.delivered_date <= o.promised_date), 0) >= l.qty_ordered AS ok
    FROM order_lines l JOIN orders o ON o.order_id = l.order_id LEFT JOIN shipments s ON s.order_id = l.order_id AND s.line_no = l.line_no
    GROUP BY l.order_id, l.line_no, l.qty_ordered),
order_ok AS (SELECT order_id, BOOL_AND(ok) AS ok FROM line_ok GROUP BY order_id)
SELECT o.region, COUNT(*) AS orders, COUNT(*) FILTER (WHERE k.ok) AS otif_orders, ROUND(COUNT(*) FILTER (WHERE k.ok) * 100.0 / COUNT(*), 2) AS otif_pct
FROM orders o JOIN order_ok k ON k.order_id = o.order_id GROUP BY o.region ORDER BY otif_pct, o.region;
```

## Common mistakes

- an inner join hides the lines that never left the warehouse
- accepts the order as soon as one line is good
- checks the quantity but not the date

## Try it yourself

Close this tab, rewrite the query from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
