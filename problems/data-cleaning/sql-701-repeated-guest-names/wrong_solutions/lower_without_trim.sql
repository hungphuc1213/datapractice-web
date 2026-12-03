-- Expected verdict: WA
-- Bug: LOWER without TRIM -> names that differ only by leading/trailing spaces are split
-- Bug (vi): LOWER mà không TRIM → các tên chỉ khác khoảng trắng đầu/cuối bị tách riêng
SELECT LOWER(guest_name) AS clean_name, COUNT(*) AS booking_count
FROM bookings
WHERE NULLIF(TRIM(guest_name), '') IS NOT NULL
GROUP BY LOWER(guest_name)
HAVING COUNT(*) > 1;
