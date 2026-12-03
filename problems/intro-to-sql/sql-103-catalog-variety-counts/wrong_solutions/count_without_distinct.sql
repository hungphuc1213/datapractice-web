-- Expected verdict: WA
-- Bug: COUNT(brand) for brand_count -> counts products, not different brands
-- Bug (vi): COUNT(brand) cho brand_count → đếm số sản phẩm, không phải số thương hiệu khác nhau
SELECT
    COUNT(*) AS total_products,
    COUNT(brand) AS brand_count,
    COUNT(DISTINCT origin_city) AS origin_city_count,
    COUNT(rating) AS rated_products
FROM products;
