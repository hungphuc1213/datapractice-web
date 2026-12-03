-- Expected verdict: WA
-- Bug: Ignores ride_status -> misses riders who only have cancelled/refunded rides
-- Bug (vi): Bỏ qua ride_status → sót các khách chỉ có chuyến bị hủy/hoàn tiền
SELECT u.rider_id, u.rider_name
FROM riders u
LEFT JOIN rides t ON u.rider_id = t.rider_id
WHERE t.ride_id IS NULL;
