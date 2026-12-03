SELECT
    product_id,
    product_name,
    launch_year,
    rating,
    price
FROM products
WHERE pet_type = 'Dog'
  AND launch_year BETWEEN 2019 AND 2023
  AND rating IS NOT NULL
ORDER BY
    rating DESC,
    price ASC,
    product_id ASC
LIMIT 5;
