## Approach

1. The answer is one row of numbers, so use aggregate functions without `GROUP BY`.
2. `COUNT(*)` counts every row (all products).
3. `COUNT(DISTINCT col)` counts different values: use it for brands and origin cities.
4. `COUNT(rating)` counts only rows where `rating` is not NULL, which is exactly the number of rated products.

## Reference query

```sql
SELECT
    COUNT(*)                    AS total_products,
    COUNT(DISTINCT brand)       AS brand_count,
    COUNT(DISTINCT origin_city) AS origin_city_count,
    COUNT(rating)               AS rated_products
FROM products;
```

## Common mistakes

- COUNT(*) for rated_products → products without reviews are counted
- COUNT(brand) for brand_count → counts products, not different brands

## Try it yourself

Close this tab, rewrite the query from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
