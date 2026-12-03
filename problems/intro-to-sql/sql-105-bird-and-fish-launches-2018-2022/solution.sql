SELECT
    product_id,
    product_name,
    pet_type,
    launch_year
FROM products
WHERE launch_year BETWEEN 2018 AND 2022
  AND (pet_type = 'Bird' OR pet_type = 'Fish');
