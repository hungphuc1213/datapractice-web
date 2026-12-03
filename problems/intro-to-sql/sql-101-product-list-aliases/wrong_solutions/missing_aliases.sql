-- Expected verdict: WA
-- Bug: Selects the right columns but forgets the aliases -> wrong column names
-- Bug (vi): Chọn đúng cột nhưng quên alias → sai tên cột
SELECT product_id, product_name, price, weight_g
FROM products;
