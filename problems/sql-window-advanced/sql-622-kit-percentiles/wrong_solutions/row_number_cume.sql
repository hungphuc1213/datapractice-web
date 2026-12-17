-- Expected verdict: WA
-- Bug: ROW_NUMBER / COUNT splits ties, so tied kits get different values
-- Bug (vi): ROW_NUMBER / COUNT tách các bộ bằng nhau thành giá trị khác nhau
WITH r AS (SELECT kit_id, cuisine, orders, PERCENT_RANK() OVER (PARTITION BY cuisine ORDER BY orders) AS pr,
                  ROW_NUMBER() OVER (PARTITION BY cuisine ORDER BY orders, kit_id)::numeric / COUNT(*) OVER (PARTITION BY cuisine) AS cd FROM kits)
SELECT kit_id, cuisine, orders, ROUND(pr::numeric, 3) AS pct_rank, ROUND(cd, 3) AS cume_dist,
       CASE WHEN cd > 0.75 THEN 'yes' ELSE 'no' END AS top_quartile FROM r ORDER BY cuisine, orders, kit_id;
