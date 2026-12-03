## Approach

1. Treat a name made only of spaces as missing: `NULLIF(TRIM(guest_name), '')` turns it into NULL.
2. Fix letter case with `INITCAP`, then fill the gaps: `COALESCE(..., 'Unknown Guest')`.
3. Flag the rows that were filled with a `CASE` on the same NULLIF test: 1 if filled, else 0.

## Reference query

```sql
SELECT
    booking_id,
    COALESCE(INITCAP(NULLIF(TRIM(guest_name), '')), 'Unknown Guest') AS guest_name,
    CASE
        WHEN NULLIF(TRIM(guest_name), '') IS NULL THEN 1
        ELSE 0
    END AS name_filled
FROM bookings;
```

## Common mistakes

- COALESCE without NULLIF → blank names stay blank and are not flagged
- Forgets INITCAP → 'marco bellini' and 'LINH PHAM' keep their wrong letter case
- NULLIF(guest_name, '') without TRIM → names made of spaces are not treated as blank

## Try it yourself

Close this tab, rewrite the query from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
