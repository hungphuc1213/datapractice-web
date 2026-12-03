SELECT
    product_id,
    product_name
FROM products
WHERE LOWER(product_name) LIKE 'cat %'
  AND LOWER(product_name) NOT LIKE '%bundle%';
