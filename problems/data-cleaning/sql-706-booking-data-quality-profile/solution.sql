-- A text value is missing when it is NULL or blank (empty / only spaces)
SELECT
    COUNT(*)                                                         AS total_rows,
    COUNT(*) FILTER (WHERE guest_id IS NULL)                         AS missing_guest_id,
    COUNT(*) FILTER (WHERE NULLIF(TRIM(guest_name), '') IS NULL)     AS missing_guest_name,
    COUNT(*) FILTER (WHERE NULLIF(TRIM(nationality), '') IS NULL)    AS missing_nationality,
    COUNT(*) FILTER (WHERE NULLIF(TRIM(booking_status), '') IS NULL) AS missing_booking_status,
    COUNT(*) FILTER (WHERE nightly_rate IS NULL)                     AS missing_nightly_rate,
    COUNT(*) FILTER (WHERE NULLIF(TRIM(check_in), '') IS NULL)       AS missing_check_in
FROM bookings;
