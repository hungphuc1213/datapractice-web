-- GROUP BY treats NULLs in the same column as equal, which is what we want here
SELECT
    MIN(booking_id)                                       AS keep_booking_id,
    COUNT(*)                                              AS copies,
    STRING_AGG(booking_id::TEXT, ',' ORDER BY booking_id) AS duplicate_booking_ids
FROM bookings
GROUP BY guest_id, guest_name, nationality, hotel_id, booking_status, nightly_rate, check_in
HAVING COUNT(*) > 1;
