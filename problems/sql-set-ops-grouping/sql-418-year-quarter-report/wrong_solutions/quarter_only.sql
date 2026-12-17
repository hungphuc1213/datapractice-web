-- Expected verdict: WA
-- Bug: groups by quarter without the year: Q2 of two years merge
-- Bug (vi): gom theo quý mà không có năm: Q2 của hai năm bị gộp
WITH s AS (SELECT EXTRACT(YEAR FROM sale_date)::int AS yr, EXTRACT(QUARTER FROM sale_date)::int AS qtr, amount FROM sales WHERE NOT returned),
     r AS (SELECT qtr, GROUPING(qtr) AS g_qtr, SUM(amount) AS revenue FROM s GROUP BY ROLLUP (qtr))
SELECT CASE WHEN g_qtr = 1 THEN 'Grand total' ELSE 'Q' || qtr END AS period, revenue,
       ROUND(revenue * 100.0 / (SELECT SUM(amount) FROM s), 1) AS share_pct
FROM r ORDER BY g_qtr, qtr;
