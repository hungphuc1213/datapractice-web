## Approach

1. The name must start with the **word** "Cat", in any letter case: lower-case the name with `LOWER(product_name)` and compare `LIKE 'cat %'` (with a space after cat).
2. The space matters: `'cat%'` would also match Catnip, Catalina or Cats.
3. Exclude bundles anywhere in the name: `LOWER(product_name) NOT LIKE '%bundle%'`.

## Reference query

```sql
SELECT
    product_id,
    product_name
FROM products
WHERE LOWER(product_name) LIKE 'cat %'
  AND LOWER(product_name) NOT LIKE '%bundle%';
```

## Common mistakes

- LIKE 'Cat %' (case-sensitive) → misses 'CAT ...' and 'cat ...'
- Forgets to exclude bundles
- LIKE 'cat%' without the space → catches Catnip/Catalina/Cats

## Try it yourself

Close this tab, rewrite the query from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
