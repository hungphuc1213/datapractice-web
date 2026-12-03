-- Expected verdict: WA
-- Bug: Treats a 0 rate (voucher night) as invalid
-- Bug (vi): Coi giá 0 (đêm voucher) là không hợp lệ
SELECT
    h.hotel_id,
    h.hotel_name,
    COUNT(b.hotel_id) AS booking_count,
    COUNT(*) FILTER (WHERE b.hotel_id IS NOT NULL AND (b.nightly_rate IS NULL OR b.nightly_rate <= 0)) AS invalid_rate_count,
    COALESCE(SUM(CASE WHEN b.nightly_rate IS NULL OR b.nightly_rate < 0 THEN 0 ELSE b.nightly_rate END), 0) AS clean_rate_total
FROM hotels h
LEFT JOIN bookings b ON b.hotel_id = h.hotel_id
GROUP BY h.hotel_id, h.hotel_name;
