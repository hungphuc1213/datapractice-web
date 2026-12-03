-- Expected verdict: WA
-- Bug: Reversed join condition (u.rider_id = r.invited_by) -> returns the people a rider invited, not their inviter
-- Bug (vi): Đảo điều kiện join (u.rider_id = r.invited_by) → trả về những người khách đã mời, không phải người mời họ
SELECT u.rider_id, u.rider_name AS rider_name, r.rider_name AS inviter_name
FROM riders u
LEFT JOIN riders r ON u.rider_id = r.invited_by;
