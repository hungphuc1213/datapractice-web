SELECT
    COUNT(*)                    AS total_products,
    COUNT(DISTINCT brand)       AS brand_count,
    COUNT(DISTINCT origin_city) AS origin_city_count,
    COUNT(rating)               AS rated_products
FROM products;
