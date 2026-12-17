-- Expected verdict: WA
-- Bug: keeps returned sales
-- Bug (vi): giữ cả giao dịch bị trả
SELECT CASE WHEN GROUPING(channel) = 0 THEN 'channel' WHEN GROUPING(region) = 0 THEN 'region' ELSE 'total' END AS breakdown,
       COALESCE(channel, region, 'All') AS value, SUM(amount) AS revenue, COUNT(*) AS sales
FROM sales GROUP BY GROUPING SETS ((channel), (region), ()) ORDER BY 1, 2;
