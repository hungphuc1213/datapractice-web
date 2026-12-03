-- Expected verdict: WA
-- Bug: COALESCE without NULLIF -> blank names stay blank and are not flagged
-- Bug (vi): COALESCE mà không có NULLIF → tên rỗng vẫn rỗng và không được đánh dấu
SELECT
    booking_id,
    COALESCE(INITCAP(TRIM(guest_name)), 'Unknown Guest') AS guest_name,
    CASE WHEN guest_name IS NULL THEN 1 ELSE 0 END AS name_filled
FROM bookings;
