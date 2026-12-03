-- Expected verdict: WA
-- Bug: Uses = NULL -> the condition is never true, 0 rows
-- Bug (vi): Dùng = NULL → điều kiện không bao giờ đúng, 0 dòng
SELECT product_id, product_name, launch_year, rating, stock_qty
FROM products
WHERE launch_year > 2020
  AND (rating = NULL OR stock_qty = NULL);
