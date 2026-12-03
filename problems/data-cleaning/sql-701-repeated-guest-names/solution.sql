SELECT
    LOWER(TRIM(guest_name)) AS clean_name,
    COUNT(*)                AS booking_count
FROM bookings
WHERE NULLIF(TRIM(guest_name), '') IS NOT NULL   -- ignore NULL and blank names
GROUP BY LOWER(TRIM(guest_name))
HAVING COUNT(*) > 1;
