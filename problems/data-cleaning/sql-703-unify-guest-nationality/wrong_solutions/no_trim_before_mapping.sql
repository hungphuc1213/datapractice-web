-- Expected verdict: WA
-- Bug: Normalizes without TRIM -> ' vietnam ' and ' KOREA, SOUTH' are not recognised
-- Bug (vi): Chuẩn hóa mà không TRIM → ' vietnam ' và ' KOREA, SOUTH' không được nhận ra
SELECT
    booking_id,
    nationality,
    CASE
        WHEN LOWER(REPLACE(nationality, '.', '')) IN ('vietnam', 'viet nam', 'vn') THEN 'Vietnam'
        WHEN LOWER(REPLACE(nationality, '.', '')) IN ('south korea', 'korea, south', 'republic of korea', 'kr') THEN 'South Korea'
        WHEN LOWER(REPLACE(nationality, '.', '')) IN ('japan', 'jp') THEN 'Japan'
        ELSE nationality
    END AS nationality_clean
FROM bookings;
