-- Expected verdict: WA
-- Bug: AND instead of OR -> only products missing both values
-- Bug (vi): AND thay cho OR → chỉ lấy sản phẩm thiếu cả hai giá trị
SELECT product_id, product_name, launch_year, rating, stock_qty
FROM products
WHERE launch_year > 2020
  AND rating IS NULL AND stock_qty IS NULL;
