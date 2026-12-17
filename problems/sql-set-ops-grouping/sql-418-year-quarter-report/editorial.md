## Approach

1. Extract year and quarter in a CTE, then `GROUP BY ROLLUP (yr, qtr)`: quarter rows, one row per year, one grand total.
2. Keep `GROUPING()` as columns to build the label and to sort (quarters, then the year subtotal, grand total last).
3. Divide by the grand total from a scalar subquery.

## Reference query

```sql
WITH s AS (
    SELECT EXTRACT(YEAR FROM sale_date)::int AS yr, EXTRACT(QUARTER FROM sale_date)::int AS qtr, amount
    FROM sales
    WHERE NOT returned
), r AS (
    SELECT yr, qtr, GROUPING(yr) AS g_yr, GROUPING(qtr) AS g_qtr, SUM(amount) AS revenue
    FROM s
    GROUP BY ROLLUP (yr, qtr)
)
SELECT
    CASE WHEN g_yr = 1  THEN 'Grand total'
         WHEN g_qtr = 1 THEN yr || ' total'
         ELSE yr || '-Q' || qtr END                                  AS period,
    revenue,
    ROUND(revenue * 100.0 / (SELECT SUM(amount) FROM s), 1)          AS share_pct
FROM r
ORDER BY g_yr, yr, g_qtr, qtr;
```

## Common mistakes

- share is computed against the year instead of the whole period
- groups by quarter without the year: Q2 of two years merge
- keeps returned sales

## Try it yourself

Close this tab, rewrite the query from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
