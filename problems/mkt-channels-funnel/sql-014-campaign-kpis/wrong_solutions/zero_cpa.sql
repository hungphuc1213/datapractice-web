-- Expected verdict: WA
-- Bug: shows a CPA of 0 for a campaign without orders, which then looks like the best one
-- Bug (vi): ghi CPA bằng 0 cho chiến dịch không có đơn, khiến nó trông tốt nhất
SELECT campaign, SUM(spend) AS spend, ROUND(SUM(clicks) * 100.0 / SUM(impressions), 2) AS ctr_pct,
       ROUND(SUM(orders) * 100.0 / SUM(clicks), 2) AS cvr_pct, COALESCE(ROUND(SUM(spend) * 1.0 / NULLIF(SUM(orders), 0), 0), 0) AS cpa,
       ROUND(SUM(revenue) * 1.0 / SUM(spend), 2) AS roas
FROM ad_days GROUP BY campaign ORDER BY campaign;
