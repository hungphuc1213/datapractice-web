-- Expected verdict: WA
-- Bug: credits the campaign with every buyer, also those who would have come anyway
-- Bug (vi): ghi công mọi người mua cho chiến dịch, kể cả người đằng nào cũng mua
WITH g AS (
    SELECT campaign, COUNT(*) FILTER (WHERE grp = 'exposed') AS reached, SUM(bought) FILTER (WHERE grp = 'exposed') AS buyers,
           AVG(bought) FILTER (WHERE grp = 'exposed') AS r1, AVG(bought) FILTER (WHERE grp = 'holdout') AS r0
    FROM campaign_customers GROUP BY campaign
)
SELECT campaign, reached, buyers, ROUND(r1 * 100, 1) AS exposed_rate_pct, ROUND(r0 * 100, 1) AS holdout_rate_pct, ROUND(reached * r1, 1) AS incremental_buyers
FROM g ORDER BY campaign;
