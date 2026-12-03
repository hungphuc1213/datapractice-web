-- Expected verdict: WA
-- Bug: No NULL filter -> unrated products come first under DESC
-- Bug (vi): Không lọc NULL → sản phẩm chưa đánh giá đứng đầu khi sắp DESC
SELECT product_id, product_name, launch_year, rating, price
FROM products
WHERE pet_type = 'Dog'
  AND launch_year BETWEEN 2019 AND 2023
ORDER BY rating DESC, price ASC, product_id ASC
LIMIT 5;
