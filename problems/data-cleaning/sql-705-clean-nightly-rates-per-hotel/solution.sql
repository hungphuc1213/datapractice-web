WITH clean_bookings AS (
    SELECT
        hotel_id,
        CASE
            WHEN nightly_rate IS NULL OR nightly_rate < 0 THEN 0
            ELSE nightly_rate
        END AS clean_rate,
        CASE
            WHEN nightly_rate IS NULL OR nightly_rate < 0 THEN 1
            ELSE 0
        END AS is_invalid
    FROM bookings
)

SELECT
    h.hotel_id,
    h.hotel_name,
    COUNT(b.hotel_id)              AS booking_count,
    COALESCE(SUM(b.is_invalid), 0) AS invalid_rate_count,
    COALESCE(SUM(b.clean_rate), 0) AS clean_rate_total
FROM hotels h
LEFT JOIN clean_bookings b
    ON b.hotel_id = h.hotel_id
GROUP BY h.hotel_id, h.hotel_name;
