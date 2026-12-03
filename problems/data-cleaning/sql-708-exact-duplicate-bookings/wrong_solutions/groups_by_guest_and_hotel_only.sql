-- Expected verdict: WA
-- Bug: Groups by guest_id and hotel_id only -> different bookings of the same hotel count as duplicates
-- Bug (vi): Chỉ nhóm theo guest_id và hotel_id → các lượt đặt khác nhau ở cùng khách sạn bị coi là trùng
SELECT MIN(booking_id) AS keep_booking_id, COUNT(*) AS copies,
       STRING_AGG(booking_id::TEXT, ',' ORDER BY booking_id) AS duplicate_booking_ids
FROM bookings
GROUP BY guest_id, hotel_id
HAVING COUNT(*) > 1;
