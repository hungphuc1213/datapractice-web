## Approach

1. Clean each status with a `CASE` on `LOWER(TRIM(booking_status))`, so case and outer spaces do not matter.
2. Check missing values first: NULL or blank → 'Unknown'.
3. Map synonyms to one label: 'confirm' → 'Confirmed', 'canceled' → 'Cancelled', 'no show' → 'No-Show', 'checked-out' → 'Checked Out'; anything else gets `INITCAP`.
4. Group by the cleaned label (a CTE makes this easy) and count bookings.

## Reference query

```sql
WITH cleaned AS (
    SELECT
        CASE
            WHEN NULLIF(TRIM(booking_status), '') IS NULL                       THEN 'Unknown'
            WHEN LOWER(TRIM(booking_status)) IN ('confirmed', 'confirm')        THEN 'Confirmed'
            WHEN LOWER(TRIM(booking_status)) IN ('cancelled', 'canceled')       THEN 'Cancelled'
            WHEN LOWER(TRIM(booking_status)) IN ('no-show', 'no show')          THEN 'No-Show'
            WHEN LOWER(TRIM(booking_status)) IN ('checked out', 'checked-out')  THEN 'Checked Out'
            ELSE INITCAP(TRIM(booking_status))
        END AS status_clean
    FROM bookings
)

SELECT
    status_clean,
    COUNT(*) AS booking_count
FROM cleaned
GROUP BY status_clean;
```

## Common mistakes

- Only INITCAP(TRIM(booking_status)) → 'Confirm', 'Canceled' and 'No Show' stay separate groups
- Maps LOWER(booking_status) without TRIM → 'CONFIRMED ' and ' Confirmed' miss the mapping
- Forgets the 'Unknown' rule → NULL and blank statuses form their own groups

## Try it yourself

Close this tab, rewrite the query from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
