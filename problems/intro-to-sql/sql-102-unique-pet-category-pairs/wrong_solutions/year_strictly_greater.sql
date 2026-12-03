-- Expected verdict: WA
-- Bug: Uses launch_year > 2022 -> products launched in 2022 are lost
-- Bug (vi): Dùng launch_year > 2022 → mất sản phẩm ra mắt năm 2022
SELECT DISTINCT pet_type, category
FROM products
WHERE launch_year > 2022;
