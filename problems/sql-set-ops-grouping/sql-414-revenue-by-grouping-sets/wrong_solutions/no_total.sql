-- Expected verdict: WA
-- Bug: forgets the empty grouping set ()
-- Bug (vi): quên grouping set rỗng ()
SELECT CASE WHEN GROUPING(channel) = 0 THEN 'channel' ELSE 'region' END AS breakdown,
       COALESCE(channel, region) AS value, SUM(amount) AS revenue, COUNT(*) AS sales
FROM sales WHERE NOT returned GROUP BY GROUPING SETS ((channel), (region)) ORDER BY 1, 2;
