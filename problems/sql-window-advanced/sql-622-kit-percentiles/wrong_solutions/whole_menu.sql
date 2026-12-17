-- Expected verdict: WA
-- Bug: ranks across the whole menu instead of within the cuisine
-- Bug (vi): xếp hạng trên toàn thực đơn thay vì trong từng ẩm thực
WITH r AS (SELECT kit_id, cuisine, orders, PERCENT_RANK() OVER (ORDER BY orders) AS pr, CUME_DIST() OVER (ORDER BY orders) AS cd FROM kits)
SELECT kit_id, cuisine, orders, ROUND(pr::numeric, 3) AS pct_rank, ROUND(cd::numeric, 3) AS cume_dist,
       CASE WHEN cd > 0.75 THEN 'yes' ELSE 'no' END AS top_quartile FROM r ORDER BY cuisine, orders, kit_id;
