-- Expected verdict: WA
-- Bug: ROLLUP (channel, region) builds channel × region rows instead of a region breakdown
-- Bug (vi): ROLLUP (channel, region) tạo dòng kênh × vùng thay vì cách chia theo vùng
SELECT CASE WHEN GROUPING(channel) = 0 AND GROUPING(region) = 1 THEN 'channel'
            WHEN GROUPING(region) = 0 THEN 'region' ELSE 'total' END AS breakdown,
       COALESCE(region, channel, 'All') AS value, SUM(amount) AS revenue, COUNT(*) AS sales
FROM sales WHERE NOT returned GROUP BY ROLLUP (channel, region) ORDER BY 1, 2;
