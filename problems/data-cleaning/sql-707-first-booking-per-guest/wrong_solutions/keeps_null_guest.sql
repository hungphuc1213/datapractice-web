-- Expected verdict: WA
-- Bug: Does not drop NULL guest_id -> an extra row for bookings without an account
-- Bug (vi): Không loại guest_id NULL → thêm một dòng cho các lượt đặt không có tài khoản
WITH ranked AS (
    SELECT guest_id, booking_id, hotel_id, created_at,
           ROW_NUMBER() OVER (PARTITION BY guest_id ORDER BY created_at, booking_id) AS rn
    FROM bookings
)
SELECT guest_id, booking_id, hotel_id, created_at FROM ranked WHERE rn = 1;
