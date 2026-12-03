## Approach

1. Pivot the two months onto one row per city with SUM(...) FILTER.
2. Window SUMs over all cities give the shares and the chain's growth.
3. Label with a CASE: the first matching condition wins, so put 'divergence' first.

## Reference query

```sql
WITH p AS (
    SELECT city,
           SUM(revenue) FILTER (WHERE month = (SELECT MIN(month) FROM city_monthly)) AS rev0,
           SUM(revenue) FILTER (WHERE month = (SELECT MAX(month) FROM city_monthly)) AS rev1,
           SUM(new_customers) FILTER (WHERE month = (SELECT MIN(month) FROM city_monthly)) AS cus0,
           SUM(new_customers) FILTER (WHERE month = (SELECT MAX(month) FROM city_monthly)) AS cus1
    FROM city_monthly
    GROUP BY city
),
g AS (
    SELECT city,
           rev1 * 100.0 / SUM(rev1) OVER () AS share,
           (rev1 - rev0) * 100.0 / rev0 AS rg,
           (cus1 - cus0) * 100.0 / cus0 AS cg,
           (SUM(rev1) OVER () - SUM(rev0) OVER ()) * 100.0 / SUM(rev0) OVER () AS chain_rg
    FROM p
)
SELECT city, ROUND(share, 2) AS revenue_share, ROUND(rg, 2) AS revenue_growth, ROUND(cg, 2) AS customer_growth,
       CASE WHEN (rg > 0 AND cg < 0) OR (rg < 0 AND cg > 0) THEN 'divergence'
            WHEN share < 10 AND rg > 2 * chain_rg THEN 'hidden gem'
            ELSE 'normal' END AS label
FROM g
ORDER BY label, revenue_share DESC;
```

## Common mistakes

- 'divergence' when both growths are negative too
- hidden gem compares with the average of the city growths instead of the chain's total growth

## Try it yourself

Close this tab, rewrite the query from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
