-- Expected verdict: WA
-- Bug: Groups by the raw guest_name -> 'Linh Pham' and 'LINH PHAM' are not seen as the same name
-- Bug (vi): Nhóm theo guest_name gốc → 'Linh Pham' và 'LINH PHAM' không được coi là cùng tên
SELECT LOWER(TRIM(guest_name)) AS clean_name, COUNT(*) AS booking_count
FROM bookings
WHERE NULLIF(TRIM(guest_name), '') IS NOT NULL
GROUP BY guest_name
HAVING COUNT(*) > 1;
