-- Expected verdict: WA
-- Bug: Treats the smallest booking_id as the first record -> late-arriving rows with an earlier created_at are missed
-- Bug (vi): Coi booking_id nhỏ nhất là bản ghi đầu tiên → sót các dòng đến trễ có created_at sớm hơn
SELECT DISTINCT ON (guest_id) guest_id, booking_id, hotel_id, created_at
FROM bookings
WHERE guest_id IS NOT NULL
ORDER BY guest_id, booking_id;
