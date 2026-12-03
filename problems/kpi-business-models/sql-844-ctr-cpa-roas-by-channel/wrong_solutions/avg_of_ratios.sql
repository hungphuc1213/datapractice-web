-- Expected verdict: WA
-- Bug: averages the daily CTRs instead of dividing the totals
-- Bug (vi): lấy trung bình CTR từng ngày thay vì chia trên tổng
SELECT channel, SUM(spend) AS spend, ROUND(AVG(clicks * 100.0 / impressions), 2) AS ctr,
       ROUND(SUM(spend)::numeric / NULLIF(SUM(conversions), 0), 0) AS cpa, ROUND(SUM(revenue)::numeric / SUM(spend), 2) AS roas
FROM ad_daily GROUP BY channel ORDER BY roas DESC, channel;
