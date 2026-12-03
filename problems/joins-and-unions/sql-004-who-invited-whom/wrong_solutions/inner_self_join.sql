-- Expected verdict: WA
-- Bug: INNER JOIN -> riders without an inviter disappear
-- Bug (vi): INNER JOIN → khách không có người mời biến mất
SELECT u.rider_id, u.rider_name AS rider_name, r.rider_name AS inviter_name
FROM riders u
INNER JOIN riders r ON u.invited_by = r.rider_id;
