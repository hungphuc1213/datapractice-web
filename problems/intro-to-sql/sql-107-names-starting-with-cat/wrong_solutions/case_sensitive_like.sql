-- Expected verdict: WA
-- Bug: LIKE 'Cat %' (case-sensitive) -> misses 'CAT ...' and 'cat ...'
-- Bug (vi): LIKE 'Cat %' (phân biệt hoa thường) → sót 'CAT ...' và 'cat ...'
SELECT product_id, product_name
FROM products
WHERE product_name LIKE 'Cat %'
  AND product_name NOT ILIKE '%bundle%';
