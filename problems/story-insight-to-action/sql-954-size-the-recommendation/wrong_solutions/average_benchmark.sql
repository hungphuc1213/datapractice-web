-- Expected verdict: WA
-- Bug: uses the average conversion as the benchmark instead of the median
-- Bug (vi): dùng conversion trung bình làm mốc thay vì trung vị
WITH s AS (
    SELECT store_id, region, visitors, avg_basket, buyers * 1.0 / visitors AS conv
    FROM store_metrics
),
m AS (
    SELECT region, AVG(conv) AS center_conv
    FROM s
    GROUP BY region
)
SELECT s.region,
       COUNT(*) AS stores_below,
       ROUND(SUM(s.visitors * (m.center_conv - s.conv) * s.avg_basket)) AS extra_revenue
FROM s
JOIN m ON m.region = s.region
WHERE s.conv < m.center_conv
GROUP BY s.region
ORDER BY extra_revenue DESC, s.region;
