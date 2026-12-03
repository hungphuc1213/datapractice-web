-- Expected verdict: WA
-- Bug: Replaces every unmapped value with 'Other' instead of leaving it untouched
-- Bug (vi): Thay mọi giá trị không được ánh xạ bằng 'Other' thay vì giữ nguyên
SELECT
    booking_id,
    nationality,
    CASE
        WHEN LOWER(REPLACE(TRIM(nationality), '.', '')) IN ('vietnam', 'viet nam', 'vn') THEN 'Vietnam'
        WHEN LOWER(REPLACE(TRIM(nationality), '.', '')) IN ('south korea', 'korea, south', 'republic of korea', 'kr') THEN 'South Korea'
        WHEN LOWER(REPLACE(TRIM(nationality), '.', '')) IN ('japan', 'jp') THEN 'Japan'
        ELSE 'Other'
    END AS nationality_clean
FROM bookings;
