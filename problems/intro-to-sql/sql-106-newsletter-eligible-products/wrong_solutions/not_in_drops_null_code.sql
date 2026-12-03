-- Expected verdict: WA
-- Bug: Plain NOT IN -> products without a discount code (NULL) disappear
-- Bug (vi): NOT IN thuần → sản phẩm không có mã giảm giá (NULL) biến mất
SELECT product_id, product_name, pet_type, discount_code
FROM products
WHERE pet_type IN ('Cat', 'Bird', 'Small Pet')
  AND discount_code NOT IN ('CLEAR90', 'STAFF50');
