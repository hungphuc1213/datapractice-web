-- Expected verdict: WA
-- Bug: keeps stores above the median (negative gaps reduce the total)
-- Bug (vi): giữ cả cửa hàng trên trung vị (khoảng cách âm làm giảm tổng)
WITH s AS (
    SELECT store_id, region, visitors, avg_basket, buyers * 1.0 / visitors AS conv
    FROM store_metrics
),
m AS (
    SELECT region, PERCENTILE_CONT(0.5) WITHIN GROUP (ORDER BY conv) AS center_conv
    FROM s
    GROUP BY region
)
SELECT s.region,
       COUNT(*) AS stores_below,
       ROUND(SUM(s.visitors * (m.center_conv - s.conv) * s.avg_basket)) AS extra_revenue
FROM s
JOIN m ON m.region = s.region
WHERE s.conv <> m.center_conv
GROUP BY s.region
ORDER BY extra_revenue DESC, s.region;
