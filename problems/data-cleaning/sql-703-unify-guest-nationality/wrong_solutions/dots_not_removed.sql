-- Expected verdict: WA
-- Bug: Does not remove dots -> 'K.R.' and 'V.N.' stay untouched
-- Bug (vi): Không xóa dấu chấm → 'K.R.' và 'V.N.' giữ nguyên
SELECT
    booking_id,
    nationality,
    CASE
        WHEN LOWER(TRIM(nationality)) IN ('vietnam', 'viet nam', 'vn') THEN 'Vietnam'
        WHEN LOWER(TRIM(nationality)) IN ('south korea', 'korea, south', 'republic of korea', 'kr') THEN 'South Korea'
        WHEN LOWER(TRIM(nationality)) IN ('japan', 'jp') THEN 'Japan'
        ELSE nationality
    END AS nationality_clean
FROM bookings;
