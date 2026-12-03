-- Expected verdict: WA
-- Bug: COUNT(*) - COUNT(col) -> blank text values (only spaces) are not counted as missing
-- Bug (vi): COUNT(*) - COUNT(col) → giá trị văn bản rỗng (chỉ có dấu cách) không được tính là thiếu
SELECT
    COUNT(*) AS total_rows,
    COUNT(*) - COUNT(guest_id) AS missing_guest_id,
    COUNT(*) - COUNT(guest_name) AS missing_guest_name,
    COUNT(*) - COUNT(nationality) AS missing_nationality,
    COUNT(*) - COUNT(booking_status) AS missing_booking_status,
    COUNT(*) - COUNT(nightly_rate) AS missing_nightly_rate,
    COUNT(*) - COUNT(check_in) AS missing_check_in
FROM bookings;
