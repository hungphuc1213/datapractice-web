-- Expected verdict: WA
-- Bug: ILIKE 'cat%' without the space -> catches Catnip/Catalina/Cats
-- Bug (vi): ILIKE 'cat%' không có dấu cách → bắt cả Catnip/Catalina/Cats
SELECT product_id, product_name
FROM products
WHERE product_name ILIKE 'cat%'
  AND product_name NOT ILIKE '%bundle%';
