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
