-- Expected verdict: WA
-- Bug: Forgets DISTINCT -> the same pair appears several times
-- Bug (vi): Quên DISTINCT → cùng một cặp xuất hiện nhiều lần
SELECT pet_type, category
FROM products
WHERE launch_year >= 2022;
