-- Expected verdict: WA
-- Bug: Excludes 'CLEAR90' only -> STAFF50 products are kept
-- Bug (vi): Chỉ loại 'CLEAR90' → sản phẩm STAFF50 vẫn được giữ
SELECT product_id, product_name, pet_type, discount_code
FROM products
WHERE pet_type IN ('Cat', 'Bird', 'Small Pet')
  AND (discount_code <> 'CLEAR90' OR discount_code IS NULL);
