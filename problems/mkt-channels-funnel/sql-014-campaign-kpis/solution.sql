SELECT campaign, SUM(spend) AS spend, ROUND(SUM(clicks) * 100.0 / SUM(impressions), 2) AS ctr_pct,
       ROUND(SUM(orders) * 100.0 / SUM(clicks), 2) AS cvr_pct, ROUND(SUM(spend) * 1.0 / NULLIF(SUM(orders), 0), 0) AS cpa,
       ROUND(SUM(revenue) * 1.0 / SUM(spend), 2) AS roas
FROM ad_days GROUP BY campaign ORDER BY campaign;
