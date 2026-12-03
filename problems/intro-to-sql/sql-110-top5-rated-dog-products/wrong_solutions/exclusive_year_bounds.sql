-- Expected verdict: WA
-- Bug: Uses > 2019 AND < 2023 -> products from 2019 and 2023 are lost
-- Bug (vi): Dùng > 2019 AND < 2023 → mất sản phẩm năm 2019 và 2023
SELECT product_id, product_name, launch_year, rating, price
FROM products
WHERE pet_type = 'Dog'
  AND launch_year > 2019 AND launch_year < 2023
  AND rating IS NOT NULL
ORDER BY rating DESC, price ASC, product_id ASC
LIMIT 5;
