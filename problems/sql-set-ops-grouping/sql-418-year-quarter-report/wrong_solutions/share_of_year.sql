-- Expected verdict: WA
-- Bug: share is computed against the year instead of the whole period
-- Bug (vi): tỉ trọng tính trên năm thay vì cả giai đoạn
WITH s AS (SELECT EXTRACT(YEAR FROM sale_date)::int AS yr, EXTRACT(QUARTER FROM sale_date)::int AS qtr, amount FROM sales WHERE NOT returned),
     r AS (SELECT yr, qtr, GROUPING(yr) AS g_yr, GROUPING(qtr) AS g_qtr, SUM(amount) AS revenue FROM s GROUP BY ROLLUP (yr, qtr))
SELECT CASE WHEN g_yr = 1 THEN 'Grand total' WHEN g_qtr = 1 THEN yr || ' total' ELSE yr || '-Q' || qtr END AS period, revenue,
       ROUND(revenue * 100.0 / COALESCE((SELECT SUM(amount) FROM s x WHERE x.yr = r.yr), (SELECT SUM(amount) FROM s)), 1) AS share_pct
FROM r ORDER BY g_yr, yr, g_qtr, qtr;
