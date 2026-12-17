-- Expected verdict: WA
-- Bug: RANK / COUNT is not PERCENT_RANK (it never reaches 0)
-- Bug (vi): RANK / COUNT không phải PERCENT_RANK (không bao giờ bằng 0)
WITH r AS (SELECT kit_id, cuisine, orders, RANK() OVER (PARTITION BY cuisine ORDER BY orders)::numeric / COUNT(*) OVER (PARTITION BY cuisine) AS pr,
                  CUME_DIST() OVER (PARTITION BY cuisine ORDER BY orders) AS cd FROM kits)
SELECT kit_id, cuisine, orders, ROUND(pr, 3) AS pct_rank, ROUND(cd::numeric, 3) AS cume_dist,
       CASE WHEN cd > 0.75 THEN 'yes' ELSE 'no' END AS top_quartile FROM r ORDER BY cuisine, orders, kit_id;
