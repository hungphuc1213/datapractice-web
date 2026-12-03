## Approach

1. Keep the three pet types with `pet_type IN ('Cat', 'Bird', 'Small Pet')`.
2. Exclude the two internal discount codes with `discount_code NOT IN ('CLEAR90', 'STAFF50')`.
3. Careful: `NULL NOT IN (...)` is not TRUE, so products without any code would disappear. Add `OR discount_code IS NULL`.
4. Wrap the code condition in parentheses so it is combined with the pet-type filter correctly.

## Reference query

```sql
SELECT
    product_id,
    product_name,
    pet_type,
    discount_code
FROM products
WHERE pet_type IN ('Cat', 'Bird', 'Small Pet')
  AND (discount_code NOT IN ('CLEAR90', 'STAFF50') OR discount_code IS NULL);
```

## Common mistakes

- Plain NOT IN → products without a discount code (NULL) disappear
- Excludes 'CLEAR90' only → STAFF50 products are kept
- OR chain without parentheses → the discount filter only applies to Small Pet products

## Try it yourself

Close this tab, rewrite the query from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
