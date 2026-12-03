-- Expected verdict: WA
-- Bug: COUNT(*) for rated_products -> products without reviews are counted
-- Bug (vi): COUNT(*) cho rated_products → tính cả sản phẩm chưa có đánh giá
SELECT
    COUNT(*) AS total_products,
    COUNT(DISTINCT brand) AS brand_count,
    COUNT(DISTINCT origin_city) AS origin_city_count,
    COUNT(*) AS rated_products
FROM products;
