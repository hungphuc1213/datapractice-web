## Approach

1. Keep only recent products: `WHERE launch_year >= 2022` (2022 itself is included, so use `>=`).
2. Select the two columns that form the pair: `pet_type, category`.
3. Add `DISTINCT` right after `SELECT` so that each (pet_type, category) pair appears once, even if many products share it.

## Reference query

```sql
SELECT DISTINCT
    pet_type,
    category
FROM products
WHERE launch_year >= 2022;
```

## Common mistakes

- Returns distinct categories only (pet_type column missing)
- Forgets DISTINCT → the same pair appears several times
- Uses launch_year > 2022 → products launched in 2022 are lost

## Try it yourself

Close this tab, rewrite the query from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
