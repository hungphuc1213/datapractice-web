SELECT
    product_id,
    product_name,
    pet_type,
    discount_code
FROM products
WHERE pet_type IN ('Cat', 'Bird', 'Small Pet')
  AND (discount_code NOT IN ('CLEAR90', 'STAFF50') OR discount_code IS NULL);
