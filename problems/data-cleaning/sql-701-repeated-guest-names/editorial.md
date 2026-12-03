## Approach

1. Normalise the name: `TRIM` removes outer spaces and `LOWER` ignores letter case, so ' Anna Le ' and 'anna le' count as one guest.
2. Ignore NULL and blank names: `NULLIF(TRIM(guest_name), '') IS NOT NULL`.
3. Group by the **normalised** expression and keep names that appear more than once: `HAVING COUNT(*) > 1`.

## Reference query

```sql
SELECT
    LOWER(TRIM(guest_name)) AS clean_name,
    COUNT(*)                AS booking_count
FROM bookings
WHERE NULLIF(TRIM(guest_name), '') IS NOT NULL   -- ignore NULL and blank names
GROUP BY LOWER(TRIM(guest_name))
HAVING COUNT(*) > 1;
```

## Common mistakes

- Groups by the raw guest_name → 'Linh Pham' and 'LINH PHAM' are not seen as the same name
- Does not drop NULL / blank names → extra rows for the NULL group and the '' group
- LOWER without TRIM → names that differ only by leading/trailing spaces are split

## Try it yourself

Close this tab, rewrite the query from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
