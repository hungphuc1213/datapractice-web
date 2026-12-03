SELECT
    product_id,
    product_name,
    COALESCE(origin_city, 'Unknown') AS origin_label,
    rating,
    COALESCE(stock_qty, 0)           AS stock_on_hand
FROM products
WHERE launch_year >= 2020
ORDER BY
    origin_label ASC,
    rating DESC NULLS LAST,
    product_id ASC;
