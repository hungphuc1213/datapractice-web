-- Expected verdict: WA
-- Bug: Returns distinct categories only (pet_type column missing)
-- Bug (vi): Chỉ trả về các nhóm sản phẩm khác nhau (thiếu cột pet_type)
SELECT DISTINCT category
FROM products
WHERE launch_year >= 2022;
