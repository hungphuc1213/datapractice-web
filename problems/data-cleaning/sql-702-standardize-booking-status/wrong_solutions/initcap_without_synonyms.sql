-- Expected verdict: WA
-- Bug: Only INITCAP(TRIM(booking_status)) -> 'Confirm', 'Canceled' and 'No Show' stay separate groups
-- Bug (vi): Chỉ dùng INITCAP(TRIM(booking_status)) → 'Confirm', 'Canceled' và 'No Show' vẫn là các nhóm riêng
SELECT COALESCE(INITCAP(NULLIF(TRIM(booking_status), '')), 'Unknown') AS status_clean, COUNT(*) AS booking_count
FROM bookings
GROUP BY 1;
