## Approach

1. Aggregate sales and stock separately, then join one row per category.
2. Stock is valued at cost, so the numerator must be at cost too.
3. Days on hand is turnover seen the other way: 90 / turnover.

## Reference query

```sql
WITH c AS (SELECT category, SUM(units::bigint * unit_cost) AS cogs FROM sales WHERE sale_date BETWEEN DATE '2026-01-01' AND DATE '2026-03-31' GROUP BY category),
i AS (SELECT category, AVG(stock_value) AS avg_stock FROM stock_snapshots  GROUP BY category)
SELECT i.category, COALESCE(c.cogs, 0) AS cogs, ROUND(i.avg_stock, 0) AS avg_stock_value, ROUND(COALESCE(c.cogs, 0) / i.avg_stock, 2) AS turnover,
       ROUND(90 * i.avg_stock / c.cogs, 1) AS days_on_hand
FROM i LEFT JOIN c ON c.category = i.category ORDER BY turnover, i.category;
```

## Common mistakes

- divides revenue by stock at cost: two different price levels
- uses only the closing stock
- includes sales outside Q1

## Try it yourself

Close this tab, rewrite the query from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
