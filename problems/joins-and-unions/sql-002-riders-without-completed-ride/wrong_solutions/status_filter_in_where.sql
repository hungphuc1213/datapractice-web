-- Expected verdict: WA
-- Bug: Puts ride_status = 'completed' in WHERE after the LEFT JOIN -> always 0 rows
-- Bug (vi): Đặt ride_status = 'completed' ở WHERE sau LEFT JOIN → luôn ra 0 dòng
SELECT u.rider_id, u.rider_name
FROM riders u
LEFT JOIN rides t ON u.rider_id = t.rider_id
WHERE t.ride_status = 'completed' AND t.ride_id IS NULL;
