## Approach

1. Each grouping set is an independent GROUP BY; the results are stacked like a UNION ALL.
2. `GROUPING(col) = 0` means the row is grouped by that column.
3. `COALESCE(channel, region, 'All')` picks the one that is filled.

## Reference query

```sql
SELECT
    CASE WHEN GROUPING(channel) = 0 THEN 'channel'
         WHEN GROUPING(region) = 0  THEN 'region'
         ELSE 'total' END                     AS breakdown,
    COALESCE(channel, region, 'All')          AS value,
    SUM(amount)                               AS revenue,
    COUNT(*)                                  AS sales
FROM sales
WHERE NOT returned
GROUP BY GROUPING SETS ((channel), (region), ())
ORDER BY 1, 2;
```

## Common mistakes

- ROLLUP (channel, region) builds channel × region rows instead of a region breakdown
- forgets the empty grouping set ()
- keeps returned sales

## Try it yourself

Close this tab, rewrite the query from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
