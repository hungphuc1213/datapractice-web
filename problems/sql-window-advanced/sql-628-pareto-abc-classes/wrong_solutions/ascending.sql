-- Expected verdict: WA
-- Bug: accumulates from the smallest product
-- Bug (vi): cộng dồn từ sản phẩm nhỏ nhất
WITH c AS (SELECT product_id, revenue, SUM(revenue) OVER (ORDER BY revenue, product_id ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW) * 100.0
                  / SUM(revenue) OVER () AS share FROM products)
SELECT product_id, revenue, ROUND(share, 2) AS cum_share, CASE WHEN share <= 80 THEN 'A' WHEN share <= 95 THEN 'B' ELSE 'C' END AS abc_class
FROM c ORDER BY revenue DESC, product_id;
