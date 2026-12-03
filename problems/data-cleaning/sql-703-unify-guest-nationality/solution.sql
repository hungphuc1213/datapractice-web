SELECT
    booking_id,
    nationality,
    CASE
        WHEN LOWER(REPLACE(TRIM(nationality), '.', ''))
             IN ('vietnam', 'viet nam', 'vn')                                THEN 'Vietnam'
        WHEN LOWER(REPLACE(TRIM(nationality), '.', ''))
             IN ('south korea', 'korea, south', 'republic of korea', 'kr')   THEN 'South Korea'
        WHEN LOWER(REPLACE(TRIM(nationality), '.', ''))
             IN ('japan', 'jp')                                              THEN 'Japan'
        ELSE nationality
    END AS nationality_clean
FROM bookings;
