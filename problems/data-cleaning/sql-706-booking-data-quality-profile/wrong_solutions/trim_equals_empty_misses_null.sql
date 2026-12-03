-- Expected verdict: WA
-- Bug: SUM(CASE WHEN TRIM(col) = '' ...) -> TRIM(NULL) = '' is not TRUE, so NULL text values are not counted
-- Bug (vi): SUM(CASE WHEN TRIM(col) = '' ...) → TRIM(NULL) = '' không phải TRUE, nên văn bản NULL không được đếm
SELECT
    COUNT(*) AS total_rows,
    SUM(CASE WHEN guest_id IS NULL THEN 1 ELSE 0 END) AS missing_guest_id,
    SUM(CASE WHEN TRIM(guest_name) = '' THEN 1 ELSE 0 END) AS missing_guest_name,
    SUM(CASE WHEN TRIM(nationality) = '' THEN 1 ELSE 0 END) AS missing_nationality,
    SUM(CASE WHEN TRIM(booking_status) = '' THEN 1 ELSE 0 END) AS missing_booking_status,
    SUM(CASE WHEN nightly_rate IS NULL THEN 1 ELSE 0 END) AS missing_nightly_rate,
    SUM(CASE WHEN TRIM(check_in) = '' THEN 1 ELSE 0 END) AS missing_check_in
FROM bookings;
