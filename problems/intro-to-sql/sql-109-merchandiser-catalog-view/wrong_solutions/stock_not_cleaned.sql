-- Expected verdict: WA
-- Bug: Forgets COALESCE on stock_qty -> NULL instead of 0
-- Bug (vi): Quên COALESCE cho stock_qty → NULL thay vì 0
SELECT product_id, product_name,
       COALESCE(origin_city, 'Unknown') AS origin_label,
       rating,
       stock_qty AS stock_on_hand
FROM products
WHERE launch_year >= 2020
ORDER BY origin_label ASC, rating DESC NULLS LAST, product_id ASC;
