## Approach

1. CTE: clean each booking's rate. NULL or negative is invalid → use 0 and flag it with 1; a rate of 0 (a voucher) is valid.
2. Every hotel must appear, so start from `hotels` and `LEFT JOIN` the cleaned bookings.
3. Count bookings with `COUNT(b.hotel_id)` (0 for hotels without bookings) and wrap the sums in `COALESCE(..., 0)`.

## Reference query

```sql
WITH clean_bookings AS (
    SELECT
        hotel_id,
        CASE
            WHEN nightly_rate IS NULL OR nightly_rate < 0 THEN 0
            ELSE nightly_rate
        END AS clean_rate,
        CASE
            WHEN nightly_rate IS NULL OR nightly_rate < 0 THEN 1
            ELSE 0
        END AS is_invalid
    FROM bookings
)

SELECT
    h.hotel_id,
    h.hotel_name,
    COUNT(b.hotel_id)              AS booking_count,
    COALESCE(SUM(b.is_invalid), 0) AS invalid_rate_count,
    COALESCE(SUM(b.clean_rate), 0) AS clean_rate_total
FROM hotels h
LEFT JOIN clean_bookings b
    ON b.hotel_id = h.hotel_id
GROUP BY h.hotel_id, h.hotel_name;
```

## Common mistakes

- COALESCE(nightly_rate, 0) only → negative rates are still added to the total
- INNER JOIN → hotels without bookings disappear instead of showing zeros
- Treats a 0 rate (voucher night) as invalid

## Try it yourself

Close this tab, rewrite the query from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
