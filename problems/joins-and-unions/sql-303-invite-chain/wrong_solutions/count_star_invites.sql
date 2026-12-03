-- Expected verdict: WA
-- Bug: COUNT(*) instead of COUNT(d.rider_id) -> riders who invited nobody get 1
-- Bug (vi): COUNT(*) thay cho COUNT(d.rider_id) → khách không mời ai có giá trị 1
SELECT u.rider_id, u.rider_name, r.rider_name AS inviter_name, rr.rider_name AS grand_inviter_name,
       COUNT(*) AS direct_invite_count
FROM riders u
LEFT JOIN riders r ON u.invited_by = r.rider_id
LEFT JOIN riders rr ON r.invited_by = rr.rider_id
LEFT JOIN riders d ON d.invited_by = u.rider_id
GROUP BY u.rider_id, u.rider_name, r.rider_name, rr.rider_name;
