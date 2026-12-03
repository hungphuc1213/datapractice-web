SELECT
    product_id,
    product_name,
    launch_year,
    rating,
    stock_qty
FROM products
WHERE launch_year > 2020
  AND (rating IS NULL OR stock_qty IS NULL);
