-- Expected verdict: WA
-- Bug: 'divergence' when both growths are negative too
-- Bug (vi): gắn 'divergence' cả khi hai mức tăng trưởng cùng âm
WITH p AS (SELECT city, SUM(revenue) FILTER (WHERE month = (SELECT MIN(month) FROM city_monthly)) AS rev0,
                  SUM(revenue) FILTER (WHERE month = (SELECT MAX(month) FROM city_monthly)) AS rev1,
                  SUM(new_customers) FILTER (WHERE month = (SELECT MIN(month) FROM city_monthly)) AS cus0,
                  SUM(new_customers) FILTER (WHERE month = (SELECT MAX(month) FROM city_monthly)) AS cus1 FROM city_monthly GROUP BY city),
     g AS (SELECT city, rev1 * 100.0 / SUM(rev1) OVER () AS share, (rev1 - rev0) * 100.0 / rev0 AS rg, (cus1 - cus0) * 100.0 / cus0 AS cg,
                  (SUM(rev1) OVER () - SUM(rev0) OVER ()) * 100.0 / SUM(rev0) OVER () AS chain_rg FROM p)
SELECT city, ROUND(share, 2) AS revenue_share, ROUND(rg, 2) AS revenue_growth, ROUND(cg, 2) AS customer_growth,
       CASE WHEN rg < 0 OR cg < 0 THEN 'divergence' WHEN share < 10 AND rg > 2 * chain_rg THEN 'hidden gem' ELSE 'normal' END AS label
FROM g ORDER BY label, revenue_share DESC;
