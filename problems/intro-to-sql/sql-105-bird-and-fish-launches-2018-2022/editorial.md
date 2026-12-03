## Approach

1. Year range with both ends included: `launch_year BETWEEN 2018 AND 2022`.
2. Pet type is Bird **or** Fish: `(pet_type = 'Bird' OR pet_type = 'Fish')` (or `pet_type IN ('Bird', 'Fish')`).
3. Put the OR inside parentheses. `AND` is evaluated before `OR`, so without parentheses every Fish product of any year would leak in.

## Reference query

```sql
SELECT
    product_id,
    product_name,
    pet_type,
    launch_year
FROM products
WHERE launch_year BETWEEN 2018 AND 2022
  AND (pet_type = 'Bird' OR pet_type = 'Fish');
```

## Common mistakes

- Uses > 2018 AND < 2022 → products from exactly 2018 or 2022 are lost
- No parentheses around the OR → Fish products from any year leak in

## Try it yourself

Close this tab, rewrite the query from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
