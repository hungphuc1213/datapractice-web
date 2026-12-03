## Approach

1. One row of counts for the whole table: aggregates without GROUP BY.
2. For text columns, missing means NULL **or** blank: `COUNT(*) FILTER (WHERE NULLIF(TRIM(col), '') IS NULL)`.
3. For numeric or id columns, missing simply means `IS NULL`.
4. `COUNT(*)` gives the total number of rows to compare with.

## Reference query

```sql
SELECT
    COUNT(*)                                                         AS total_rows,
    COUNT(*) FILTER (WHERE guest_id IS NULL)                         AS missing_guest_id,
    COUNT(*) FILTER (WHERE NULLIF(TRIM(guest_name), '') IS NULL)     AS missing_guest_name,
    COUNT(*) FILTER (WHERE NULLIF(TRIM(nationality), '') IS NULL)    AS missing_nationality,
    COUNT(*) FILTER (WHERE NULLIF(TRIM(booking_status), '') IS NULL) AS missing_booking_status,
    COUNT(*) FILTER (WHERE nightly_rate IS NULL)                     AS missing_nightly_rate,
    COUNT(*) FILTER (WHERE NULLIF(TRIM(check_in), '') IS NULL)       AS missing_check_in
FROM bookings;
```

## Common mistakes

- COUNT(NULLIF(TRIM(col), '')) → counts the filled values instead of the missing ones
- COUNT(*) - COUNT(col) → blank text values (only spaces) are not counted as missing
- SUM(CASE WHEN TRIM(col) = '' ...) → TRIM(NULL) = '' is not TRUE, so NULL text values are not counted

## Try it yourself

Close this tab, rewrite the query from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
