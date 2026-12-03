## Approach

1. Filter: Dog products, launched 2019–2023 (`BETWEEN` includes both ends), and only rated ones (`rating IS NOT NULL`).
2. Sort: rating from high to low, then the cheaper product first (`price ASC`), then `product_id` so the order is always the same.
3. Keep the first five rows with `LIMIT 5`.
4. Removing unrated products matters: in PostgreSQL NULL sorts first in `DESC` order and would take the top spots.

## Reference query

```sql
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
```

## Common mistakes

- Uses > 2019 AND < 2023 → products from 2019 and 2023 are lost
- No NULL filter → unrated products come first under DESC
- Tie-breaker price DESC → the wrong product wins a tie

## Try it yourself

Close this tab, rewrite the query from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
