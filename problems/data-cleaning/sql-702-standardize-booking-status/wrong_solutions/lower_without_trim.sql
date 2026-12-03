-- Expected verdict: WA
-- Bug: Maps LOWER(booking_status) without TRIM -> 'CONFIRMED ' and ' Confirmed' miss the mapping
-- Bug (vi): Ánh xạ LOWER(booking_status) mà không TRIM → 'CONFIRMED ' và ' Confirmed' không khớp ánh xạ
SELECT
    CASE
        WHEN NULLIF(TRIM(booking_status), '') IS NULL THEN 'Unknown'
        WHEN LOWER(booking_status) IN ('confirmed', 'confirm') THEN 'Confirmed'
        WHEN LOWER(booking_status) IN ('cancelled', 'canceled') THEN 'Cancelled'
        WHEN LOWER(booking_status) IN ('no-show', 'no show') THEN 'No-Show'
        WHEN LOWER(booking_status) IN ('checked out', 'checked-out') THEN 'Checked Out'
        ELSE INITCAP(booking_status)
    END AS status_clean,
    COUNT(*) AS booking_count
FROM bookings
GROUP BY 1;
