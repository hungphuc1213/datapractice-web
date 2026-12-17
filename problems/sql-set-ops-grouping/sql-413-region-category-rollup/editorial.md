## Approach

1. `ROLLUP (region, category)` = the groups (region, category), (region) and ().
2. On subtotal rows the rolled-up column is NULL; `GROUPING(col) = 1` says so, then CASE writes the label.
3. Sort with GROUPING() so each subtotal follows its region and the total comes last.

## Reference query

```sql
SELECT
    CASE WHEN GROUPING(region) = 1   THEN 'All regions'    ELSE region   END AS region,
    CASE WHEN GROUPING(category) = 1 THEN 'All categories' ELSE category END AS category,
    SUM(amount) AS revenue
FROM sales
WHERE NOT returned
GROUP BY ROLLUP (region, category)
ORDER BY GROUPING(region), sales.region, GROUPING(category), sales.category;
```

## Common mistakes

- plain GROUP BY: no subtotal and no total rows
- CUBE adds per-category totals across regions too
- ROLLUP (category, region) gives subtotals per category instead of per region

## Try it yourself

Close this tab, rewrite the query from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
