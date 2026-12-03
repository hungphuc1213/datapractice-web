-- Expected verdict: WA
-- Bug: NULLIF(guest_name, '') without TRIM -> names made of spaces are not treated as blank
-- Bug (vi): NULLIF(guest_name, '') không có TRIM → tên toàn dấu cách không được coi là rỗng
SELECT
    booking_id,
    COALESCE(INITCAP(TRIM(NULLIF(guest_name, ''))), 'Unknown Guest') AS guest_name,
    CASE WHEN NULLIF(guest_name, '') IS NULL THEN 1 ELSE 0 END AS name_filled
FROM bookings;
