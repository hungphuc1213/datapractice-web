## Approach

1. Filter the products launched from 2020: `WHERE launch_year >= 2020`.
2. Replace a missing city with the text 'Unknown': `COALESCE(origin_city, 'Unknown') AS origin_label`.
3. Replace a missing stock with 0: `COALESCE(stock_qty, 0) AS stock_on_hand`.
4. Sort by the cleaned label (an alias can be used in `ORDER BY`), then rating from high to low with `NULLS LAST` so unrated products go to the end of each city, then `product_id` to break ties.

## Reference query

```sql
SELECT
    product_id,
    product_name,
    COALESCE(origin_city, 'Unknown') AS origin_label,
    rating,
    COALESCE(stock_qty, 0)           AS stock_on_hand
FROM products
WHERE launch_year >= 2020
ORDER BY
    origin_label ASC,
    rating DESC NULLS LAST,
    product_id ASC;
```

## Common mistakes

- Sorts by the raw origin_city column → 'Unknown' rows end up last instead of in alphabetical position
- ORDER BY rating DESC without NULLS LAST → unrated products come first in each city
- Forgets COALESCE on stock_qty → NULL instead of 0

## Try it yourself

Close this tab, rewrite the query from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
