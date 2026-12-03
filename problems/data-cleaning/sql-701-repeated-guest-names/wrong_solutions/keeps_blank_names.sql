-- Expected verdict: WA
-- Bug: Does not drop NULL / blank names -> extra rows for the NULL group and the '' group
-- Bug (vi): Không loại tên NULL / rỗng → thêm dòng cho nhóm NULL và nhóm ''
SELECT LOWER(TRIM(guest_name)) AS clean_name, COUNT(*) AS booking_count
FROM bookings
GROUP BY LOWER(TRIM(guest_name))
HAVING COUNT(*) > 1;
