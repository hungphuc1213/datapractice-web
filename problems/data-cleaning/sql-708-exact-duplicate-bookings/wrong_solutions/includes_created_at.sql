-- Expected verdict: WA
-- Bug: Also groups by created_at -> re-sent copies (a few seconds later) are not detected
-- Bug (vi): Nhóm cả theo created_at → không phát hiện được các bản gửi lại (vài giây sau đó)
SELECT MIN(booking_id) AS keep_booking_id, COUNT(*) AS copies,
       STRING_AGG(booking_id::TEXT, ',' ORDER BY booking_id) AS duplicate_booking_ids
FROM bookings
GROUP BY guest_id, guest_name, nationality, hotel_id, booking_status, nightly_rate, check_in, created_at
HAVING COUNT(*) > 1;
