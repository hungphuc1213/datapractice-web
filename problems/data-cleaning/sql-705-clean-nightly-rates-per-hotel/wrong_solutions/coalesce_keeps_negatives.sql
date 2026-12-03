-- Expected verdict: WA
-- Bug: COALESCE(nightly_rate, 0) only -> negative rates are still added to the total
-- Bug (vi): Chỉ dùng COALESCE(nightly_rate, 0) → giá âm vẫn bị cộng vào tổng
SELECT
    h.hotel_id,
    h.hotel_name,
    COUNT(b.hotel_id) AS booking_count,
    COUNT(*) FILTER (WHERE b.hotel_id IS NOT NULL AND (b.nightly_rate IS NULL OR b.nightly_rate < 0)) AS invalid_rate_count,
    COALESCE(SUM(COALESCE(b.nightly_rate, 0)), 0) AS clean_rate_total
FROM hotels h
LEFT JOIN bookings b ON b.hotel_id = h.hotel_id
GROUP BY h.hotel_id, h.hotel_name;
