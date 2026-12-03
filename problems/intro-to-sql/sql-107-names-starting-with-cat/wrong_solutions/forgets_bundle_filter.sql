-- Expected verdict: WA
-- Bug: Forgets to exclude bundles
-- Bug (vi): Quên loại combo
SELECT product_id, product_name
FROM products
WHERE product_name ILIKE 'cat %';
