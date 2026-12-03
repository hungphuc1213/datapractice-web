-- Expected verdict: WA
-- Bug: COUNT(NULLIF(TRIM(col), '')) -> counts the filled values instead of the missing ones
-- Bug (vi): COUNT(NULLIF(TRIM(col), '')) → đếm các giá trị có dữ liệu thay vì giá trị bị thiếu
SELECT
    COUNT(*) AS total_rows,
    COUNT(*) - COUNT(guest_id) AS missing_guest_id,
    COUNT(NULLIF(TRIM(guest_name), '')) AS missing_guest_name,
    COUNT(NULLIF(TRIM(nationality), '')) AS missing_nationality,
    COUNT(NULLIF(TRIM(booking_status), '')) AS missing_booking_status,
    COUNT(*) - COUNT(nightly_rate) AS missing_nightly_rate,
    COUNT(NULLIF(TRIM(check_in), '')) AS missing_check_in
FROM bookings;
