-- Expected verdict: WA
-- Bug: Sorts by the raw origin_city column -> 'Unknown' rows end up last instead of in alphabetical position
-- Bug (vi): Sắp theo cột origin_city gốc → các dòng 'Unknown' nằm cuối thay vì đúng vị trí theo bảng chữ cái
SELECT product_id, product_name,
       COALESCE(origin_city, 'Unknown') AS origin_label,
       rating,
       COALESCE(stock_qty, 0) AS stock_on_hand
FROM products
WHERE launch_year >= 2020
ORDER BY origin_city ASC, rating DESC NULLS LAST, product_id ASC;
