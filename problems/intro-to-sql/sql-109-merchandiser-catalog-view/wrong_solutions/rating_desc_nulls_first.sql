-- Expected verdict: WA
-- Bug: ORDER BY rating DESC without NULLS LAST -> unrated products come first in each city
-- Bug (vi): ORDER BY rating DESC không có NULLS LAST → sản phẩm chưa đánh giá đứng đầu mỗi thành phố
SELECT product_id, product_name,
       COALESCE(origin_city, 'Unknown') AS origin_label,
       rating,
       COALESCE(stock_qty, 0) AS stock_on_hand
FROM products
WHERE launch_year >= 2020
ORDER BY origin_label ASC, rating DESC, product_id ASC;
