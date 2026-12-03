-- Expected verdict: WA
-- Bug: INNER JOIN -> hotels without bookings disappear instead of showing zeros
-- Bug (vi): INNER JOIN → khách sạn không có lượt đặt biến mất thay vì hiện số 0
SELECT
    h.hotel_id,
    h.hotel_name,
    COUNT(*) AS booking_count,
    SUM(CASE WHEN b.nightly_rate IS NULL OR b.nightly_rate < 0 THEN 1 ELSE 0 END) AS invalid_rate_count,
    SUM(CASE WHEN b.nightly_rate IS NULL OR b.nightly_rate < 0 THEN 0 ELSE b.nightly_rate END) AS clean_rate_total
FROM hotels h
JOIN bookings b ON b.hotel_id = h.hotel_id
GROUP BY h.hotel_id, h.hotel_name;
