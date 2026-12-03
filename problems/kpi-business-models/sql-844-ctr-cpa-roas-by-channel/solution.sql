SELECT
    channel,
    SUM(spend) AS spend,
    ROUND(SUM(clicks) * 100.0 / SUM(impressions), 2) AS ctr,
    ROUND(SUM(spend)::numeric / NULLIF(SUM(conversions), 0), 0) AS cpa,
    ROUND(SUM(revenue)::numeric / SUM(spend), 2) AS roas
FROM ad_daily
GROUP BY channel
ORDER BY roas DESC, channel;
