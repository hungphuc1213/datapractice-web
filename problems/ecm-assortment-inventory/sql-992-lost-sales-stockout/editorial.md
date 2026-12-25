## Approach

1. `AVG(…) FILTER (WHERE in_stock = 1)` separates the two kinds of zero.
2. An average over no row is NULL: let it travel through the formula.
3. Join the price last and round once.

## Reference query

```sql
WITH d AS (SELECT sku, COUNT(*) FILTER (WHERE in_stock = 0) AS days_out, AVG(units_sold) FILTER (WHERE in_stock = 1) AS avg_demand FROM daily_stock GROUP BY sku)
SELECT d.sku, d.days_out, ROUND(d.avg_demand, 2) AS avg_daily_demand, ROUND(d.avg_demand * d.days_out, 1) AS lost_units,
       ROUND(d.avg_demand * d.days_out * p.price, 0) AS lost_revenue
FROM d JOIN products p ON p.sku = d.sku WHERE d.days_out > 0 ORDER BY lost_revenue DESC NULLS LAST, d.sku;
```

## Common mistakes

- includes the empty days in the average, which hides the problem
- leaves out days with stock but no sale
- shows 0 for a product that was never available

## Try it yourself

Close this tab, rewrite the query from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
