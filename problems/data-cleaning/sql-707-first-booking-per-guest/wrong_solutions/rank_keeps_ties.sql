-- Expected verdict: WA
-- Bug: RANK() ordered by created_at only -> both bookings are kept when two share the earliest created_at
-- Bug (vi): RANK() chỉ sắp theo created_at → cả hai lượt đặt được giữ khi trùng created_at sớm nhất
WITH ranked AS (
    SELECT guest_id, booking_id, hotel_id, created_at,
           RANK() OVER (PARTITION BY guest_id ORDER BY created_at) AS rn
    FROM bookings
    WHERE guest_id IS NOT NULL
)
SELECT guest_id, booking_id, hotel_id, created_at FROM ranked WHERE rn = 1;
