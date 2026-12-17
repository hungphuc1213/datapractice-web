-- Expected verdict: WA
-- Bug: uses each product's own share instead of the running share
-- Bug (vi): dùng tỉ trọng riêng của từng sản phẩm thay vì tỉ trọng lũy kế
WITH c AS (SELECT product_id, revenue, revenue * 100.0 / SUM(revenue) OVER () AS share FROM products)
SELECT product_id, revenue, ROUND(share, 2) AS cum_share, CASE WHEN share <= 80 THEN 'A' WHEN share <= 95 THEN 'B' ELSE 'C' END AS abc_class
FROM c ORDER BY revenue DESC, product_id;
