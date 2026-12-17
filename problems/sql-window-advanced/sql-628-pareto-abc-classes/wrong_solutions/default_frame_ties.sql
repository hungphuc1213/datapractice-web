-- Expected verdict: WA
-- Bug: ORDER BY revenue only uses the default RANGE frame: tied products get the same running total
-- Bug (vi): chỉ ORDER BY revenue dùng frame RANGE mặc định: sản phẩm bằng doanh thu có cùng tổng lũy kế
WITH c AS (SELECT product_id, revenue, SUM(revenue) OVER (ORDER BY revenue DESC) * 100.0 / SUM(revenue) OVER () AS share FROM products)
SELECT product_id, revenue, ROUND(share, 2) AS cum_share, CASE WHEN share <= 80 THEN 'A' WHEN share <= 95 THEN 'B' ELSE 'C' END AS abc_class
FROM c ORDER BY revenue DESC, product_id;
