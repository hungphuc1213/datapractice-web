-- Expected verdict: WA
-- Bug: CPA divides spend by clicks (that is CPC)
-- Bug (vi): CPA chia chi phí cho số click (đó là CPC)
SELECT channel, SUM(spend) AS spend, ROUND(SUM(clicks) * 100.0 / SUM(impressions), 2) AS ctr,
       ROUND(SUM(spend)::numeric / NULLIF(SUM(clicks), 0), 0) AS cpa, ROUND(SUM(revenue)::numeric / SUM(spend), 2) AS roas
FROM ad_daily GROUP BY channel ORDER BY roas DESC, channel;
