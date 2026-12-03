-- Expected verdict: WA
-- Bug: Uses > 2018 AND < 2022 -> products from exactly 2018 or 2022 are lost
-- Bug (vi): Dùng > 2018 AND < 2022 → mất sản phẩm đúng năm 2018 hoặc 2022
SELECT product_id, product_name, pet_type, launch_year
FROM products
WHERE launch_year > 2018 AND launch_year < 2022
  AND (pet_type = 'Bird' OR pet_type = 'Fish');
