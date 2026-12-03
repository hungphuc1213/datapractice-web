-- Expected verdict: WA
-- Bug: Compares name / nationality / status after LOWER(TRIM()) -> rows that only differ in case or spaces are wrongly merged
-- Bug (vi): So sánh tên / quốc tịch / trạng thái sau LOWER(TRIM()) → các dòng chỉ khác chữ hoa thường hoặc khoảng trắng bị gộp sai
SELECT MIN(booking_id) AS keep_booking_id, COUNT(*) AS copies,
       STRING_AGG(booking_id::TEXT, ',' ORDER BY booking_id) AS duplicate_booking_ids
FROM bookings
GROUP BY guest_id, LOWER(TRIM(guest_name)), LOWER(TRIM(nationality)), hotel_id,
         LOWER(TRIM(booking_status)), nightly_rate, check_in
HAVING COUNT(*) > 1;
