## Approach

1. Recent products only: `launch_year > 2020`.
2. Missing means NULL, and NULL must be tested with `IS NULL` (`= NULL` never matches).
3. A product qualifies when the rating **or** the stock is missing: `(rating IS NULL OR stock_qty IS NULL)`.
4. Keep the OR in parentheses so the year filter applies to both cases.

## Reference query

```sql
SELECT
    product_id,
    product_name,
    launch_year,
    rating,
    stock_qty
FROM products
WHERE launch_year > 2020
  AND (rating IS NULL OR stock_qty IS NULL);
```

## Common mistakes

- AND instead of OR → only products missing both values
- Uses = NULL → the condition is never true, 0 rows
- No parentheses → older products with a NULL stock leak in

## Try it yourself

Close this tab, rewrite the query from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
