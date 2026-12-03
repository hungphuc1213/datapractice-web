-- Expected verdict: WA
-- Bug: OR chain without parentheses -> the discount filter only applies to Small Pet products
-- Bug (vi): Chuỗi OR không có ngoặc → bộ lọc mã giảm giá chỉ áp dụng cho sản phẩm Small Pet
SELECT product_id, product_name, pet_type, discount_code
FROM products
WHERE pet_type = 'Cat' OR pet_type = 'Bird' OR pet_type = 'Small Pet'
  AND (discount_code NOT IN ('CLEAR90', 'STAFF50') OR discount_code IS NULL);
