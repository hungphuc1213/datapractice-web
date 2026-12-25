-- Expected verdict: WA
-- Bug: averages the daily rates: a tiny day counts as much as a big one
-- Bug (vi): lấy trung bình tỷ lệ từng ngày: ngày rất nhỏ nặng ngang ngày lớn
SELECT campaign, SUM(spend) AS spend, ROUND(AVG(clicks * 100.0 / impressions), 2) AS ctr_pct,
       ROUND(SUM(orders) * 100.0 / SUM(clicks), 2) AS cvr_pct, ROUND(SUM(spend) * 1.0 / NULLIF(SUM(orders), 0), 0) AS cpa,
       ROUND(SUM(revenue) * 1.0 / SUM(spend), 2) AS roas
FROM ad_days GROUP BY campaign ORDER BY campaign;
